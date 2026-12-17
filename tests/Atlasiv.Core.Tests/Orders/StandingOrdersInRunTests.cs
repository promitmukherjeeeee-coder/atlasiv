using System.Collections.Generic;
using System.Linq;
using Atlasiv.Core.Events;
using Atlasiv.Core.Orders;
using Atlasiv.Core.Replay;
using Atlasiv.Core.Scheduling;
using Atlasiv.Core.Tests.Scheduling;
using Atlasiv.Core.Time;
using Xunit;
using static Atlasiv.Core.Tests.Orders.OrderHarness;

namespace Atlasiv.Core.Tests.Orders;

/// <summary>
/// Standing orders inside the simulation run: the book runs in phase stage 3 (commit standing
/// orders), its commands come from the input log, and expiry and completion resolve at their exact
/// instants (Pass 1 spec sections 4 and 7; 28 Nov 2026 amendment tests; INV-TIME-03). Dates are
/// astronomical year-month-day (year -9,999 = 10,000 BCE).
/// </summary>
public sealed class StandingOrdersInRunTests
{
    private const uint OrdersSystemId = 30;

    [Fact]
    public void An_order_expiring_exactly_on_a_phase_boundary_ends_in_the_phase_that_starts_there_and_never_commits_in_it()
    {
        var executor = new ScriptedExecutor();
        var log = new InputLog();
        log.Add(1, 1, Issue(Terms(1, expiry: Date(-9999, 4, 1), expiryPolicy: ExpiryPolicy.Expire)));
        var (run, orders) = Start(TurnStep.OneYear, log, executor);

        var timeline = run.RunTurns(1);

        var ended = OrderEvents(timeline).Single(e => e.Event.Notice.Kind == NoticeKind.Ended);
        Assert.Equal((1L, 2u), (ended.Entry.Turn, ended.Entry.Slot.Value));
        Assert.Equal(Date(-9999, 4, 1), ended.Event.Notice.At);
        Assert.Equal(StandingOrderState.Expired, ended.Event.Notice.State);
        Assert.Equal([Instant.Epoch], executor.Applied.Select(a => a.At));
        Assert.Equal(StandingOrderState.Expired, orders.Book.Find(1)!.State);
    }

    [Fact]
    public void An_order_expiring_mid_phase_ends_at_that_instant_and_is_never_executed_again()
    {
        var executor = new ScriptedExecutor();
        var expiry = Instant.FromDate(new CalendarDate(-9989, 8, 14), 6, 30, 0);
        var log = new InputLog();
        log.Add(1, 1, Issue(Terms(1, expiry: expiry, expiryPolicy: ExpiryPolicy.Expire)));
        var (run, _) = Start(TurnStep.TenYears, log, executor);

        var timeline = run.RunTurns(3);

        var ended = OrderEvents(timeline).Single(e => e.Event.Notice.Kind == NoticeKind.Ended);
        Assert.Equal(expiry, ended.Event.Notice.At);
        Assert.Equal(expiry, ended.Key.Timestamp);
        Assert.True(ended.Entry.Span.Contains(expiry));
        Assert.All(executor.Applied, a => Assert.True(a.At < expiry));
        Assert.Equal(11, executor.Applied.Count);            // 1 January of each year 10,000 to 9,990 BCE
    }

    [Fact]
    public void Issue_revise_and_cancel_arrive_through_the_input_log_and_each_is_published_as_an_event()
    {
        var log = new InputLog();
        log.Add(1, 1, Issue(Terms(1, expiry: Date(-9999, 12, 1), expiryPolicy: ExpiryPolicy.Expire)));
        log.Add(1, 2, new Order(Issuer, 0, new ReviseStandingOrder(1, null, Date(-9998, 6, 1))));
        log.Add(1, 3, new Order(Issuer, 0, new CancelStandingOrder(1)));
        log.Add(1, 3, new Order(Issuer, 1, new CancelStandingOrder(1)));
        var (run, orders) = Start(TurnStep.OneYear, log, new ScriptedExecutor());

        var timeline = run.RunTurns(1);

        Assert.Equal(
            [(1u, NoticeKind.Issued), (2u, NoticeKind.Revised), (3u, NoticeKind.Ended)],
            OrderEvents(timeline).Select(e => (e.Entry.Slot.Value, e.Event.Notice.Kind)));
        Assert.Equal(
            [OrderCommandOutcome.Accepted, OrderCommandOutcome.Accepted, OrderCommandOutcome.Accepted, OrderCommandOutcome.RuleRejection],
            orders.Commands.Select(c => c.Result.Outcome));
        Assert.Equal(StandingOrderState.Cancelled, orders.Book.Find(1)!.State);
    }

    [Fact]
    public void A_renewal_prompt_is_a_decision_critical_event_at_the_expiry_and_a_failure_is_one_too()
    {
        var executor = new ScriptedExecutor();
        var log = new InputLog();
        log.Add(1, 1, Issue(Terms(1, expiry: Date(-9999, 7, 1), expiryPolicy: ExpiryPolicy.RenewPrompt)));
        log.Add(1, 1, Issue(Terms(2, exceptions: FailOnAll)));
        executor.Next(2, new OrderStep(Fulfilment.Impossible, 0, irreversible: false));
        var (run, _) = Start(TurnStep.OneYear, log, executor);

        var events = OrderEvents(run.RunTurns(1)).ToList();

        var renewal = events.Single(e => e.Event.Notice.Kind == NoticeKind.RenewalNeeded);
        var failure = events.Single(e => e.Event.Notice is { Kind: NoticeKind.Ended, State: StandingOrderState.Failed });
        Assert.Equal((Date(-9999, 7, 1), InterruptionClass.DecisionCritical, (StopCategory?)StopCategory.StandingOrderRenewal), (renewal.Key.Timestamp, renewal.Interruption, renewal.Event.StopCategory));
        Assert.Equal((InterruptionClass.DecisionCritical, (StopCategory?)StopCategory.StandingOrderFailure), (failure.Interruption, failure.Event.StopCategory));
        Assert.All(events.Where(e => e != renewal && e != failure), e => Assert.Equal((InterruptionClass.Informational, (StopCategory?)null), (e.Interruption, e.Event.StopCategory)));
    }

    [Fact]
    public void A_fallback_order_starts_at_the_expiry_instant_and_is_committed_there_for_the_rest_of_the_phase()
    {
        var executor = new ScriptedExecutor();
        var expiry = Date(-9999, 5, 10);
        var log = new InputLog();
        log.Add(1, 1, Issue(Terms(1, expiry: expiry, expiryPolicy: ExpiryPolicy.FallbackOrder, fallback: Terms(2, label: "garrison"))));
        var (run, orders) = Start(TurnStep.OneYear, log, executor);

        var timeline = run.RunTurns(1);

        Assert.Equal(
            [(NoticeKind.Issued, 1ul, Instant.Epoch), (NoticeKind.Ended, 1ul, expiry), (NoticeKind.Issued, 2ul, expiry)],
            OrderEvents(timeline).Select(e => (e.Event.Notice.Kind, e.Event.Notice.OrderId, e.Key.Timestamp)));
        Assert.Equal(
            [(1ul, Date(-9999, 1, 1)), (1ul, Date(-9999, 4, 1)), (2ul, expiry), (2ul, Date(-9999, 7, 1)), (2ul, Date(-9999, 10, 1))],
            executor.Applied.Select(a => (a.OrderId, a.At)));
        Assert.Equal(StandingOrderState.Active, orders.Book.Find(2)!.State);
    }

    [Fact]
    public void An_expiry_at_a_phase_start_is_settled_before_that_phases_commands()
    {
        // Mid-phase the expiry event comes first, so at a phase start it must too: the renewal
        // prompt is raised before the cancel, and a cancel cannot stop a fallback that already started.
        var log = new InputLog();
        log.Add(1, 1, Issue(Terms(1, expiry: Date(-9999, 4, 1), expiryPolicy: ExpiryPolicy.RenewPrompt)));
        log.Add(1, 1, Issue(Terms(2, expiry: Date(-9999, 4, 1), expiryPolicy: ExpiryPolicy.FallbackOrder, fallback: Terms(3))));
        log.Add(1, 2, new Order(Issuer, 0, new CancelStandingOrder(1)));
        log.Add(1, 2, new Order(Issuer, 1, new CancelStandingOrder(2)));
        var (run, orders) = Start(TurnStep.OneYear, log, new ScriptedExecutor());

        var timeline = run.RunTurns(1);

        Assert.Equal(
            [(NoticeKind.RenewalNeeded, 1ul), (NoticeKind.Ended, 2ul), (NoticeKind.Issued, 3ul), (NoticeKind.Ended, 1ul)],
            OrderEvents(timeline).Where(e => e.Entry.Slot.Value == 2).Select(e => (e.Event.Notice.Kind, e.Event.Notice.OrderId)));
        Assert.Equal([OrderCommandOutcome.Accepted, OrderCommandOutcome.RuleRejection], orders.Commands.Where(c => c.Slot.Value == 2).Select(c => c.Result.Outcome));
        Assert.Equal(StandingOrderState.Active, orders.Book.Find(3)!.State);
    }

    [Fact]
    public void A_fallback_order_that_must_complete_within_the_same_phase_does_so_at_its_exact_instant()
    {
        var expiry = Date(-9999, 5, 10);
        var log = new InputLog();
        log.Add(1, 1, Issue(Terms(1, expiry: expiry, expiryPolicy: ExpiryPolicy.FallbackOrder, fallback: Terms(2, requiredActiveSeconds: 86_400))));
        var (run, orders) = Start(TurnStep.OneYear, log, new ScriptedExecutor());

        run.RunTurns(1);

        Assert.Equal((StandingOrderState.Completed, (Instant?)expiry.AddSeconds(86_400)), (orders.Book.Find(2)!.State, orders.Book.Find(2)!.EndedAt));
    }

    [Fact]
    public void An_order_keeps_its_real_elapsed_time_requirement_across_a_step_switch()
    {
        // 9,200 days and an hour of active time (about 25.2 years), issued at the epoch. One run
        // stays on the 1-year step; in the other the leading edge asks for the 1-month step from
        // 9,999 BCE, so after the hysteresis and the 20-turn gap the run switches to 6 months part-way
        // through the order.
        const long required = (9_200L * 86_400) + 3_600;
        var expected = Instant.Epoch.AddSeconds(required);

        var steady = CompletionOf(new ScriptedLeadingEdge(TurnStep.OneYear), required, turns: 30);
        var switching = new ScriptedLeadingEdge(TurnStep.OneYear).Then(Date(-9998, 1, 1), TurnStep.OneMonth);
        var switched = CompletionOf(switching, required, turns: 60);

        Assert.Equal(expected, steady.At);
        Assert.Equal(expected, switched.At);
        Assert.Equal(TurnStep.OneYear, steady.Step);
        Assert.NotEqual(TurnStep.OneYear, switched.Step);
        Assert.NotEqual(steady.Turn, switched.Turn);                         // the turn count differs; the elapsed time does not
    }

    [Fact]
    public void Expiry_and_completion_give_the_same_order_history_on_the_1_year_and_50_year_steps()
    {
        // The expiry and the completion fall inside a 50-year phase and inside different 1-year
        // phases, so the two steps' boundaries straddle them.
        var expiry = Instant.FromDate(new CalendarDate(-9996, 2, 29), 12, 0, 0);
        const long required = 1_000L * 86_400;
        InputLog Log()
        {
            var log = new InputLog();
            log.Add(1, 1, Issue(Terms(1, expiry: expiry, expiryPolicy: ExpiryPolicy.Expire)));
            log.Add(1, 1, Issue(Terms(2, requiredActiveSeconds: required)));
            log.Add(1, 1, Issue(Terms(3, expiry: expiry, expiryPolicy: ExpiryPolicy.FallbackOrder, fallback: Terms(4, requiredActiveSeconds: required))));
            return log;
        }

        var (oneYear, oneYearOrders) = Start(TurnStep.OneYear, Log(), new ScriptedExecutor());
        var (fifty, fiftyOrders) = Start(TurnStep.FiftyYears, Log(), new ScriptedExecutor());
        oneYear.RunTurns(10);
        fifty.RunTurns(1);

        Assert.Equal(oneYearOrders.Book.History, fiftyOrders.Book.History);
        Assert.Equal(Summary(oneYearOrders.Book), Summary(fiftyOrders.Book));
        Assert.Equal(LifecycleHash(oneYearOrders.Book), LifecycleHash(fiftyOrders.Book));        // owner decision J7-Q6
        Assert.Equal(
            [(1ul, StandingOrderState.Expired, (Instant?)expiry), (2ul, StandingOrderState.Completed, Instant.Epoch.AddSeconds(required)), (3ul, StandingOrderState.Expired, expiry), (4ul, StandingOrderState.Completed, expiry.AddSeconds(required))],
            fiftyOrders.Book.Orders.Select(o => (o.OrderId, o.State, o.EndedAt)));
    }

    [Fact]
    public void A_run_stopped_and_continued_across_an_expiry_records_exactly_what_an_uninterrupted_run_does()
    {
        InputLog Log()
        {
            var log = new InputLog();
            log.Add(1, 1, Issue(Terms(1, expiry: Date(-9997, 3, 3), expiryPolicy: ExpiryPolicy.RenewPrompt)));
            log.Add(1, 1, Issue(Terms(2, expiry: Date(-9998, 8, 8), expiryPolicy: ExpiryPolicy.FallbackOrder, fallback: Terms(3, requiredActiveSeconds: 400L * 86_400))));
            log.Add(4, 2, new Order(Issuer, 0, new ReviseStandingOrder(1, null, Date(-9995, 1, 1))));
            return log;
        }

        var (whole, wholeOrders) = Start(TurnStep.OneYear, Log(), new ScriptedExecutor());
        var wholeTimeline = Describe(whole.RunTurns(6).Entries);

        var (parts, partOrders) = Start(TurnStep.OneYear, Log(), new ScriptedExecutor());
        var entries = new List<TimelineEntry>();
        var done = 0L;
        var calls = 0;
        while (done < 6)
        {
            calls++;
            var part = parts.RunTurns(6 - done, new StopOnDecisionCritical());
            entries.AddRange(part.Entries);
            done += part.TurnEnds.Count();
        }

        Assert.Equal(wholeTimeline, Describe(entries));
        Assert.Equal(wholeOrders.Book.History, partOrders.Book.History);
        Assert.True(calls > 1, "The renewal prompt should have stopped the run.");
    }

    // ---- Helpers ------------------------------------------------------------------------------

    // The projection owner decision J7-Q6 compares between steps, hashed. Every order here has ended, so the instant only bounds the active time.
    private static System.UInt128 LifecycleHash(StandingOrderBook book)
    {
        var writer = new CanonicalWriter();
        book.WriteLifecycle(writer, Date(-9949, 1, 1));
        return writer.XxHash128();
    }

    private static Order Issue(StandingOrderTerms terms) => new(Issuer, terms.OrderId, new IssueStandingOrder(terms));

    private static (SimulationRun Run, StandingOrderSystem Orders) Start(TurnStep step, InputLog log, IStandingOrderExecutor executor) =>
        Start(new ScriptedLeadingEdge(step), log, executor);

    private static (SimulationRun Run, StandingOrderSystem Orders) Start(ILeadingEdge edge, InputLog log, IStandingOrderExecutor executor)
    {
        var orders = new StandingOrderSystem(OrdersSystemId, executor);
        return (RunHarness.Start(edge, log, orders), orders);
    }

    private static (Instant At, long Turn, TurnStep Step) CompletionOf(ILeadingEdge edge, long required, int turns)
    {
        var log = new InputLog();
        log.Add(1, 1, Issue(Terms(1, requiredActiveSeconds: required)));
        var (run, _) = Start(edge, log, new ScriptedExecutor());
        var done = OrderEvents(run.RunTurns(turns)).Single(e => e.Event.Notice.Kind == NoticeKind.Ended);
        Assert.Equal(StandingOrderState.Completed, done.Event.Notice.State);
        return (done.Key.Timestamp, done.Entry.Turn, done.Entry.Step);
    }

    private static IEnumerable<(TimelineEntry Entry, EventKey Key, InterruptionClass Interruption, StandingOrderEvent Event)> OrderEvents(SimulationTimeline timeline) =>
        from entry in timeline.Entries
        from e in entry.Events
        where e.Payload is StandingOrderEvent
        select (entry, e.Key, e.Interruption, (StandingOrderEvent)e.Payload);

    private static List<string> Summary(StandingOrderBook book) =>
        book.Orders.Select(o => $"{o.OrderId} {o.State} {o.Reason} {o.IssuedAt.SecondsSinceEpoch} {o.EndedAt?.SecondsSinceEpoch} {o.ActiveSecondsAt(o.EndedAt ?? o.IssuedAt)}").ToList();

    private static List<string> Describe(IEnumerable<TimelineEntry> entries) =>
        entries.Select(e =>
            $"{e.Turn} {e.Slot} {e.Step} {e.Span.Start.SecondsSinceEpoch} | "
            + string.Join(",", e.Events.Select(ev => $"{ev.Key} {ev.Interruption} {ev.Payload}")))
        .ToList();

    private sealed class StopOnDecisionCritical : IStopFilter
    {
        public bool StopsOn(SimulationEvent<EventPayload> resolved) => resolved.Interruption == InterruptionClass.DecisionCritical;
    }
}
