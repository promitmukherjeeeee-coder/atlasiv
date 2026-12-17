using System;
using System.Collections.Generic;
using System.Linq;
using Atlasiv.Core.Events;
using Atlasiv.Core.Orders;
using Atlasiv.Core.Replay;
using Atlasiv.Core.Scheduling;
using Atlasiv.Core.Tests.Scheduling;
using Atlasiv.Core.Time;
using Xunit;
using static Atlasiv.Core.Tests.Scheduling.RunHarness;

namespace Atlasiv.Core.Tests.Orders;

/// <summary>
/// Advance Until (Pass 1 spec section 7; clarifications 9, 10 and 11): it runs phases and turn
/// ends, resolving every one, until an event its filter stops on, or a consistency check fails, or
/// the horizon is reached. Control returns only at a phase or turn-end boundary. Dates are
/// astronomical year-month-day (year -9,999 = 10,000 BCE).
/// </summary>
public sealed class AdvanceUntilTests
{
    private static readonly NaturalPeriod EveryPhase = NaturalPeriod.PhaseOf(TurnStep.OneMonth);

    // ---- The filter ---------------------------------------------------------------------------

    [Fact]
    public void The_default_filter_is_the_specs_stop_list_plus_the_renewal_prompt()
    {
        Assert.Equal(
            [
                StopCategory.WarDeclarationOrIncursion, StopCategory.SuccessionCrisis, StopCategory.FirstContact,
                StopCategory.MajorDisaster, StopCategory.FamineThreshold, StopCategory.HostilePlot,
                StopCategory.TreatyNeedingAction, StopCategory.StandingOrderFailure, StopCategory.ProjectMilestone,
                StopCategory.MajorDiscovery, StopCategory.ImminentRebellionOrConstitutionalCrisis, StopCategory.StandingOrderRenewal,
            ],
            AdvanceUntilFilter.Default.Categories);
        Assert.False(AdvanceUntilFilter.Default.StopsOn(StopCategory.EraTransition));
    }

    [Fact]
    public void A_filter_can_be_customised_by_adding_and_removing_categories_without_changing_the_original()
    {
        var custom = AdvanceUntilFilter.Default.Without(StopCategory.ProjectMilestone).With(StopCategory.EraTransition);

        Assert.False(custom.StopsOn(StopCategory.ProjectMilestone));
        Assert.True(custom.StopsOn(StopCategory.EraTransition));
        Assert.True(AdvanceUntilFilter.Default.StopsOn(StopCategory.ProjectMilestone));
        Assert.Equal(custom, custom.With(StopCategory.EraTransition));
        Assert.Empty(AdvanceUntilFilter.None.Categories);
        Assert.Throws<ArgumentOutOfRangeException>(() => AdvanceUntilFilter.None.With((StopCategory)0));
    }

    // ---- Where it stops -----------------------------------------------------------------------

    [Fact]
    public void A_decision_critical_event_mid_phase_stops_Advance_Until_at_the_end_of_that_phase()
    {
        // The alarm is on 2 April; the phase's mid-phase news (about 16 May) still resolves before control returns.
        var run = Start(TurnStep.OneYear, Once(Date(-9998, 4, 2), InterruptionClass.DecisionCritical, new Note("alarm")), Busy());

        var result = AdvanceUntil.Standard.Run(run, maxTurnEnds: 10);

        var last = result.Timeline.Entries[^1];
        Assert.Equal(AdvanceUntilStop.StopEvent, result.Stop);
        Assert.Equal(new Note("alarm"), result.StoppedBy?.Payload);
        Assert.Equal((2L, 2u), (last.Turn, last.Slot.Value));               // 1 April to 1 July 9,999 BCE
        Assert.Contains(last.Events, e => e.Payload is Note { Text: "news" } && e.Key.Timestamp > Date(-9998, 4, 2));
    }

    [Fact]
    public void An_event_in_a_category_on_the_list_stops_and_one_removed_from_the_list_does_not()
    {
        SimulationRun Famine() => Start(TurnStep.OneYear, Once(Date(-9998, 5, 20), InterruptionClass.DecisionCritical, new Categorised(StopCategory.FamineThreshold)));

        var byDefault = AdvanceUntil.Standard.Run(Famine(), maxTurnEnds: 4);
        var muted = AdvanceUntil.Standard.WithFilter(AdvanceUntilFilter.Default.Without(StopCategory.FamineThreshold)).Run(Famine(), maxTurnEnds: 4);

        Assert.Equal(AdvanceUntilStop.StopEvent, byDefault.Stop);
        Assert.Equal(AdvanceUntilStop.HorizonReached, muted.Stop);
        Assert.Equal(4, muted.Timeline.TurnEnds.Count());
    }

    [Fact]
    public void An_informational_category_added_to_the_filter_stops_Advance_Until()
    {
        SimulationRun Edge() => RunHarness.Start(new ScriptedLeadingEdge(TurnStep.OneYear).Then(Date(-9998, 1, 1), TurnStep.SixMonths), new InputLog(), Busy());

        var byDefault = AdvanceUntil.Standard.Run(Edge(), maxTurnEnds: 30);
        var watching = AdvanceUntil.Standard.WithFilter(AdvanceUntilFilter.Default.With(StopCategory.EraTransition)).Run(Edge(), maxTurnEnds: 30);

        Assert.Equal(AdvanceUntilStop.HorizonReached, byDefault.Stop);
        Assert.Equal(AdvanceUntilStop.StopEvent, watching.Stop);
        Assert.IsType<EraTransitionAnnounced>(watching.StoppedBy?.Payload);
        Assert.Equal(1u, watching.Timeline.Entries[^1].Slot.Value);         // announced in phase 1 of the new turn
    }

    [Fact]
    public void A_standing_order_failure_and_a_renewal_prompt_each_stop_Advance_Until_by_default()
    {
        var executor = new ScriptedExecutor();
        executor.Next(2, new OrderStep(Fulfilment.Impossible, 0, irreversible: false));
        var log = new InputLog();
        log.Add(2, 1, new Order(OrderHarness.Issuer, 1, new IssueStandingOrder(OrderHarness.Terms(1, expiry: Date(-9997, 3, 1), expiryPolicy: ExpiryPolicy.RenewPrompt))));
        log.Add(5, 1, new Order(OrderHarness.Issuer, 2, new IssueStandingOrder(OrderHarness.Terms(2, exceptions: OrderHarness.FailOnAll))));
        var run = RunHarness.Start(new ScriptedLeadingEdge(TurnStep.OneYear), log, new StandingOrderSystem(30, executor));

        var first = AdvanceUntil.Standard.Run(run, maxTurnEnds: 10);
        var second = AdvanceUntil.Standard.Run(run, maxTurnEnds: 10);

        Assert.Equal(NoticeKind.RenewalNeeded, ((StandingOrderEvent)first.StoppedBy!.Payload).Notice.Kind);
        Assert.Equal(StandingOrderState.Failed, ((StandingOrderEvent)second.StoppedBy!.Payload).Notice.State);
    }

    // ---- Running through turn ends ------------------------------------------------------------

    [Fact]
    public void Advance_Until_runs_straight_through_turn_ends_and_resolves_every_phase()
    {
        var expected = Describe(Start(TurnStep.SixMonths, Busy()).RunTurns(12).Entries);

        var result = AdvanceUntil.Standard.Run(Start(TurnStep.SixMonths, Busy()), maxTurnEnds: 12);

        Assert.Equal(AdvanceUntilStop.HorizonReached, result.Stop);
        Assert.Equal(expected, Describe(result.Timeline.Entries));
        Assert.Equal(12 * 3, result.Timeline.Phases.Count());
        Assert.All(result.Timeline.Phases, p => Assert.Single(p.Events, e => e.Payload is Note { Text: "news" }));
    }

    [Fact]
    public void Advancing_in_several_stops_records_exactly_what_one_uninterrupted_run_does()
    {
        SimulationRun Scenario() => Start(TurnStep.OneYear, Alarms(every: 5), Busy());
        var whole = Describe(Scenario().RunTurns(15).Entries);

        var run = Scenario();
        var parts = new List<TimelineEntry>();
        var turnEnds = 0L;
        var stops = 0;
        while (turnEnds < 15)
        {
            var result = AdvanceUntil.Standard.Run(run, 15 - turnEnds);
            parts.AddRange(result.Timeline.Entries);
            turnEnds += result.Timeline.TurnEnds.Count();
            stops += result.Stop == AdvanceUntilStop.StopEvent ? 1 : 0;
        }

        Assert.Equal(whole, Describe(parts));
        Assert.True(stops > 5);
    }

    // ---- Consistency checks -------------------------------------------------------------------

    [Fact]
    public void A_check_failing_in_the_same_phase_as_a_stop_event_reports_both()
    {
        var check = new ScriptedCheck(e => e is { Turn: 2, Slot.Value: 2 } ? "broken" : null);
        var run = Start(TurnStep.OneYear, Once(Date(-9998, 4, 2), InterruptionClass.DecisionCritical, new Note("alarm")));

        var result = new AdvanceUntil(AdvanceUntilFilter.Default, [check]).Run(run, maxTurnEnds: 5);

        Assert.Equal(AdvanceUntilStop.ConsistencyCheckFailed, result.Stop);
        Assert.Equal(new Note("alarm"), result.StoppedBy?.Payload);
        Assert.Single(result.Failures);
    }

    [Fact]
    public void Consistency_checks_see_every_phase_and_turn_end_and_a_failure_stops_there()
    {
        var seen = new List<(long Turn, uint Slot)>();
        var check = new ScriptedCheck(e =>
        {
            seen.Add((e.Turn, e.Slot.Value));
            return e is { Turn: 2, IsTurnEnd: true } ? "ledger out of balance" : null;
        });

        var result = new AdvanceUntil(AdvanceUntilFilter.Default, [check]).Run(Start(TurnStep.OneYear, Busy()), maxTurnEnds: 5);

        Assert.Equal(AdvanceUntilStop.ConsistencyCheckFailed, result.Stop);
        const uint end = TurnSlot.TurnEndValue;
        Assert.Equal([(1L, 1u), (1, 2), (1, 3), (1, 4), (1, end), (2, 1), (2, 2), (2, 3), (2, 4), (2, end)], seen);
        Assert.True(result.Timeline.Entries[^1].IsTurnEnd);
        var failure = Assert.Single(result.Failures);
        Assert.Equal("ledger out of balance", failure.Problem);
        Assert.Null(result.StoppedBy);
    }

    [Fact]
    public void No_filter_can_disable_the_consistency_checks()
    {
        var failing = new ScriptedCheck(e => e.Turn == 3 ? "broken" : null);
        var advance = new AdvanceUntil(AdvanceUntilFilter.Default, [failing]).WithFilter(AdvanceUntilFilter.None);

        var result = advance.Run(Start(TurnStep.OneYear, Busy()), maxTurnEnds: 10);

        Assert.Same(failing, Assert.Single(advance.ConsistencyChecks));
        Assert.Equal(AdvanceUntilStop.ConsistencyCheckFailed, result.Stop);
        Assert.Equal(3, result.Timeline.Entries[^1].Turn);
    }

    // ---- Empty hooks --------------------------------------------------------------------------

    [Fact]
    public void In_phase_interruption_points_and_conditional_military_interruptions_exist_as_empty_hooks()
    {
        Assert.Empty(AdvanceUntil.InPhaseInterruptionPoints);
        Assert.Empty(AdvanceUntil.ConditionalMilitaryInterruptions);
        Assert.True(typeof(IInPhaseInterruptionPoint).IsInterface);
        Assert.True(typeof(IConditionalMilitaryInterruption).IsInterface);
    }

    // ---- Helpers ------------------------------------------------------------------------------

    private static SimulationRun Start(TurnStep step, params ISimulationSystem[] systems) =>
        RunHarness.Start(new ScriptedLeadingEdge(step), new InputLog(), systems);

    private static List<string> Describe(IEnumerable<TimelineEntry> entries) =>
        entries.Select(e =>
            $"{e.Turn} {e.Slot} {e.Step} {e.Span.Start.SecondsSinceEpoch} "
            + string.Join(",", e.Runs.Select(r => $"{r.SystemId}@{r.Stage}")) + " | "
            + string.Join(",", e.Events.Select(ev => $"{ev.Key} {ev.Payload}")))
        .ToList();

    /// <summary>A system that schedules one event at <paramref name="at"/>, the first time it runs.</summary>
    private static ScriptedSystem Once(Instant at, InterruptionClass interruption, EventPayload payload)
    {
        var done = false;
        return new ScriptedSystem(1, ResolutionStage.Phase(1), EveryPhase,
            onRun: (c, _) =>
            {
                if (!done)
                {
                    done = true;
                    c.Schedule(at, ResolutionStage.Phase(7), 0, interruption, payload);
                }
            },
            onResolve: (_, _) => { });
    }

    /// <summary>A system that schedules a decision-critical alarm near the end of every <paramref name="every"/>th phase.</summary>
    private static ScriptedSystem Alarms(int every)
    {
        var count = 0;
        return new ScriptedSystem(3, ResolutionStage.Phase(8), EveryPhase,
            onRun: (c, _) =>
            {
                if (++count % every == 0)
                {
                    c.Schedule(c.SlotSpan.End.AddSeconds(-1), ResolutionStage.Phase(8), 0, InterruptionClass.DecisionCritical, new Note("alarm"));
                }
            },
            onResolve: (_, _) => { });
    }

    /// <summary>A system that schedules an informational event in the middle of every phase.</summary>
    private static ScriptedSystem Busy() =>
        new(2, ResolutionStage.Phase(4), EveryPhase,
            onRun: (c, _) => c.Schedule(c.Now.AddSeconds(c.SlotSpan.Seconds / 2), ResolutionStage.Phase(6), 0, InterruptionClass.Informational, new Note("news")),
            onResolve: (_, _) => { });

    private sealed record Categorised(StopCategory Category) : EventPayload, IStopCategorised
    {
        public StopCategory? StopCategory => Category;

        public override void WriteCanonical(CanonicalWriter writer) => writer.WriteInt32((int)Category);
    }

    private sealed class ScriptedCheck(Func<TimelineEntry, string?> check) : IConsistencyCheck
    {
        public string? Check(TimelineEntry entry) => check(entry);
    }
}
