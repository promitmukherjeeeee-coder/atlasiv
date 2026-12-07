using System;
using System.Collections.Generic;
using System.Globalization;
using Atlasiv.Core.Orders;

namespace Atlasiv.Core.Replay;

/// <summary>
/// The ordered log of validated orders for each phase (spec section 11). The simulation run reads
/// a phase's orders from it, so a replay is the initial state plus the world seed plus this log.
/// </summary>
/// <remarks>
/// <para>
/// Whatever order orders are added in, a phase's orders always come back in canonical order (by
/// issuer, then sequence number), so no system ever sees them in an order that depends on how the
/// log was written (spec section 6: simultaneous orders never resolve by internal list order).
/// </para>
/// <para>
/// The campaign manifest heads the log: the first run started from the log writes it, and any later
/// run from the same log (a replay) must have an identical one (spec section 11; ADR-039).
/// </para>
/// </remarks>
public sealed class InputLog
{
    private static readonly IReadOnlyList<Order> NoOrders = [];

    // Kept in ascending (turn, phase) order, so it can be written canonically (hard rule 5).
    private readonly SortedDictionary<(long Turn, int Phase), List<Order>> _byPhase = [];

    /// <summary>The campaign manifest at the head of the log; null until a run has started from it.</summary>
    public CampaignManifest? Manifest { get; private set; }

    /// <summary>Records <paramref name="order"/> for phase <paramref name="phase"/> of turn <paramref name="turn"/>.</summary>
    /// <exception cref="ArgumentOutOfRangeException">The turn or phase is below 1.</exception>
    /// <exception cref="ArgumentException">The phase already has an order with the same issuer and sequence number.</exception>
    public void Add(long turn, int phase, Order order)
    {
        ArgumentOutOfRangeException.ThrowIfLessThan(turn, 1);
        ArgumentOutOfRangeException.ThrowIfLessThan(phase, 1);
        ArgumentNullException.ThrowIfNull(order);

        if (!_byPhase.TryGetValue((turn, phase), out var orders))
        {
            orders = [];
            _byPhase.Add((turn, phase), orders);
        }

        var index = orders.BinarySearch(order, CanonicalOrder.Instance);
        if (index >= 0)
        {
            throw new ArgumentException(
                string.Create(
                    CultureInfo.InvariantCulture,
                    $"Turn {turn}, phase {phase} already has order {order.Sequence} from issuer {order.IssuerId}."),
                nameof(order));
        }

        orders.Insert(~index, order);
    }

    /// <summary>The orders for phase <paramref name="phase"/> of turn <paramref name="turn"/>, by issuer and then sequence number.</summary>
    public IReadOnlyList<Order> OrdersFor(long turn, int phase) =>
        _byPhase.TryGetValue((turn, phase), out var orders) ? orders.AsReadOnly() : NoOrders;

    /// <summary>
    /// Writes the log canonically: the manifest (0 if there is none yet, otherwise 1 and the
    /// manifest), then the number of phases with orders, then each such phase in ascending (turn,
    /// phase) order with its orders in canonical order: issuer, sequence number and tagged payload.
    /// </summary>
    public void WriteCanonical(CanonicalWriter writer)
    {
        ArgumentNullException.ThrowIfNull(writer);
        writer.WriteBoolean(Manifest is not null);
        Manifest?.WriteCanonical(writer);
        writer.WriteCount(_byPhase.Count);
        foreach (var ((turn, phase), orders) in _byPhase)
        {
            writer.WriteInt64(turn);
            writer.WriteInt32(phase);
            writer.WriteCount(orders.Count);
            foreach (var order in orders)
            {
                writer.WriteUInt64(order.IssuerId);
                writer.WriteUInt64(order.Sequence);
                writer.WriteTagged(order.Payload);
            }
        }
    }

    // Called by a run as it starts: records the manifest, or refuses a run whose manifest differs.
    internal void Begin(CampaignManifest manifest)
    {
        if (Manifest is null)
        {
            Manifest = manifest;
            return;
        }

        if (Manifest.FirstDifference(manifest) is { } field)
        {
            throw new CampaignManifestMismatchException(
                field,
                "This input log was recorded with a different campaign manifest (first difference: " + field + "). A replay requires an identical manifest.");
        }
    }

    private sealed class CanonicalOrder : IComparer<Order>
    {
        public static readonly CanonicalOrder Instance = new();

        public int Compare(Order? x, Order? y)
        {
            ArgumentNullException.ThrowIfNull(x);
            ArgumentNullException.ThrowIfNull(y);
            var c = x.IssuerId.CompareTo(y.IssuerId);
            return c != 0 ? c : x.Sequence.CompareTo(y.Sequence);
        }
    }
}
