using System;
using System.Collections.Generic;
using Atlasiv.Core.Events;
using Atlasiv.Core.Replay;
using Atlasiv.Core.Scheduling;
using Atlasiv.Core.Time;

namespace Atlasiv.Core.Orders;

/// <summary>One standing-order command from the input log and how the book settled it.</summary>
/// <param name="Turn">The turn it was logged for.</param>
/// <param name="Slot">The phase it was logged for.</param>
/// <param name="Order">The logged order.</param>
/// <param name="Result">How it was settled.</param>
public sealed record StandingOrderCommandRecord(long Turn, TurnSlot Slot, Order Order, OrderCommandResult Result);

/// <summary>
/// Runs the <see cref="StandingOrderBook"/> inside the simulation run, in phase stage 3 (commit
/// standing orders; spec section 6; Phase 0 CMD-ORDER-* and PROC-ORDER-EXPIRY all at P3).
/// </summary>
/// <remarks>
/// <para>At each phase's start it:</para>
/// <list type="number">
/// <item>settles whatever is due exactly at the phase's start (an expiry on the boundary);</item>
/// <item>applies the phase's issue, revise and cancel orders from the input log, in canonical
/// order (orders with other payloads belong to other systems and are left alone);</item>
/// <item>commits the book for the phase;</item>
/// <item>publishes what the book reports as <see cref="StandingOrderEvent"/>s at the phase's start,
/// in stage 3;</item>
/// <item>schedules a <see cref="StandingOrderDue"/> marker at the exact instant of anything due
/// later in the phase. Resolving it settles the order then, commits any fallback order that starts
/// there for the rest of the phase, and publishes the result at that instant.</item>
/// </list>
/// <para>
/// So expiry and completion happen at the same instants whatever the turn step. The order's state
/// at each instant depends only on those instants and the phases' commits.
/// </para>
/// <para>
/// The book belongs to OS-TIME. Pass 1 has no owner registry, so the book runs as an ordinary
/// registered system whose ID the setup chooses. Pass 2 binds it to OS-TIME.
/// </para>
/// </remarks>
public sealed class StandingOrderSystem : ISimulationSystem
{
    private static readonly ResolutionStage CommitStage = ResolutionStage.Phase(3);

    private readonly List<StandingOrderCommandRecord> _commands = [];

    /// <summary>Creates the system with an empty book whose orders <paramref name="executor"/> carries out.</summary>
    /// <param name="systemId">The system's ID in the run; not 0, which is the clock's.</param>
    /// <param name="executor">Carries out the orders' commands.</param>
    public StandingOrderSystem(uint systemId, IStandingOrderExecutor executor)
    {
        // Due in every phase on every step: no step's phase is shorter than the 1-month step's.
        Registration = new SystemRegistration(systemId, CommitStage, NaturalPeriod.PhaseOf(TurnStep.OneMonth));
        Book = new StandingOrderBook(executor);
    }

    /// <inheritdoc/>
    public SystemRegistration Registration { get; }

    /// <summary>The book of standing orders.</summary>
    public StandingOrderBook Book { get; }

    /// <summary>Every standing-order command taken from the input log and how it was settled, in order.</summary>
    public IReadOnlyList<StandingOrderCommandRecord> Commands => _commands;

    /// <inheritdoc/>
    public void Run(SystemContext context, TimeInterval covered)
    {
        ArgumentNullException.ThrowIfNull(context);
        var now = context.Now;

        // Whatever is due at the phase's start (an expiry exactly on the boundary) is settled
        // before the phase's commands, as an expiry inside a phase resolves before later commands.
        Publish(context, Book.SettleDue(now));
        foreach (var order in context.Orders)
        {
            OrderCommandResult? result = order.Payload switch
            {
                IssueStandingOrder issue => Book.Issue(order.IssuerId, issue.Terms, now),
                ReviseStandingOrder revise => Book.Revise(order.IssuerId, revise.OrderId, revise.Command, revise.Expiry, now),
                CancelStandingOrder cancel => Book.Cancel(order.IssuerId, cancel.OrderId, now),
                _ => null,
            };

            if (result is not null)
            {
                _commands.Add(new StandingOrderCommandRecord(context.Turn, context.Slot, order, result));
                Publish(context, result.Notices);
            }
        }

        Publish(context, Book.Commit(context.SlotSpan));
        foreach (var order in Book.Orders)
        {
            ScheduleDue(context, order.OrderId);
        }
    }

    /// <inheritdoc/>
    public void Resolve(SimulationEvent<EventPayload> resolved, SystemContext context)
    {
        ArgumentNullException.ThrowIfNull(resolved);
        ArgumentNullException.ThrowIfNull(context);
        if (resolved.Payload is not StandingOrderDue due)
        {
            return;                                     // a published notice: nothing to do
        }

        var notices = Book.Settle(due.OrderId, new TimeInterval(context.Now, context.SlotSpan.End));
        Publish(context, notices);
        foreach (var notice in notices)
        {
            if (notice.Kind == NoticeKind.Issued)
            {
                ScheduleDue(context, notice.OrderId);   // a fallback order that started here
            }
        }
    }

    /// <summary>
    /// Writes the book (<see cref="StandingOrderBook.WriteState"/>). <see cref="Commands"/> is a record of what
    /// happened, like the timeline, and is left out; the executor's effects belong to their owners.
    /// </summary>
    public void WriteState(CanonicalWriter writer) => Book.WriteState(writer);

    private static void Publish(SystemContext context, IReadOnlyList<StandingOrderNotice> notices)
    {
        foreach (var notice in notices)
        {
            var payload = new StandingOrderEvent(notice);
            context.Schedule(context.Now, CommitStage, 0, payload.Interruption, payload);
        }
    }

    private void ScheduleDue(SystemContext context, ulong orderId)
    {
        if (Book.NextDue(orderId) is { } at && at > context.Now && at < context.SlotSpan.End)
        {
            context.Schedule(at, CommitStage, 0, InterruptionClass.Informational, new StandingOrderDue(orderId));
        }
    }
}
