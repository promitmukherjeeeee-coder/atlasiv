using System.Collections.Generic;
using System.Linq;
using Atlasiv.Core.Events;
using Atlasiv.Core.Orders;
using Atlasiv.Core.Replay;
using Atlasiv.Core.Scheduling;
using Atlasiv.Core.Tests.Orders;
using Atlasiv.Core.Tests.Scheduling;
using Atlasiv.Core.Time;
using Xunit;
using static Atlasiv.Core.Tests.Orders.OrderHarness;

namespace Atlasiv.Core.Tests.Replay;

/// <summary>
/// The replay verifier (spec section 11): a replay is the initial state plus the world seed plus
/// the input log, and it passes only if every per-phase and turn-end hash matches the recorded
/// run. The record is sealed with SHA-256 for integrity.
/// </summary>
public sealed class ReplayVerifierTests
{
    private const uint WalkerId = 6;
    private const uint OrdersId = 30;

    [Fact]
    public void A_replay_from_the_initial_state_seed_and_input_log_reproduces_every_hash()
    {
        var log = Orders();
        var timeline = Start(log).RunTurns(3);
        var record = ReplayRecord.Capture(log, timeline.Entries);

        var result = ReplayVerifier.Verify(record, Start);

        Assert.Equal(ReplayOutcome.Passed, result.Outcome);
        Assert.Equal(15, result.EntriesChecked);
        Assert.Equal(15, record.Hashes.Count);
    }

    [Fact]
    public void A_run_stopped_and_continued_replays_like_any_other()
    {
        var log = Orders();
        var run = Start(log);
        var entries = new List<TimelineEntry>();
        while (entries.Count(e => e.IsTurnEnd) < 3)
        {
            entries.AddRange(run.RunTurns(3 - entries.Count(e => e.IsTurnEnd), new StopAfterEveryPhase()).Entries);
        }

        var result = ReplayVerifier.Verify(ReplayRecord.Capture(log, entries), Start);

        Assert.Equal(ReplayOutcome.Passed, result.Outcome);
    }

    [Fact]
    public void A_replay_across_a_standing_order_expiry_reproduces_every_hash()
    {
        var log = new InputLog();
        log.Add(1, 1, new Order(Issuer, 1, new IssueStandingOrder(Terms(1, expiry: Date(-9998, 5, 17), expiryPolicy: ExpiryPolicy.FallbackOrder, fallback: Terms(2, requiredActiveSeconds: 400L * 86_400)))));
        log.Add(1, 1, new Order(Issuer, 3, new IssueStandingOrder(Terms(3, expiry: Date(-9997, 1, 1), expiryPolicy: ExpiryPolicy.Expire))));
        var timeline = Start(log).RunTurns(4);

        var result = ReplayVerifier.Verify(ReplayRecord.Capture(log, timeline.Entries), Start);

        Assert.Equal(ReplayOutcome.Passed, result.Outcome);
        Assert.Equal(20, result.EntriesChecked);
    }

    [Fact]
    public void A_replay_from_a_different_seed_is_refused_by_the_manifest()
    {
        var log = Orders();
        var record = ReplayRecord.Capture(log, Start(log).RunTurns(1).Entries);

        var result = ReplayVerifier.Verify(record, l => Start(l, seed: RunHarness.Seed + 1));

        Assert.Equal(ReplayOutcome.ManifestRefused, result.Outcome);
        Assert.Equal(ManifestField.WorldSeed, result.RefusedField);
        Assert.Equal(0, result.EntriesChecked);
    }

    [Fact]
    public void A_replay_from_different_initial_conditions_is_refused_by_the_manifest()
    {
        var log = Orders();
        var record = ReplayRecord.Capture(log, Start(log).RunTurns(1).Entries);

        var result = ReplayVerifier.Verify(record, l => Start(l, walkerStart: 3));

        Assert.Equal(ReplayOutcome.ManifestRefused, result.Outcome);
        Assert.Equal(ManifestField.InitialConditions, result.RefusedField);
    }

    [Fact]
    public void A_replay_that_diverges_reports_the_first_phase_whose_hash_differs()
    {
        var log = Orders();
        var record = ReplayRecord.Capture(log, Start(log).RunTurns(3).Entries);

        // Same manifest, but the walkers only start drawing in turn 2: a change of rules the manifest cannot see.
        var result = ReplayVerifier.Verify(record, l => Start(l, drawsFromTurn: 2));

        Assert.Equal(ReplayOutcome.HashMismatch, result.Outcome);
        Assert.Equal(0, result.EntriesChecked);
        Assert.Equal((1L, TurnSlot.Phase(1)), (result.Expected!.Turn, result.Expected.Slot));
        Assert.NotEqual(result.Expected.Hash, result.Actual);
    }

    [Fact]
    public void A_record_whose_log_changed_after_it_was_sealed_is_reported_damaged()
    {
        var log = Orders();
        var record = ReplayRecord.Capture(log, Start(log).RunTurns(1).Entries);
        Assert.True(record.IsIntact);

        log.Add(1, 2, new Order(1, 99, new Push(1)));

        Assert.False(record.IsIntact);
        Assert.Equal(ReplayOutcome.Damaged, ReplayVerifier.Verify(record, Start).Outcome);
    }

    [Fact]
    public void One_changed_order_changes_the_records_SHA256_seal()
    {
        var five = new InputLog().With(1, 2, new Push(5));
        var six = new InputLog().With(1, 2, new Push(6));

        var a = ReplayRecord.Capture(five, Start(five).RunTurns(1).Entries);
        var b = ReplayRecord.Capture(six, Start(six).RunTurns(1).Entries);

        Assert.Equal(32, a.IntegrityDigest.Length);
        Assert.NotEqual(a.IntegrityDigest.ToArray(), b.IntegrityDigest.ToArray());
    }

    [Fact]
    public void A_log_that_no_run_has_started_from_cannot_be_captured()
    {
        Assert.Throws<System.InvalidOperationException>(() => ReplayRecord.Capture(new InputLog(), []));
    }

    [Fact]
    public void A_record_with_no_hashes_is_refused_because_it_would_prove_nothing()
    {
        var log = Orders();
        Start(log);

        Assert.Throws<System.ArgumentException>(() => ReplayRecord.Capture(log, []));
    }

    [Fact]
    public void A_replay_that_ignores_the_records_input_log_is_refused()
    {
        var log = Orders();
        var record = ReplayRecord.Capture(log, Start(log).RunTurns(1).Entries);

        // A fresh log would skip the manifest check and the recorded orders.
        Assert.Throws<System.ArgumentException>(() => ReplayVerifier.Verify(record, _ => Start(new InputLog())));
    }

    private static InputLog Orders() =>
        new InputLog().With(1, 2, new Push(5)).With(2, 3, new Push(-7)).With(3, 1, new Push(11));

    private static SimulationRun Start(InputLog log) => Start(log, RunHarness.Seed);

    private static SimulationRun Start(InputLog log, ulong seed = RunHarness.Seed, long walkerStart = 0, long drawsFromTurn = 1) =>
        RunHarness.Start(
            seed,
            new ScriptedLeadingEdge(TurnStep.OneYear),
            log,
            new Walker(WalkerId, drawsFromTurn, walkerStart),
            new StandingOrderSystem(OrdersId, new ScriptedExecutor()));

    private sealed class StopAfterEveryPhase : IStopFilter
    {
        public bool StopsOn(SimulationEvent<EventPayload> resolved) => false;

        public bool StopsAfter(TimelineEntry completed) => true;
    }
}
