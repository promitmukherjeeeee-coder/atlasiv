using System;
using Atlasiv.Core.Events;
using Atlasiv.Core.Orders;
using Atlasiv.Core.Scheduling;

namespace Atlasiv.Core.Replay;

/// <summary>How a replay ended.</summary>
/// <remarks>There is no value 0, so an outcome that was never set is never read as a pass.</remarks>
public enum ReplayOutcome
{
    /// <summary>Every recorded hash was reproduced.</summary>
    Passed = 1,

    /// <summary>The record no longer matches its SHA-256 seal.</summary>
    Damaged = 2,

    /// <summary>The run's campaign manifest differs from the recorded one.</summary>
    ManifestRefused = 3,

    /// <summary>A phase or turn end gave a different hash, or ran at a different place.</summary>
    HashMismatch = 4,
}

/// <summary>The result of a replay.</summary>
/// <param name="Outcome">How it ended.</param>
/// <param name="EntriesChecked">How many recorded hashes were reproduced before it ended.</param>
/// <param name="Expected">For a mismatch, the recorded hash that was not reproduced.</param>
/// <param name="Actual">For a mismatch, the replay's hash at that point.</param>
/// <param name="RefusedField">For a refused manifest, the first field that differs.</param>
/// <param name="Detail">For damage or a mismatch, what is wrong, in words.</param>
public sealed record ReplayResult(
    ReplayOutcome Outcome,
    int EntriesChecked,
    RecordedHash? Expected = null,
    UInt128? Actual = null,
    ManifestField? RefusedField = null,
    string? Detail = null);

/// <summary>
/// Replays a recorded run and checks it (spec section 11): a replay is the initial state plus the
/// world seed plus the input log, and it passes only if every per-phase and turn-end hash matches
/// the recorded run.
/// </summary>
public static class ReplayVerifier
{
    /// <summary>
    /// Checks <paramref name="record"/>'s seal, starts a run from its input log with
    /// <paramref name="start"/>, which builds the campaign's initial state and seed, and runs it one
    /// phase or turn end at a time, comparing each hash with the record. Stops at the first difference.
    /// </summary>
    /// <exception cref="ArgumentException"><paramref name="start"/> built a run that does not read the record's input log, so the manifest and the orders would go unchecked.</exception>
    public static ReplayResult Verify(ReplayRecord record, Func<InputLog, SimulationRun> start)
    {
        ArgumentNullException.ThrowIfNull(record);
        ArgumentNullException.ThrowIfNull(start);
        if (!record.IsIntact)
        {
            return new ReplayResult(ReplayOutcome.Damaged, 0, Detail: "the record does not match its SHA-256 seal");
        }

        SimulationRun run;
        try
        {
            run = start(record.Log);
        }
        catch (CampaignManifestMismatchException refused)
        {
            return new ReplayResult(ReplayOutcome.ManifestRefused, 0, RefusedField: refused.Field);
        }

        if (!ReferenceEquals(run.InputLog, record.Log))
        {
            throw new ArgumentException("The run must be started from the record's input log, which it is given.", nameof(start));
        }

        var hashes = record.Hashes;
        for (var i = 0; i < hashes.Count; i++)
        {
            var expected = hashes[i];
            var entry = RunOne(run);
            if (entry.Turn != expected.Turn || entry.Slot != expected.Slot)
            {
                return new ReplayResult(
                    ReplayOutcome.HashMismatch, i, expected, entry.StateHash,
                    Detail: "the replay reached turn " + entry.Turn + ", " + entry.Slot + " instead");
            }

            if (entry.StateHash != expected.Hash)
            {
                return new ReplayResult(ReplayOutcome.HashMismatch, i, expected, entry.StateHash, Detail: "the state hash differs");
            }
        }

        return new ReplayResult(ReplayOutcome.Passed, hashes.Count);
    }

    private static TimelineEntry RunOne(SimulationRun run) => run.RunTurns(1, OneEntry.Instance).Entries[0];

    // Stops after every phase and turn end, so each call runs exactly one.
    private sealed class OneEntry : IStopFilter
    {
        public static readonly OneEntry Instance = new();

        public bool StopsOn(SimulationEvent<EventPayload> resolved) => false;

        public bool StopsAfter(TimelineEntry completed) => true;
    }
}
