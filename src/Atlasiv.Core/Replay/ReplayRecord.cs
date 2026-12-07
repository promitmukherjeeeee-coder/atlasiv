using System;
using System.Collections.Generic;
using System.Collections.Immutable;
using System.Linq;
using Atlasiv.Core.Scheduling;
using Atlasiv.Core.Time;

namespace Atlasiv.Core.Replay;

/// <summary>The state hash a run recorded after one phase or turn end.</summary>
/// <param name="Turn">The turn.</param>
/// <param name="Slot">The phase, or the turn end.</param>
/// <param name="Hash">The state hash after it.</param>
public sealed record RecordedHash(long Turn, TurnSlot Slot, UInt128 Hash);

/// <summary>
/// What a replay needs and checks (spec section 11): the input log, headed by the campaign manifest,
/// and every per-phase and turn-end hash the run recorded, sealed with SHA-256 for integrity.
/// </summary>
/// <remarks>
/// <para>
/// The initial state is not in the record: a replay rebuilds it from the campaign's setup, and the
/// manifest's initial-conditions hash proves it is the same. Saving and loading a snapshot of the
/// state arrives with the Pass 2 state store (roadmap Pass 2: "snapshot save and load").
/// </para>
/// <para>
/// The record keeps the input log itself, not a copy. Adding to the log after the record was
/// sealed breaks the seal (<see cref="IsIntact"/>), so a changed log is never mistaken for the
/// recorded one.
/// </para>
/// </remarks>
public sealed class ReplayRecord : ICanonicalForm
{
    /// <summary>The version of the record's canonical form.</summary>
    public const uint FormatVersion = 1;

    private ReplayRecord(InputLog log, IReadOnlyList<RecordedHash> hashes)
    {
        Log = log;
        Hashes = hashes;
        IntegrityDigest = [.. Seal()];
    }

    /// <summary>The input log, headed by the campaign manifest.</summary>
    public InputLog Log { get; }

    /// <summary>The campaign manifest at the head of the log.</summary>
    public CampaignManifest Manifest => Log.Manifest!;

    /// <summary>Every recorded hash, in the order the phases and turn ends ran.</summary>
    public IReadOnlyList<RecordedHash> Hashes { get; }

    /// <summary>The SHA-256 of the record's canonical form, taken when it was captured.</summary>
    public ImmutableArray<byte> IntegrityDigest { get; }

    /// <summary>Whether the record still has the canonical form it was sealed with.</summary>
    public bool IsIntact => Seal().AsSpan().SequenceEqual(IntegrityDigest.AsSpan());

    /// <summary>
    /// Records <paramref name="log"/> and the hashes of <paramref name="entries"/>: every phase and
    /// turn end a run has completed from the start, in order.
    /// </summary>
    /// <exception cref="InvalidOperationException">No run has started from the log, so it has no manifest.</exception>
    /// <exception cref="ArgumentException">There are no entries: a record with no hashes would prove nothing.</exception>
    public static ReplayRecord Capture(InputLog log, IEnumerable<TimelineEntry> entries)
    {
        ArgumentNullException.ThrowIfNull(log);
        ArgumentNullException.ThrowIfNull(entries);
        if (log.Manifest is null)
        {
            throw new InvalidOperationException("The input log has no campaign manifest: no run has started from it.");
        }

        var hashes = entries.Select(e => new RecordedHash(e.Turn, e.Slot, e.StateHash)).ToArray();
        if (hashes.Length == 0)
        {
            throw new ArgumentException("A replay record needs at least one phase or turn end.", nameof(entries));
        }

        return new ReplayRecord(log, hashes);
    }

    /// <summary>Writes the format version, the input log (with its manifest), then every recorded hash.</summary>
    public void WriteCanonical(CanonicalWriter writer)
    {
        ArgumentNullException.ThrowIfNull(writer);
        writer.WriteUInt32(FormatVersion);
        Log.WriteCanonical(writer);
        writer.WriteCount(Hashes.Count);
        foreach (var recorded in Hashes)
        {
            writer.WriteInt64(recorded.Turn);
            writer.WriteUInt32(recorded.Slot.Value);
            writer.WriteUInt128(recorded.Hash);
        }
    }

    private byte[] Seal()
    {
        var writer = new CanonicalWriter();
        WriteCanonical(writer);
        return writer.Sha256();
    }
}
