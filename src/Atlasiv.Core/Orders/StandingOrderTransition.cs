using System;
using Atlasiv.Core.Replay;
using Atlasiv.Core.Time;

namespace Atlasiv.Core.Orders;

/// <summary>One change of a standing order's state or reason, as the book records it.</summary>
/// <param name="OrderId">The order.</param>
/// <param name="At">When it changed.</param>
/// <param name="From">The state before; null when the order was issued.</param>
/// <param name="To">The state after.</param>
/// <param name="Reason">The reason after; null when there is none.</param>
public sealed record StandingOrderTransition(ulong OrderId, Instant At, StandingOrderState? From, StandingOrderState To, OrderReason? Reason) : ICanonicalForm
{
    /// <summary>Writes the order, instant, state before, state after and reason.</summary>
    public void WriteCanonical(CanonicalWriter writer)
    {
        ArgumentNullException.ThrowIfNull(writer);
        writer.WriteUInt64(OrderId);
        writer.WriteInstant(At);
        writer.WriteOptionalInt32((int?)From);
        writer.WriteInt32((int)To);
        writer.WriteOptionalInt32((int?)Reason);
    }
}
