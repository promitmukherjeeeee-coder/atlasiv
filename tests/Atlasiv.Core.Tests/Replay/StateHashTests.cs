using System.Collections.Generic;
using System.Linq;
using Atlasiv.Core.Replay;
using Atlasiv.Core.Scheduling;
using Atlasiv.Core.Tests.Scheduling;
using Atlasiv.Core.Time;
using Xunit;

namespace Atlasiv.Core.Tests.Replay;

/// <summary>
/// The per-phase and turn-end state hash (spec section 11): after every phase and every turn end
/// the run serializes its whole authoritative state canonically and hashes it with XxHash128.
/// Dates are astronomical year-month-day (year -9,999 = 10,000 BCE).
/// </summary>
public sealed class StateHashTests
{
    private const uint WalkerId = 6;

    [Fact]
    public void Every_phase_and_turn_end_has_a_hash_and_the_same_run_gives_the_same_hashes()
    {
        var first = Hashes(RunHarness.Start(TurnStep.OneYear, new Walker(WalkerId)).RunTurns(3));
        var second = Hashes(RunHarness.Start(TurnStep.OneYear, new Walker(WalkerId)).RunTurns(3));

        Assert.Equal(15, first.Count);                      // 3 turns of 4 phases and a turn end
        Assert.Equal(first, second);
        Assert.Equal(first.Count, first.Distinct().Count()); // the walkers move every phase
    }

    [Fact]
    public void A_changed_order_changes_the_hash_from_its_phase_onward_and_not_before()
    {
        var five = Hashes(Start(new InputLog().With(2, 1, new Push(5))));
        var six = Hashes(Start(new InputLog().With(2, 1, new Push(6))));

        var changedAt = FirstDifference(five, six);
        Assert.Equal(5, changedAt);                         // turn 2, phase 1: after turn 1's 4 phases and turn end
        Assert.All(Enumerable.Range(changedAt, five.Count - changedAt), i => Assert.NotEqual(five[i], six[i]));

        static SimulationTimeline Start(InputLog log) =>
            RunHarness.Start(new ScriptedLeadingEdge(TurnStep.OneYear), log, new Walker(WalkerId)).RunTurns(3);
    }

    [Fact]
    public void A_changed_seed_changes_the_hash_from_the_first_phase_that_draws_and_not_before()
    {
        var a = Hashes(Run(seed: 1));
        var b = Hashes(Run(seed: 2));

        var changedAt = FirstDifference(a, b);
        Assert.Equal(10, changedAt);                        // turn 3, phase 1: the walkers draw from turn 3
        Assert.All(Enumerable.Range(changedAt, a.Count - changedAt), i => Assert.NotEqual(a[i], b[i]));

        static SimulationTimeline Run(ulong seed) =>
            RunHarness.Start(seed, new ScriptedLeadingEdge(TurnStep.OneYear), new InputLog(), new Walker(WalkerId, drawsFromTurn: 3)).RunTurns(4);
    }

    [Fact]
    public void An_event_waiting_in_the_queue_is_part_of_the_state_until_it_resolves()
    {
        var due = RunHarness.Date(-9998, 7, 1);             // turn 2, phase 3
        var a = Hashes(RunHarness.Start(TurnStep.OneYear, new Reminder(4, due, "a")).RunTurns(3));
        var b = Hashes(RunHarness.Start(TurnStep.OneYear, new Reminder(4, due, "b")).RunTurns(3));

        // Different from the phase it was scheduled in up to the one it resolves in, then the same.
        Assert.All(Enumerable.Range(0, 7), i => Assert.NotEqual(a[i], b[i]));
        Assert.All(Enumerable.Range(7, a.Count - 7), i => Assert.Equal(a[i], b[i]));
    }

    [Fact]
    public void The_step_controllers_count_is_part_of_the_state()
    {
        // From the end of turn 1 the candidate is faster, but not for long enough to switch.
        var steady = Hashes(RunHarness.Start(new ScriptedLeadingEdge(TurnStep.OneYear), new InputLog()).RunTurns(3));
        var counting = Hashes(RunHarness.Start(
            new ScriptedLeadingEdge(TurnStep.OneYear).Then(RunHarness.Date(-9998, 1, 1), TurnStep.SixMonths),
            new InputLog()).RunTurns(3));

        Assert.Equal(4, FirstDifference(steady, counting));  // turn 1's turn end, where the count starts
    }

    [Fact]
    public void A_run_stopped_and_continued_gives_the_same_hashes_as_one_uninterrupted_run()
    {
        var whole = Hashes(RunHarness.Start(TurnStep.OneYear, new Walker(WalkerId)).RunTurns(4));

        var parts = RunHarness.Start(TurnStep.OneYear, new Walker(WalkerId));
        var pieces = new List<System.UInt128>();
        for (var i = 0; i < 4; i++)
        {
            pieces.AddRange(Hashes(parts.RunTurns(1)));
        }

        Assert.Equal(whole, pieces);
    }

    [Fact]
    public void The_initial_state_has_a_hash_that_covers_the_systems_initial_state()
    {
        var zero = RunHarness.Start(TurnStep.OneYear, new Walker(WalkerId, start: 0));
        var again = RunHarness.Start(TurnStep.OneYear, new Walker(WalkerId, start: 0));
        var one = RunHarness.Start(TurnStep.OneYear, new Walker(WalkerId, start: 1));

        Assert.Equal(zero.InitialStateHash, again.InitialStateHash);
        Assert.NotEqual(zero.InitialStateHash, one.InitialStateHash);
    }

    // A regression vector: the hash of a fixed scenario, pinned so that any change to the
    // canonical form or to what the run hashes is deliberate, and so that every CI runner
    // (Windows, Linux, macOS, x64 and ARM) must produce the same bytes.
    [Fact]
    public void A_fixed_scenario_gives_the_pinned_hash_on_every_platform()
    {
        var timeline = RunHarness.Start(TurnStep.OneYear, new Walker(WalkerId)).RunTurns(2);

        Assert.Equal(PinnedFinalHash, timeline.Entries[^1].StateHash);
    }

    private static readonly System.UInt128 PinnedFinalHash = System.UInt128.Parse(
        "ba7a35322cf625810ebea765dc92fb4e", System.Globalization.NumberStyles.HexNumber, System.Globalization.CultureInfo.InvariantCulture);

    private static List<System.UInt128> Hashes(SimulationTimeline timeline) =>
        timeline.Entries.Select(e => e.StateHash).ToList();

    private static int FirstDifference(List<System.UInt128> a, List<System.UInt128> b)
    {
        Assert.Equal(a.Count, b.Count);
        var index = Enumerable.Range(0, a.Count).FirstOrDefault(i => a[i] != b[i], -1);
        Assert.True(index >= 0, "The hashes never differ.");
        return index;
    }
}

internal static class InputLogExtensions
{
    /// <summary>Adds an order from issuer 1 with the next free sequence number, and returns the log.</summary>
    public static InputLog With(this InputLog log, long turn, int phase, Atlasiv.Core.Orders.OrderPayload payload)
    {
        log.Add(turn, phase, new Atlasiv.Core.Orders.Order(1, (ulong)log.OrdersFor(turn, phase).Count, payload));
        return log;
    }
}
