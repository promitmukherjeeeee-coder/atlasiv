using System;
using System.Collections.Generic;
using System.Globalization;
using Atlasiv.Core.Replay;
using Atlasiv.Core.Time;

namespace Atlasiv.Core.Orders;

/// <summary>
/// Every standing order, and the only thing that changes them (owner OS-TIME; Pass 1 spec section
/// 7; Phase 0 ENT-STANDING_ORDER, CMD-ORDER-ISSUE, CMD-ORDER-REVISE, CMD-ORDER-CANCEL and
/// PROC-ORDER-EXPIRY; 28 Nov 2026 amendment; owner rulings J7-Q1 to J7-Q4).
/// </summary>
/// <remarks>
/// <para>The run uses the book in phase stage 3 (commit standing orders):</para>
/// <list type="number">
/// <item>At each phase's start it applies that phase's issue, revise and cancel commands
/// (<see cref="Issue"/>, <see cref="Revise"/>, <see cref="Cancel"/>), then calls
/// <see cref="Commit"/>.</item>
/// <item><see cref="Commit"/> first settles whatever is due at the phase's start (completion of
/// the required active time, expiry), then commits each live order once, in priority order and
/// then ascending ID.</item>
/// <item>For anything due later in the phase (<see cref="NextDue"/>), the run schedules an event
/// at that exact instant and calls <see cref="Settle"/> when it resolves. So an order completes or
/// expires at the same instant whatever the turn step.</item>
/// </list>
/// <para>
/// Commit for one order: an order awaiting renewal does nothing. An order whose start condition
/// has never held pauses and waits. An order with a suspension rule that holds pauses. Otherwise
/// the executor plans its step, and the step is blocked if it is impossible, breaks a constraint
/// (impossible), is unaffordable, would take committed costs past the spending cap
/// (unaffordable), or is irreversible while the authority does not hold (unauthorised). A blocked
/// order pauses or fails as its exception policy says, and commits nothing. An unblocked step is
/// committed (its cost is booked, never to be refunded) and applied, and the order becomes active
/// or partial.
/// </para>
/// <para>Orders are kept and visited in ascending ID order; nothing is read from a hash container.</para>
/// </remarks>
public sealed class StandingOrderBook
{
    private static readonly IReadOnlyList<StandingOrderNotice> NoNotices = [];

    private readonly IStandingOrderExecutor _executor;
    private readonly List<StandingOrder> _orders = [];
    private readonly List<StandingOrderTransition> _history = [];

    /// <summary>Creates an empty book whose orders are carried out by <paramref name="executor"/>.</summary>
    public StandingOrderBook(IStandingOrderExecutor executor)
    {
        ArgumentNullException.ThrowIfNull(executor);
        _executor = executor;
    }

    /// <summary>Every order ever issued, live or ended, in ascending ID order.</summary>
    public IReadOnlyList<StandingOrder> Orders => _orders;

    /// <summary>Every change of state or reason, in the order it happened.</summary>
    public IReadOnlyList<StandingOrderTransition> History => _history;

    /// <summary>
    /// Writes the whole book for the state hash (spec section 11): every order in ascending ID with
    /// its terms, state, reason, times, committed cost and progress, then the history in the order it
    /// happened.
    /// </summary>
    public void WriteState(CanonicalWriter writer)
    {
        ArgumentNullException.ThrowIfNull(writer);
        writer.WriteCount(_orders.Count);
        foreach (var order in _orders)
        {
            order.WriteState(writer);
        }

        writer.WriteCount(_history.Count);
        foreach (var transition in _history)
        {
            WriteTransition(writer, transition);
        }
    }

    /// <summary>
    /// Writes the orders' lifecycle as of <paramref name="asOf"/>: the projection that owner decision
    /// J7-Q6 compares between the 1-year and 50-year steps. For each order in ascending ID: its ID,
    /// state, reason, issue and end instants, active seconds, current terms, and its transitions with
    /// their instants. It leaves out committed cost and anything that counts commits, which depend on
    /// the number of phases.
    /// </summary>
    /// <exception cref="ArgumentOutOfRangeException"><paramref name="asOf"/> is before a live order's last change.</exception>
    public void WriteLifecycle(CanonicalWriter writer, Instant asOf)
    {
        ArgumentNullException.ThrowIfNull(writer);
        writer.WriteCount(_orders.Count);
        foreach (var order in _orders)
        {
            writer.WriteUInt64(order.OrderId);
            writer.WriteInt32((int)order.State);
            writer.WriteOptionalInt32((int?)order.Reason);
            writer.WriteInstant(order.IssuedAt);
            writer.WriteOptionalInstant(order.EndedAt);
            writer.WriteInt64(order.ActiveSecondsAt(asOf));
            order.Terms.WriteCanonical(writer);

            var transitions = _history.FindAll(t => t.OrderId == order.OrderId);
            writer.WriteCount(transitions.Count);
            foreach (var transition in transitions)
            {
                WriteTransition(writer, transition);
            }
        }
    }

    /// <summary>The order with ID <paramref name="orderId"/>, or null if there is none.</summary>
    public StandingOrder? Find(ulong orderId)
    {
        var index = IndexOf(orderId);
        return index >= 0 ? _orders[index] : null;
    }

    /// <summary>
    /// Issues a standing order at <paramref name="now"/> (CMD-ORDER-ISSUE). It starts active, or
    /// paused and waiting if it has a start condition. The order ID is the request's idempotency
    /// key (CMD-ORDER-ISSUE): issuing again under an ID already used, in any phase, changes nothing,
    /// so a retry or replay never issues an order twice.
    /// </summary>
    public OrderCommandResult Issue(ulong issuer, StandingOrderTerms terms, Instant now)
    {
        ArgumentNullException.ThrowIfNull(terms);
        if (issuer != terms.Issuer)
        {
            return Refused(OrderCommandOutcome.Unauthorised, "Order " + Id(terms.OrderId) + " names issuer " + Id(terms.Issuer) + " but was given by " + Id(issuer) + ".");
        }

        if (Find(terms.OrderId) is not null)
        {
            return new OrderCommandResult(OrderCommandOutcome.AlreadyApplied, null, NoNotices);
        }

        if (ReservedAsFallback(terms.OrderId))
        {
            return Refused(OrderCommandOutcome.InvalidInput, "Order ID " + Id(terms.OrderId) + " is kept for a live order's fallback.");
        }

        if (Invalid(terms, now) is { } problem)
        {
            return Refused(OrderCommandOutcome.InvalidInput, problem);
        }

        var notices = new List<StandingOrderNotice>();
        Add(terms, now, notices);
        return Accepted(notices);
    }

    /// <summary>
    /// Revises a live order at <paramref name="now"/> (CMD-ORDER-REVISE): a new command, a new
    /// expiry, or both; null leaves that part as it is. The revision applies to the order as it
    /// stands when the command is committed. A later expiry renews an order awaiting renewal,
    /// which becomes active again (owner ruling J7-Q3).
    /// </summary>
    public OrderCommandResult Revise(ulong issuer, ulong orderId, StandingOrderCommand? command, Instant? expiry, Instant now)
    {
        if (Live(issuer, orderId, out var refusal) is not { } order)
        {
            return refusal!;
        }

        if (command is null && expiry is null)
        {
            return Refused(OrderCommandOutcome.InvalidInput, "A revision must change the command, the expiry or both.");
        }

        var revised = order.Terms with { Command = command ?? order.Terms.Command, Expiry = expiry ?? order.Terms.Expiry };
        if (expiry is not null && order.Terms.ExpiryPolicy is null)
        {
            return Refused(OrderCommandOutcome.InvalidInput, "Order " + Id(orderId) + " was issued without an expiry policy, so it cannot be given an expiry.");
        }

        if (expiry is { } e && e <= now)
        {
            return Refused(OrderCommandOutcome.InvalidInput, "A new expiry must be later than " + now + ", not " + e + ".");
        }

        if (revised.Fallback?.Expiry is { } fallbackExpiry && revised.Expiry is { } newExpiry && fallbackExpiry <= newExpiry)
        {
            return Refused(OrderCommandOutcome.InvalidInput, "The fallback order would expire before it starts.");
        }

        if (InvalidCommand(revised.Command) is { } problem)
        {
            return Refused(OrderCommandOutcome.InvalidInput, problem);
        }

        order.Terms = revised;
        var notices = new List<StandingOrderNotice>();
        if (order.IsAwaitingRenewal && expiry is not null)
        {
            Move(order, StandingOrderState.Active, null, now);
        }

        notices.Add(Notice(NoticeKind.Revised, order, now));
        return Accepted(notices);
    }

    /// <summary>
    /// Cancels a live order at <paramref name="now"/> (CMD-ORDER-CANCEL). What it has committed
    /// stays committed.
    /// </summary>
    public OrderCommandResult Cancel(ulong issuer, ulong orderId, Instant now)
    {
        if (Live(issuer, orderId, out var refusal) is not { } order)
        {
            return refusal!;
        }

        var notices = new List<StandingOrderNotice>();
        End(order, StandingOrderState.Cancelled, null, now, notices);
        return Accepted(notices);
    }

    /// <summary>
    /// Settles whatever is due at <paramref name="at"/> for every live order (priority, then ID):
    /// completion, then expiry under its policy. The run calls this at a phase's start before that
    /// phase's commands, so an expiry at the start comes first, as it does mid-phase. A fallback
    /// started here is committed by the <see cref="Commit"/> that follows. Returns what to publish.
    /// </summary>
    public IReadOnlyList<StandingOrderNotice> SettleDue(Instant at)
    {
        var notices = new List<StandingOrderNotice>();
        foreach (var order in LiveInCommitOrder())
        {
            SettleOrder(order, at, notices, started: null);
        }

        return notices;
    }

    /// <summary>
    /// Phase stage 3 at the start of <paramref name="phase"/>: settles what is due at its start
    /// (again, so a revision just applied is taken into account), then commits each live order
    /// once (priority, then ID). Returns what to publish.
    /// </summary>
    public IReadOnlyList<StandingOrderNotice> Commit(TimeInterval phase)
    {
        var notices = new List<StandingOrderNotice>(SettleDue(phase.Start));
        foreach (var order in LiveInCommitOrder())
        {
            CommitOrder(order, phase, notices);
        }

        return notices;
    }

    /// <summary>
    /// The next instant at which something is due for order <paramref name="orderId"/>: the end of
    /// its required active time if it keeps progressing, or its expiry. Null if nothing is.
    /// </summary>
    public Instant? NextDue(ulong orderId)
    {
        if (Find(orderId) is not { } order || StandingOrderStateMachine.IsFinal(order.State))
        {
            return null;
        }

        var completion = order.CompletionDue;
        var expiry = order.IsAwaitingRenewal ? null : order.Terms.Expiry;
        return (completion, expiry) switch
        {
            ({ } c, { } e) => c < e ? c : e,
            ({ } c, null) => c,
            (null, var e) => e,
        };
    }

    /// <summary>
    /// Settles whatever is due for order <paramref name="orderId"/> at the start of
    /// <paramref name="rest"/>, an instant inside a phase whose remainder is <paramref name="rest"/>:
    /// completion first, then expiry under its policy (PROC-ORDER-EXPIRY). A fallback order
    /// started here is committed at once for the rest of the phase, so it never runs unchecked.
    /// Does nothing if nothing is due, so a stale call is harmless. Returns what to publish.
    /// </summary>
    public IReadOnlyList<StandingOrderNotice> Settle(ulong orderId, TimeInterval rest)
    {
        if (Find(orderId) is not { } order)
        {
            return NoNotices;
        }

        var notices = new List<StandingOrderNotice>();
        var started = new List<StandingOrder>();
        SettleOrder(order, rest.Start, notices, started);
        foreach (var fallback in started)
        {
            CommitOrder(fallback, rest, notices);
        }

        return notices;
    }

    private void SettleOrder(StandingOrder order, Instant at, List<StandingOrderNotice> notices, List<StandingOrder>? started)
    {
        if (StandingOrderStateMachine.IsFinal(order.State))
        {
            return;
        }

        if (order.CompletionDue is { } due && due <= at)
        {
            End(order, StandingOrderState.Completed, null, at, notices);
            return;
        }

        if (order.Terms.Expiry is not { } expiry || expiry > at || order.IsAwaitingRenewal)
        {
            return;
        }

        switch (order.Terms.ExpiryPolicy)
        {
            case ExpiryPolicy.Expire:
                End(order, StandingOrderState.Expired, null, at, notices);
                break;
            case ExpiryPolicy.RenewPrompt:
                Move(order, StandingOrderState.Paused, OrderReason.AwaitingRenewal, at);
                notices.Add(Notice(NoticeKind.RenewalNeeded, order, at));
                break;
            case ExpiryPolicy.FallbackOrder:
                End(order, StandingOrderState.Expired, null, at, notices);
                var fallback = Add(order.Terms.Fallback!, at, notices);
                started?.Add(fallback);
                break;
            default:
                throw new InvalidOperationException("Order " + Id(order.OrderId) + " has an expiry but no expiry policy.");
        }
    }

    private void CommitOrder(StandingOrder order, TimeInterval phase, List<StandingOrderNotice> notices)
    {
        var now = phase.Start;
        var terms = order.Terms;
        if (order.IsAwaitingRenewal)
        {
            return;
        }

        if (!order.Started)
        {
            if (!terms.StartCondition!.Holds(order, now))
            {
                Move(order, StandingOrderState.Paused, OrderReason.WaitingForStartCondition, now);
                return;
            }

            order.Started = true;
        }

        foreach (var rule in terms.SuspensionRules)
        {
            if (rule.Suspends(order, now))
            {
                Move(order, StandingOrderState.Paused, OrderReason.SuspensionRule, now);
                return;
            }
        }

        // A paused order whose required time was revised below what it has already done is
        // complete as soon as it may run again; it takes no further step.
        if (terms.Command.RequiredActiveSeconds is { } required && order.ActiveSecondsAt(now) >= required)
        {
            Move(order, StandingOrderState.Active, null, now);
            End(order, StandingOrderState.Completed, null, now, notices);
            return;
        }

        var step = _executor.Plan(order, phase) ?? throw new InvalidOperationException("The executor planned no step for order " + Id(order.OrderId) + ".");
        if (Blocked(order, step, now) is { } reason)
        {
            if (terms.ExceptionPolicy.For(reason) == BlockResponse.Fail)
            {
                End(order, StandingOrderState.Failed, reason, now, notices);
            }
            else
            {
                Move(order, StandingOrderState.Paused, reason, now);
            }

            return;
        }

        order.AddCommitted(step.Cost);
        _executor.Apply(order, step, phase);
        Move(order, step.Fulfilment == Fulfilment.Partial ? StandingOrderState.Partial : StandingOrderState.Active, null, now);
    }

    private static OrderReason? Blocked(StandingOrder order, OrderStep step, Instant now)
    {
        if (step.Fulfilment == Fulfilment.Impossible)
        {
            return OrderReason.Impossible;
        }

        if (step.Fulfilment == Fulfilment.Unaffordable)
        {
            return OrderReason.Unaffordable;
        }

        foreach (var constraint in order.Terms.Constraints)
        {
            if (!constraint.Allows(order, step))
            {
                return OrderReason.Impossible;
            }
        }

        if (order.Terms.Limits.SpendingCap is { } cap && checked(order.CommittedCost + step.Cost) > cap)
        {
            return OrderReason.Unaffordable;
        }

        // Spec section 7: no irreversible action continues without authority.
        if (step.Irreversible && !order.Terms.Authority.Holds(order, now))
        {
            return OrderReason.Unauthorised;
        }

        return null;
    }

    private StandingOrder Add(StandingOrderTerms terms, Instant now, List<StandingOrderNotice> notices)
    {
        var waiting = terms.StartCondition is not null;
        var order = new StandingOrder(
            terms,
            now,
            waiting ? StandingOrderState.Paused : StandingOrderState.Active,
            waiting ? OrderReason.WaitingForStartCondition : null);
        var index = IndexOf(terms.OrderId);
        if (index >= 0)
        {
            throw new InvalidOperationException("Order " + Id(terms.OrderId) + " already exists.");
        }

        _orders.Insert(~index, order);
        _history.Add(new StandingOrderTransition(order.OrderId, now, null, order.State, order.Reason));
        notices.Add(Notice(NoticeKind.Issued, order, now));
        return order;
    }

    private void End(StandingOrder order, StandingOrderState to, OrderReason? reason, Instant at, List<StandingOrderNotice> notices)
    {
        Move(order, to, reason, at);
        notices.Add(Notice(NoticeKind.Ended, order, at));
    }

    private void Move(StandingOrder order, StandingOrderState to, OrderReason? reason, Instant at)
    {
        if (order.State == to && order.Reason == reason)
        {
            return;
        }

        var from = order.State;
        order.Move(to, reason, at);
        _history.Add(new StandingOrderTransition(order.OrderId, at, from, to, reason));
    }

    private StandingOrder? Live(ulong issuer, ulong orderId, out OrderCommandResult? refusal)
    {
        refusal = null;
        if (Find(orderId) is not { } order)
        {
            refusal = Refused(OrderCommandOutcome.InvalidInput, "There is no order " + Id(orderId) + ".");
            return null;
        }

        // Pass 1 has no offices, so only the issuer itself may revise or cancel; successor offices arrive with OS-INST (Pass 5).
        if (issuer != order.Terms.Issuer)
        {
            refusal = Refused(OrderCommandOutcome.Unauthorised, "Only order " + Id(orderId) + "'s issuer, " + Id(order.Terms.Issuer) + ", may change it.");
            return null;
        }

        if (StandingOrderStateMachine.IsFinal(order.State))
        {
            refusal = Refused(OrderCommandOutcome.RuleRejection, "Order " + Id(orderId) + " has already ended (" + order.State + ").");
            return null;
        }

        return order;
    }

    private List<StandingOrder> LiveInCommitOrder()
    {
        var live = new List<StandingOrder>();
        foreach (var order in _orders)
        {
            if (!StandingOrderStateMachine.IsFinal(order.State))
            {
                live.Add(order);
            }
        }

        // Priority first, then ID; IDs are unique, so the order is total.
        live.Sort(static (a, b) =>
        {
            var c = a.Terms.Priority.CompareTo(b.Terms.Priority);
            return c != 0 ? c : a.OrderId.CompareTo(b.OrderId);
        });
        return live;
    }

    private bool ReservedAsFallback(ulong orderId)
    {
        foreach (var order in _orders)
        {
            if (StandingOrderStateMachine.IsFinal(order.State))
            {
                continue;
            }

            for (var fallback = order.Terms.Fallback; fallback is not null; fallback = fallback.Fallback)
            {
                if (fallback.OrderId == orderId)
                {
                    return true;
                }
            }
        }

        return false;
    }

    private string? Invalid(StandingOrderTerms terms, Instant issuedAt)
    {
        var ids = new List<ulong>();
        for (var t = terms; t is not null; t = t.Fallback)
        {
            if (t.Authority is null || t.Command is null || t.Limits is null || t.Constraints is null || t.SuspensionRules is null || t.ExceptionPolicy is null)
            {
                return "Order " + Id(t.OrderId) + " is missing its authority, command, limits, constraints, suspension rules or exception policy.";
            }

            if (ids.Contains(t.OrderId) || (t != terms && (Find(t.OrderId) is not null || ReservedAsFallback(t.OrderId))))
            {
                return "Fallback order ID " + Id(t.OrderId) + " is already in use.";
            }

            ids.Add(t.OrderId);
            if (t.Issuer != terms.Issuer)
            {
                return "A fallback order must have the same issuer as the order it replaces.";
            }

            if (t.Expiry is { } expiry && expiry <= issuedAt)
            {
                return "Order " + Id(t.OrderId) + "'s expiry, " + expiry + ", must be later than " + issuedAt + ".";
            }

            if ((t.Expiry is null) != (t.ExpiryPolicy is null))
            {
                return "Order " + Id(t.OrderId) + " needs an expiry policy if, and only if, it has an expiry.";
            }

            if (t.ExpiryPolicy is { } policy && policy is not (ExpiryPolicy.Expire or ExpiryPolicy.RenewPrompt or ExpiryPolicy.FallbackOrder))
            {
                return "Order " + Id(t.OrderId) + " has an undefined expiry policy.";
            }

            if ((t.ExpiryPolicy == ExpiryPolicy.FallbackOrder) != (t.Fallback is not null))
            {
                return "Order " + Id(t.OrderId) + " needs a fallback order if, and only if, its expiry policy is the fallback order.";
            }

            if (t.Fallback?.Expiry is { } fallbackExpiry && fallbackExpiry <= t.Expiry)
            {
                return "Order " + Id(t.Fallback.OrderId) + " would expire before it starts.";
            }

            if (InvalidCommand(t.Command) is { } problem)
            {
                return problem;
            }

            // The fallback starts at this order's expiry.
            issuedAt = t.Expiry ?? issuedAt;
        }

        return null;
    }

    private static string? InvalidCommand(StandingOrderCommand command) =>
        command.RequiredActiveSeconds is <= 0 ? "A required active time must be positive." : null;

    private int IndexOf(ulong orderId)
    {
        int lo = 0, hi = _orders.Count - 1;
        while (lo <= hi)
        {
            var mid = lo + ((hi - lo) / 2);
            var c = _orders[mid].OrderId.CompareTo(orderId);
            if (c == 0)
            {
                return mid;
            }

            if (c < 0)
            {
                lo = mid + 1;
            }
            else
            {
                hi = mid - 1;
            }
        }

        return ~lo;
    }

    private static void WriteTransition(CanonicalWriter writer, StandingOrderTransition transition)
    {
        writer.WriteUInt64(transition.OrderId);
        writer.WriteInstant(transition.At);
        writer.WriteOptionalInt32((int?)transition.From);
        writer.WriteInt32((int)transition.To);
        writer.WriteOptionalInt32((int?)transition.Reason);
    }

    private static StandingOrderNotice Notice(NoticeKind kind, StandingOrder order, Instant at) =>
        new(kind, order.OrderId, at, order.State, order.Reason);

    private static OrderCommandResult Accepted(List<StandingOrderNotice> notices) => new(OrderCommandOutcome.Accepted, null, notices);

    private static OrderCommandResult Refused(OrderCommandOutcome outcome, string why) => new(outcome, why, NoNotices);

    private static string Id(ulong id) => id.ToString(CultureInfo.InvariantCulture);
}
