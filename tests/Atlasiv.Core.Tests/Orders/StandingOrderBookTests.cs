using System;
using System.Linq;
using Atlasiv.Core.Numerics;
using Atlasiv.Core.Orders;
using Atlasiv.Core.Replay;
using Atlasiv.Core.Time;
using Xunit;
using static Atlasiv.Core.Tests.Orders.OrderHarness;

namespace Atlasiv.Core.Tests.Orders;

/// <summary>
/// The standing-order book, which owns every standing order (OS-TIME; Phase 0 ENT-STANDING_ORDER,
/// CMD-ORDER-ISSUE, CMD-ORDER-REVISE, CMD-ORDER-CANCEL, PROC-ORDER-EXPIRY; Pass 1 spec section 7).
/// Dates are astronomical year-month-day (year -9,999 = 10,000 BCE); phases are the 1-year step's
/// quarters.
/// </summary>
public sealed class StandingOrderBookTests
{
    private readonly ScriptedExecutor _executor = new();

    private StandingOrderBook NewBook() => new(_executor);

    [Fact]
    public void An_issued_order_is_active_and_each_phase_commits_its_step_and_books_its_cost()
    {
        var book = NewBook();
        var q1 = Quarter(-9999, 1);
        var q2 = Quarter(-9999, 4);

        var outcome = book.Issue(Issuer, Terms(1), q1.Start);
        _executor.Default = new OrderStep(Fulfilment.Full, cost: 250, irreversible: false);
        book.Commit(q1);
        book.Commit(q2);

        Assert.Equal(OrderCommandOutcome.Accepted, outcome.Outcome);
        var order = book.Find(1)!;
        Assert.Equal(StandingOrderState.Active, order.State);
        Assert.Equal(q1.Start, order.IssuedAt);
        Assert.Equal(500, order.CommittedCost);
        Assert.Equal([q1.Start, q2.Start], _executor.Applied.Select(a => a.At));
        Assert.Equal([new StandingOrderNotice(NoticeKind.Issued, 1, q1.Start, StandingOrderState.Active, null)], outcome.Notices);
    }

    // ---- State hash and the J7-Q6 lifecycle projection ----------------------------------------

    [Fact]
    public void The_lifecycle_projection_leaves_out_committed_cost_and_the_state_includes_it()
    {
        var free = new ScriptedExecutor();
        var paid = new ScriptedExecutor { Default = new OrderStep(Fulfilment.Full, cost: 250, irreversible: false) };
        var (a, b) = (new StandingOrderBook(free), new StandingOrderBook(paid));
        foreach (var book in new[] { a, b })
        {
            book.Issue(Issuer, Terms(1), Quarter(-9999, 1).Start);
            book.Commit(Quarter(-9999, 1));
        }

        var at = Quarter(-9999, 4).Start;
        Assert.Equal(Lifecycle(a, at), Lifecycle(b, at));
        Assert.NotEqual(State(a), State(b));
    }

    [Fact]
    public void The_lifecycle_projection_covers_the_orders_terms_and_active_time()
    {
        var (a, b) = (NewBook(), NewBook());
        a.Issue(Issuer, Terms(1, label: "dig"), Quarter(-9999, 1).Start);
        b.Issue(Issuer, Terms(1, label: "build"), Quarter(-9999, 1).Start);

        Assert.NotEqual(Lifecycle(a, Quarter(-9999, 4).Start), Lifecycle(b, Quarter(-9999, 4).Start));
        Assert.NotEqual(Lifecycle(a, Quarter(-9999, 4).Start), Lifecycle(a, Quarter(-9999, 7).Start));
    }

    private static byte[] Lifecycle(StandingOrderBook book, Instant at)
    {
        var writer = new CanonicalWriter();
        book.WriteLifecycle(writer, at);
        return writer.ToArray();
    }

    private static byte[] State(StandingOrderBook book)
    {
        var writer = new CanonicalWriter();
        book.WriteState(writer);
        return writer.ToArray();
    }

    // ---- Start condition and suspension rules -------------------------------------------------

    [Fact]
    public void An_order_waits_paused_until_its_start_condition_holds_and_commits_nothing_meanwhile()
    {
        var book = NewBook();
        var harvest = new Switch();
        book.Issue(Issuer, Terms(1, start: harvest), Quarter(-9999, 1).Start);

        book.Commit(Quarter(-9999, 1));
        book.Commit(Quarter(-9999, 4));
        var waiting = (book.Find(1)!.State, book.Find(1)!.Reason, _executor.Applied.Count);
        harvest.On = true;
        book.Commit(Quarter(-9999, 7));
        harvest.On = false;                       // once started, the start condition is not asked again
        book.Commit(Quarter(-9999, 10));

        Assert.Equal((StandingOrderState.Paused, OrderReason.WaitingForStartCondition, 0), waiting);
        Assert.Equal(StandingOrderState.Active, book.Find(1)!.State);
        Assert.Equal([Date(-9999, 7, 1), Date(-9999, 10, 1)], _executor.Applied.Select(a => a.At));
    }

    [Fact]
    public void A_suspension_rule_pauses_the_order_and_it_resumes_when_the_rule_stops_holding()
    {
        var book = NewBook();
        var drought = new Switch();
        book.Issue(Issuer, Terms(1, suspension: [drought]), Quarter(-9999, 1).Start);

        book.Commit(Quarter(-9999, 1));
        drought.On = true;
        book.Commit(Quarter(-9999, 4));
        var suspended = (book.Find(1)!.State, book.Find(1)!.Reason);
        drought.On = false;
        book.Commit(Quarter(-9999, 7));

        Assert.Equal((StandingOrderState.Paused, OrderReason.SuspensionRule), suspended);
        Assert.Equal((StandingOrderState.Active, (OrderReason?)null), (book.Find(1)!.State, book.Find(1)!.Reason));
        Assert.Equal([Date(-9999, 1, 1), Date(-9999, 7, 1)], _executor.Applied.Select(a => a.At));
    }

    // ---- Blocked steps ------------------------------------------------------------------------

    [Theory]
    [InlineData(Fulfilment.Impossible, OrderReason.Impossible)]
    [InlineData(Fulfilment.Unaffordable, OrderReason.Unaffordable)]
    public void A_blocked_step_pauses_under_a_pause_policy_and_commits_nothing(Fulfilment fulfilment, OrderReason reason)
    {
        var book = NewBook();
        book.Issue(Issuer, Terms(1, exceptions: PauseOnAll), Quarter(-9999, 1).Start);
        _executor.Next(1, new OrderStep(fulfilment, cost: 999, irreversible: false));

        var notices = book.Commit(Quarter(-9999, 1));

        Assert.Equal((StandingOrderState.Paused, (OrderReason?)reason), (book.Find(1)!.State, book.Find(1)!.Reason));
        Assert.Equal(0, book.Find(1)!.CommittedCost);
        Assert.Empty(_executor.Applied);
        Assert.Empty(notices);
    }

    [Theory]
    [InlineData(Fulfilment.Impossible, OrderReason.Impossible)]
    [InlineData(Fulfilment.Unaffordable, OrderReason.Unaffordable)]
    public void A_blocked_step_fails_the_order_under_a_fail_policy_and_reports_the_end(Fulfilment fulfilment, OrderReason reason)
    {
        var book = NewBook();
        var q1 = Quarter(-9999, 1);
        book.Issue(Issuer, Terms(1, exceptions: FailOnAll), q1.Start);
        _executor.Next(1, new OrderStep(fulfilment, cost: 999, irreversible: false));

        var notices = book.Commit(q1);

        Assert.Equal([new StandingOrderNotice(NoticeKind.Ended, 1, q1.Start, StandingOrderState.Failed, reason)], notices);
        Assert.Equal(q1.Start, book.Find(1)!.EndedAt);
        Assert.Empty(_executor.Applied);
    }

    [Fact]
    public void Each_kind_of_block_follows_its_own_response_in_the_exception_policy()
    {
        var book = NewBook();
        var policy = new ExceptionPolicy(onImpossible: BlockResponse.Fail, onUnaffordable: BlockResponse.Pause, onUnauthorised: BlockResponse.Fail);
        book.Issue(Issuer, Terms(1, exceptions: policy), Quarter(-9999, 1).Start);
        book.Issue(Issuer, Terms(2, exceptions: policy), Quarter(-9999, 1).Start);
        _executor.Next(1, new OrderStep(Fulfilment.Impossible, 0, irreversible: false));
        _executor.Next(2, new OrderStep(Fulfilment.Unaffordable, 0, irreversible: false));

        book.Commit(Quarter(-9999, 1));

        Assert.Equal(StandingOrderState.Failed, book.Find(1)!.State);
        Assert.Equal(StandingOrderState.Paused, book.Find(2)!.State);
    }

    [Fact]
    public void A_step_that_breaks_a_constraint_counts_as_impossible()
    {
        var book = NewBook();
        book.Issue(Issuer, Terms(1, constraints: [new NoIrreversibleSteps()]), Quarter(-9999, 1).Start);
        _executor.Next(1, new OrderStep(Fulfilment.Full, cost: 10, irreversible: true));

        book.Commit(Quarter(-9999, 1));

        Assert.Equal((StandingOrderState.Paused, (OrderReason?)OrderReason.Impossible), (book.Find(1)!.State, book.Find(1)!.Reason));
        Assert.Empty(_executor.Applied);
    }

    [Fact]
    public void A_step_that_would_pass_the_spending_cap_counts_as_unaffordable_and_the_cap_itself_may_be_reached()
    {
        var book = NewBook();
        book.Issue(Issuer, Terms(1, limits: new OrderLimits(spendingCap: 500)), Quarter(-9999, 1).Start);
        _executor.Default = new OrderStep(Fulfilment.Full, cost: 250, irreversible: false);

        book.Commit(Quarter(-9999, 1));
        book.Commit(Quarter(-9999, 4));
        book.Commit(Quarter(-9999, 7));

        Assert.Equal(500, book.Find(1)!.CommittedCost);
        Assert.Equal((StandingOrderState.Paused, (OrderReason?)OrderReason.Unaffordable), (book.Find(1)!.State, book.Find(1)!.Reason));
        Assert.Equal(2, _executor.Applied.Count);
    }

    [Fact]
    public void No_irreversible_step_goes_ahead_without_authority()
    {
        var book = NewBook();
        var authority = Authority.Granted();
        book.Issue(Issuer, Terms(1, authority: authority), Quarter(-9999, 1).Start);
        _executor.Default = new OrderStep(Fulfilment.Full, cost: 100, irreversible: true);

        book.Commit(Quarter(-9999, 1));
        authority.Held = false;
        book.Commit(Quarter(-9999, 4));
        var withdrawn = (book.Find(1)!.State, book.Find(1)!.Reason, book.Find(1)!.CommittedCost);
        authority.Held = true;
        book.Commit(Quarter(-9999, 7));

        Assert.Equal((StandingOrderState.Paused, (OrderReason?)OrderReason.Unauthorised, 100L), withdrawn);
        Assert.Equal([Date(-9999, 1, 1), Date(-9999, 7, 1)], _executor.Applied.Select(a => a.At));
        Assert.Equal(StandingOrderState.Active, book.Find(1)!.State);
    }

    [Fact]
    public void A_reversible_step_continues_while_authority_is_withdrawn()
    {
        var book = NewBook();
        book.Issue(Issuer, Terms(1, authority: new Authority { Held = false }), Quarter(-9999, 1).Start);

        book.Commit(Quarter(-9999, 1));

        Assert.Equal(StandingOrderState.Active, book.Find(1)!.State);
        Assert.Single(_executor.Applied);
    }

    [Fact]
    public void A_partly_fulfilled_step_makes_the_order_partial_and_a_full_one_makes_it_active_again()
    {
        var book = NewBook();
        book.Issue(Issuer, Terms(1), Quarter(-9999, 1).Start);
        _executor.Next(1, new OrderStep(Fulfilment.Partial, cost: 40, irreversible: false));

        book.Commit(Quarter(-9999, 1));
        var partial = book.Find(1)!.State;
        _executor.Next(1, new OrderStep(Fulfilment.Full, cost: 60, irreversible: false));
        book.Commit(Quarter(-9999, 4));

        Assert.Equal(StandingOrderState.Partial, partial);
        Assert.Equal(StandingOrderState.Active, book.Find(1)!.State);
        Assert.Equal(100, book.Find(1)!.CommittedCost);
    }

    [Fact]
    public void Orders_commit_by_priority_then_by_ID_whatever_order_they_were_issued_in()
    {
        var book = NewBook();
        var start = Quarter(-9999, 1).Start;
        book.Issue(Issuer, Terms(5, priority: 0), start);
        book.Issue(Issuer, Terms(3, priority: 1), start);
        book.Issue(Issuer, Terms(9, priority: -2), start);
        book.Issue(Issuer, Terms(1, priority: 0), start);

        book.Commit(Quarter(-9999, 1));

        Assert.Equal([9ul, 1ul, 5ul, 3ul], _executor.Applied.Select(a => a.OrderId));
        Assert.Equal([1ul, 3ul, 5ul, 9ul], book.Orders.Select(o => o.OrderId));
    }

    // ---- No refunds ---------------------------------------------------------------------------

    [Fact]
    public void An_interrupted_order_keeps_everything_it_committed_when_it_is_suspended_and_then_cancelled()
    {
        // Phase 0 fixture FX0-INTERRUPT: work done before suspension stays done; nothing is refunded.
        var book = NewBook();
        var stop = new Switch();
        book.Issue(Issuer, Terms(1, suspension: [stop]), Quarter(-9999, 1).Start);
        _executor.Default = new OrderStep(Fulfilment.Full, cost: 120, irreversible: true);
        book.Commit(Quarter(-9999, 1));
        stop.On = true;
        book.Commit(Quarter(-9999, 4));

        var result = book.Cancel(Issuer, 1, Quarter(-9999, 7).Start);

        Assert.Equal(OrderCommandOutcome.Accepted, result.Outcome);
        Assert.Equal(StandingOrderState.Cancelled, book.Find(1)!.State);
        Assert.Equal(120, book.Find(1)!.CommittedCost);
        Assert.Equal([new StandingOrderNotice(NoticeKind.Ended, 1, Date(-9999, 7, 1), StandingOrderState.Cancelled, null)], result.Notices);
    }

    [Theory]
    [InlineData(StandingOrderState.Failed)]
    [InlineData(StandingOrderState.Expired)]
    [InlineData(StandingOrderState.Cancelled)]
    public void Ending_an_order_any_way_leaves_its_committed_cost_unchanged(StandingOrderState ending)
    {
        var book = NewBook();
        book.Issue(Issuer, Terms(1, exceptions: FailOnAll, expiry: Date(-9999, 7, 1), expiryPolicy: ExpiryPolicy.Expire), Quarter(-9999, 1).Start);
        _executor.Default = new OrderStep(Fulfilment.Full, cost: 300, irreversible: false);
        book.Commit(Quarter(-9999, 1));
        book.Commit(Quarter(-9999, 4));

        switch (ending)
        {
            case StandingOrderState.Failed:
                _executor.Default = new OrderStep(Fulfilment.Impossible, cost: 0, irreversible: false);
                book.Commit(new TimeInterval(Date(-9999, 6, 1), Date(-9999, 7, 1)));
                break;
            case StandingOrderState.Expired:
                book.Commit(Quarter(-9999, 7));
                break;
            default:
                book.Cancel(Issuer, 1, Date(-9999, 6, 1));
                break;
        }

        Assert.Equal(ending, book.Find(1)!.State);
        Assert.Equal(600, book.Find(1)!.CommittedCost);
    }

    // ---- Required active time -----------------------------------------------------------------

    [Fact]
    public void An_order_completes_exactly_when_its_required_active_time_has_elapsed()
    {
        var book = NewBook();
        var issued = Date(-9999, 1, 1);
        const long required = 200L * 86_400;
        book.Issue(Issuer, Terms(1, requiredActiveSeconds: required), issued);
        book.Commit(Quarter(-9999, 1));
        book.Commit(Quarter(-9999, 4));

        var due = book.NextDue(1);
        var notices = book.Settle(1, new TimeInterval(due!.Value, Date(-9999, 10, 1)));

        Assert.Equal(issued.AddSeconds(required), due);
        Assert.Equal([new StandingOrderNotice(NoticeKind.Ended, 1, issued.AddSeconds(required), StandingOrderState.Completed, null)], notices);
        Assert.Equal(required, book.Find(1)!.ActiveSecondsAt(due.Value));
    }

    [Fact]
    public void Time_spent_paused_does_not_count_toward_the_required_active_time()
    {
        var book = NewBook();
        var stop = new Switch();
        const long required = 200L * 86_400;
        book.Issue(Issuer, Terms(1, requiredActiveSeconds: required, suspension: [stop]), Date(-9999, 1, 1));
        book.Commit(Quarter(-9999, 1));
        stop.On = true;
        book.Commit(Quarter(-9999, 4));          // paused for the April quarter
        stop.On = false;
        book.Commit(Quarter(-9999, 7));

        var activeBeforePause = Date(-9999, 4, 1).SecondsSince(Date(-9999, 1, 1));
        Assert.Equal(Date(-9999, 7, 1).AddSeconds(required - activeBeforePause), book.NextDue(1));
    }

    [Fact]
    public void Settling_when_nothing_is_due_changes_nothing()
    {
        var book = NewBook();
        book.Issue(Issuer, Terms(1, requiredActiveSeconds: 1_000_000), Date(-9999, 1, 1));

        var notices = book.Settle(1, new TimeInterval(Date(-9999, 1, 2), Date(-9999, 4, 1)));

        Assert.Empty(notices);
        Assert.Equal(StandingOrderState.Active, book.Find(1)!.State);
        Assert.Empty(book.Settle(42, new TimeInterval(Date(-9999, 1, 2), Date(-9999, 4, 1))));
    }

    // ---- Expiry (INV-TIME-03, PROC-ORDER-EXPIRY) ----------------------------------------------

    [Fact]
    public void An_order_expiring_exactly_at_a_phase_start_is_ended_there_and_does_not_commit_in_that_phase()
    {
        var book = NewBook();
        book.Issue(Issuer, Terms(1, expiry: Date(-9999, 4, 1), expiryPolicy: ExpiryPolicy.Expire), Date(-9999, 1, 1));

        book.Commit(Quarter(-9999, 1));
        var notices = book.Commit(Quarter(-9999, 4));

        Assert.Equal([new StandingOrderNotice(NoticeKind.Ended, 1, Date(-9999, 4, 1), StandingOrderState.Expired, null)], notices);
        Assert.Equal([Date(-9999, 1, 1)], _executor.Applied.Select(a => a.At));
        Assert.Null(book.NextDue(1));
    }

    [Fact]
    public void An_expiry_mid_phase_is_due_at_its_exact_instant()
    {
        var book = NewBook();
        var expiry = Instant.FromDate(new CalendarDate(-9999, 5, 17), 13, 0, 0);
        book.Issue(Issuer, Terms(1, expiry: expiry, expiryPolicy: ExpiryPolicy.Expire), Date(-9999, 1, 1));
        book.Commit(Quarter(-9999, 1));
        book.Commit(Quarter(-9999, 4));
        var due = book.NextDue(1);

        var early = book.Settle(1, new TimeInterval(expiry.AddSeconds(-1), Date(-9999, 7, 1)));
        var onTime = book.Settle(1, new TimeInterval(expiry, Date(-9999, 7, 1)));
        book.Commit(Quarter(-9999, 7));

        Assert.Equal(expiry, due);
        Assert.Empty(early);
        Assert.Equal([new StandingOrderNotice(NoticeKind.Ended, 1, expiry, StandingOrderState.Expired, null)], onTime);
        Assert.Equal(2, _executor.Applied.Count);
    }

    [Fact]
    public void Completion_and_expiry_at_the_same_instant_complete_the_order()
    {
        var book = NewBook();
        var issued = Date(-9999, 1, 1);
        book.Issue(Issuer, Terms(1, requiredActiveSeconds: Date(-9999, 4, 1).SecondsSince(issued), expiry: Date(-9999, 4, 1), expiryPolicy: ExpiryPolicy.Expire), issued);
        book.Commit(Quarter(-9999, 1));

        book.Commit(Quarter(-9999, 4));

        Assert.Equal(StandingOrderState.Completed, book.Find(1)!.State);
    }

    [Fact]
    public void A_renew_prompt_order_pauses_at_expiry_asks_for_renewal_and_commits_nothing_until_renewed()
    {
        var book = NewBook();
        book.Issue(Issuer, Terms(1, expiry: Date(-9999, 4, 1), expiryPolicy: ExpiryPolicy.RenewPrompt), Date(-9999, 1, 1));
        book.Commit(Quarter(-9999, 1));

        var atExpiry = book.Commit(Quarter(-9999, 4));
        book.Commit(Quarter(-9999, 7));
        var dueWhileAwaiting = book.NextDue(1);
        var renewal = book.Revise(Issuer, 1, command: null, expiry: Date(-9998, 1, 1), now: Date(-9999, 10, 1));
        book.Commit(Quarter(-9999, 10));

        Assert.Equal([new StandingOrderNotice(NoticeKind.RenewalNeeded, 1, Date(-9999, 4, 1), StandingOrderState.Paused, OrderReason.AwaitingRenewal)], atExpiry);
        Assert.Null(dueWhileAwaiting);
        Assert.Equal(Date(-9998, 1, 1), book.NextDue(1));
        Assert.Equal(OrderCommandOutcome.Accepted, renewal.Outcome);
        Assert.Equal([new StandingOrderNotice(NoticeKind.Revised, 1, Date(-9999, 10, 1), StandingOrderState.Active, null)], renewal.Notices);
        Assert.Equal([Date(-9999, 1, 1), Date(-9999, 10, 1)], _executor.Applied.Select(a => a.At));
    }

    [Fact]
    public void A_renew_prompt_order_awaiting_renewal_can_be_cancelled_instead()
    {
        var book = NewBook();
        book.Issue(Issuer, Terms(1, expiry: Date(-9999, 4, 1), expiryPolicy: ExpiryPolicy.RenewPrompt), Date(-9999, 1, 1));
        book.Commit(Quarter(-9999, 4));

        book.Cancel(Issuer, 1, Date(-9999, 7, 1));

        Assert.Equal(StandingOrderState.Cancelled, book.Find(1)!.State);
        Assert.Null(book.NextDue(1));
    }

    [Fact]
    public void A_fallback_order_policy_ends_the_order_and_starts_its_fallback_at_the_same_instant()
    {
        var book = NewBook();
        var fallback = Terms(2, label: "garrison");
        book.Issue(Issuer, Terms(1, expiry: Date(-9999, 4, 1), expiryPolicy: ExpiryPolicy.FallbackOrder, fallback: fallback), Date(-9999, 1, 1));
        book.Commit(Quarter(-9999, 1));

        var notices = book.Commit(Quarter(-9999, 4));

        Assert.Equal(
            [
                new StandingOrderNotice(NoticeKind.Ended, 1, Date(-9999, 4, 1), StandingOrderState.Expired, null),
                new StandingOrderNotice(NoticeKind.Issued, 2, Date(-9999, 4, 1), StandingOrderState.Active, null),
            ],
            notices);
        Assert.Equal(Date(-9999, 4, 1), book.Find(2)!.IssuedAt);
        Assert.Equal([(1ul, Date(-9999, 1, 1)), (2ul, Date(-9999, 4, 1))], _executor.Applied.Select(a => (a.OrderId, a.At)));
    }

    // ---- Command checks -----------------------------------------------------------------------

    [Fact]
    public void Issuing_under_an_ID_already_used_changes_nothing_in_any_later_phase()
    {
        // CMD-ORDER-ISSUE is idempotent per key: a retry or replay never issues the order twice.
        var book = NewBook();
        var terms = Terms(1);
        book.Issue(Issuer, terms, Date(-9999, 1, 1));
        book.Cancel(Issuer, 1, Date(-9999, 4, 1));

        var again = book.Issue(Issuer, terms, Date(-9999, 1, 1));
        var later = book.Issue(Issuer, Terms(1), Date(-9999, 7, 1));

        Assert.Equal((OrderCommandOutcome.AlreadyApplied, 0), (again.Outcome, again.Notices.Count));
        Assert.Equal((OrderCommandOutcome.AlreadyApplied, 0), (later.Outcome, later.Notices.Count));
        Assert.Equal(StandingOrderState.Cancelled, Assert.Single(book.Orders).State);
        Assert.Equal(2, book.History.Count);
    }

    [Fact]
    public void A_paused_order_whose_required_time_is_revised_below_what_it_has_done_completes_at_the_next_commit_without_a_step()
    {
        var book = NewBook();
        var stop = new Switch();
        book.Issue(Issuer, Terms(1, requiredActiveSeconds: 10_000_000, suspension: [stop]), Date(-9999, 1, 1));
        book.Commit(Quarter(-9999, 1));
        stop.On = true;
        book.Commit(Quarter(-9999, 4));
        book.Revise(Issuer, 1, new Work("short") { RequiredActiveSeconds = 1_000 }, null, Date(-9999, 7, 1));
        stop.On = false;

        var notices = book.Commit(Quarter(-9999, 7));

        Assert.Equal([new StandingOrderNotice(NoticeKind.Ended, 1, Date(-9999, 7, 1), StandingOrderState.Completed, null)], notices);
        Assert.Equal([Date(-9999, 1, 1)], _executor.Applied.Select(a => a.At));
    }

    [Fact]
    public void A_fallback_starting_mid_phase_is_committed_at_once_for_the_rest_of_the_phase()
    {
        var book = NewBook();
        var expiry = Date(-9999, 5, 10);
        var authority = new Authority { Held = false };
        book.Issue(Issuer, Terms(1, expiry: expiry, expiryPolicy: ExpiryPolicy.FallbackOrder, fallback: Terms(2, authority: authority, exceptions: FailOnAll)), Date(-9999, 1, 1));
        book.Commit(Quarter(-9999, 1));
        book.Commit(Quarter(-9999, 4));
        _executor.Next(2, new OrderStep(Fulfilment.Full, cost: 5, irreversible: true));

        var notices = book.Settle(1, new TimeInterval(expiry, Date(-9999, 7, 1)));

        Assert.Equal(
            [NoticeKind.Ended, NoticeKind.Issued, NoticeKind.Ended],
            notices.Select(n => n.Kind));
        Assert.Equal((StandingOrderState.Failed, (OrderReason?)OrderReason.Unauthorised, (Instant?)expiry), (book.Find(2)!.State, book.Find(2)!.Reason, book.Find(2)!.EndedAt));
    }

    [Fact]
    public void Negative_money_from_game_data_is_a_simulation_domain_error()
    {
        Assert.Throws<SimulationDomainException>(() => new OrderLimits(spendingCap: -1));
        Assert.Throws<SimulationDomainException>(() => new OrderStep(Fulfilment.Full, cost: -1, irreversible: false));
    }

    [Fact]
    public void Committed_cost_accumulates_past_the_64_bit_range_without_overflow()
    {
        var book = NewBook();
        book.Issue(Issuer, Terms(1), Date(-9999, 1, 1));
        _executor.Default = new OrderStep(Fulfilment.Full, cost: long.MaxValue, irreversible: false);

        book.Commit(Quarter(-9999, 1));
        book.Commit(Quarter(-9999, 4));

        Assert.Equal((Int128)long.MaxValue * 2, book.Find(1)!.CommittedCost);
    }

    public static TheoryData<string, StandingOrderTerms> MalformedTerms() => new()
    {
        { "expiry not after issue", Terms(1, expiry: Date(-9999, 1, 1), expiryPolicy: ExpiryPolicy.Expire) },
        { "expiry without policy", Terms(1, expiry: Date(-9999, 6, 1)) },
        { "policy without expiry", Terms(1, expiryPolicy: ExpiryPolicy.Expire) },
        { "undefined policy", Terms(1, expiry: Date(-9999, 6, 1), expiryPolicy: (ExpiryPolicy)9) },
        { "fallback policy without fallback", Terms(1, expiry: Date(-9999, 6, 1), expiryPolicy: ExpiryPolicy.FallbackOrder) },
        { "fallback without fallback policy", Terms(1, expiry: Date(-9999, 6, 1), expiryPolicy: ExpiryPolicy.Expire, fallback: Terms(2)) },
        { "fallback expiring before it starts", Terms(1, expiry: Date(-9999, 6, 1), expiryPolicy: ExpiryPolicy.FallbackOrder, fallback: Terms(2, expiry: Date(-9999, 6, 1), expiryPolicy: ExpiryPolicy.Expire)) },
        { "fallback with the same ID", Terms(1, expiry: Date(-9999, 6, 1), expiryPolicy: ExpiryPolicy.FallbackOrder, fallback: Terms(1)) },
        { "fallback from another issuer", Terms(1, expiry: Date(-9999, 6, 1), expiryPolicy: ExpiryPolicy.FallbackOrder, fallback: Terms(2) with { Issuer = 99 }) },
        { "zero required time", Terms(1, requiredActiveSeconds: 0) },
    };

    [Theory]
    [MemberData(nameof(MalformedTerms))]
    public void Malformed_terms_are_refused_and_change_nothing(string why, StandingOrderTerms terms)
    {
        var book = NewBook();

        var result = book.Issue(Issuer, terms, Date(-9999, 1, 1));

        Assert.True(result.Outcome == OrderCommandOutcome.InvalidInput, why);
        Assert.NotNull(result.Refusal);
        Assert.Empty(result.Notices);
        Assert.Empty(book.Orders);
    }

    [Fact]
    public void A_fallbacks_ID_is_kept_while_its_order_is_live()
    {
        var book = NewBook();
        book.Issue(Issuer, Terms(1, expiry: Date(-9999, 6, 1), expiryPolicy: ExpiryPolicy.FallbackOrder, fallback: Terms(2)), Date(-9999, 1, 1));

        var clash = book.Issue(Issuer, Terms(2), Date(-9999, 1, 1));

        Assert.Equal(OrderCommandOutcome.InvalidInput, clash.Outcome);
    }

    [Fact]
    public void Only_the_issuer_may_issue_revise_or_cancel_its_orders()
    {
        var book = NewBook();
        book.Issue(Issuer, Terms(1, expiry: Date(-9999, 6, 1), expiryPolicy: ExpiryPolicy.Expire), Date(-9999, 1, 1));

        Assert.Equal(OrderCommandOutcome.Unauthorised, book.Issue(Issuer + 1, Terms(2), Date(-9999, 1, 1)).Outcome);
        Assert.Equal(OrderCommandOutcome.Unauthorised, book.Revise(Issuer + 1, 1, null, Date(-9999, 9, 1), Date(-9999, 1, 1)).Outcome);
        Assert.Equal(OrderCommandOutcome.Unauthorised, book.Cancel(Issuer + 1, 1, Date(-9999, 1, 1)).Outcome);
        Assert.Equal(StandingOrderState.Active, book.Find(1)!.State);
    }

    [Fact]
    public void Revising_or_cancelling_applies_to_the_order_as_it_now_stands_and_an_ended_order_cannot_be_changed()
    {
        var book = NewBook();
        book.Issue(Issuer, Terms(1, expiry: Date(-9999, 4, 1), expiryPolicy: ExpiryPolicy.Expire), Date(-9999, 1, 1));
        book.Commit(Quarter(-9999, 4));                // expired at 1 April

        Assert.Equal(OrderCommandOutcome.RuleRejection, book.Revise(Issuer, 1, null, Date(-9999, 9, 1), Date(-9999, 4, 1)).Outcome);
        Assert.Equal(OrderCommandOutcome.RuleRejection, book.Cancel(Issuer, 1, Date(-9999, 4, 1)).Outcome);
        Assert.Equal(OrderCommandOutcome.InvalidInput, book.Cancel(Issuer, 77, Date(-9999, 4, 1)).Outcome);
        Assert.Equal(StandingOrderState.Expired, book.Find(1)!.State);
    }

    [Fact]
    public void A_revision_needs_a_change_and_a_new_expiry_must_be_later_than_now_and_needs_an_expiry_policy()
    {
        var book = NewBook();
        book.Issue(Issuer, Terms(1, expiry: Date(-9999, 6, 1), expiryPolicy: ExpiryPolicy.Expire), Date(-9999, 1, 1));
        book.Issue(Issuer, Terms(2), Date(-9999, 1, 1));

        Assert.Equal(OrderCommandOutcome.InvalidInput, book.Revise(Issuer, 1, null, null, Date(-9999, 2, 1)).Outcome);
        Assert.Equal(OrderCommandOutcome.InvalidInput, book.Revise(Issuer, 1, null, Date(-9999, 2, 1), Date(-9999, 2, 1)).Outcome);
        Assert.Equal(OrderCommandOutcome.InvalidInput, book.Revise(Issuer, 2, null, Date(-9999, 9, 1), Date(-9999, 2, 1)).Outcome);
        Assert.Equal(Date(-9999, 6, 1), book.Find(1)!.Terms.Expiry);
    }

    [Fact]
    public void A_revised_command_takes_effect_from_the_next_commit_and_its_required_time_counts_what_is_already_done()
    {
        var book = NewBook();
        book.Issue(Issuer, Terms(1, requiredActiveSeconds: 10_000_000), Date(-9999, 1, 1));
        book.Commit(Quarter(-9999, 1));

        var shorter = new Work("shorter") { RequiredActiveSeconds = 1_000 };
        book.Revise(Issuer, 1, shorter, null, Date(-9999, 4, 1));
        var notices = book.Commit(Quarter(-9999, 4));

        Assert.Equal(shorter, book.Find(1)!.Terms.Command);
        Assert.Equal([new StandingOrderNotice(NoticeKind.Ended, 1, Date(-9999, 4, 1), StandingOrderState.Completed, null)], notices);
    }
}
