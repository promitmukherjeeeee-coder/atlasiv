using System;
using Atlasiv.Core.Replay;
using Atlasiv.Core.Time;

namespace Atlasiv.Core.Orders;

/// <summary>What a standing-order notice reports.</summary>
/// <remarks>There is no value 0, so a kind that was never set is never mistaken for a real one.</remarks>
public enum NoticeKind
{
    /// <summary>An order was issued (EV-ORDER-ISSUED).</summary>
    Issued = 1,

    /// <summary>An order was revised (EV-ORDER-REVISED).</summary>
    Revised = 2,

    /// <summary>An order ended: failed, completed, expired or cancelled (EV-ORDER-ENDED).</summary>
    Ended = 3,

    /// <summary>An order reached its expiry under the renew-prompt policy and needs the issuer's decision (owner ruling J7-Q3).</summary>
    RenewalNeeded = 4,
}

/// <summary>Something the book reports for the run to publish as an event.</summary>
/// <param name="Kind">What happened.</param>
/// <param name="OrderId">The order it happened to.</param>
/// <param name="At">When it happened.</param>
/// <param name="State">The order's state afterwards.</param>
/// <param name="Reason">Why, for a paused or failed order; null otherwise.</param>
public sealed record StandingOrderNotice(NoticeKind Kind, ulong OrderId, Instant At, StandingOrderState State, OrderReason? Reason) : ICanonicalForm
{
    /// <summary>Writes the kind, order, instant, state and reason.</summary>
    public void WriteCanonical(CanonicalWriter writer)
    {
        ArgumentNullException.ThrowIfNull(writer);
        writer.WriteInt32((int)Kind);
        writer.WriteUInt64(OrderId);
        writer.WriteInstant(At);
        writer.WriteInt32((int)State);
        writer.WriteOptionalInt32((int?)Reason);
    }
}
