using System;
using Atlasiv.Core.Events;
using Atlasiv.Core.Replay;
using Atlasiv.Core.Time;

namespace Atlasiv.Core.Orders;

/// <summary>Issue a standing order (CMD-ORDER-ISSUE), as logged in the input log.</summary>
/// <param name="Terms">The order's terms.</param>
public sealed record IssueStandingOrder(StandingOrderTerms Terms) : OrderPayload
{
    /// <inheritdoc/>
    public override void WriteCanonical(CanonicalWriter writer) => Terms.WriteCanonical(writer);
}

/// <summary>Revise a standing order (CMD-ORDER-REVISE), as logged in the input log.</summary>
/// <param name="OrderId">The order to revise.</param>
/// <param name="Command">Its new command; null to keep the current one.</param>
/// <param name="Expiry">Its new expiry; null to keep the current one.</param>
public sealed record ReviseStandingOrder(ulong OrderId, StandingOrderCommand? Command, Instant? Expiry) : OrderPayload
{
    /// <inheritdoc/>
    public override void WriteCanonical(CanonicalWriter writer)
    {
        ArgumentNullException.ThrowIfNull(writer);
        writer.WriteUInt64(OrderId);
        writer.WriteTagged(Command);
        writer.WriteOptionalInstant(Expiry);
    }
}

/// <summary>Cancel a standing order (CMD-ORDER-CANCEL), as logged in the input log.</summary>
/// <param name="OrderId">The order to cancel.</param>
public sealed record CancelStandingOrder(ulong OrderId) : OrderPayload
{
    /// <inheritdoc/>
    public override void WriteCanonical(CanonicalWriter writer)
    {
        ArgumentNullException.ThrowIfNull(writer);
        writer.WriteUInt64(OrderId);
    }
}

/// <summary>
/// The payload of the events the standing-order book publishes: EV-ORDER-ISSUED, EV-ORDER-REVISED
/// and EV-ORDER-ENDED (Phase 0 events.yaml), and the renewal prompt of owner ruling J7-Q3.
/// </summary>
/// <remarks>
/// A failure (spec section 7's default stop list) and a renewal prompt are decision-critical and
/// carry a stop category; everything else is informational and has none.
/// </remarks>
/// <param name="Notice">What happened.</param>
public sealed record StandingOrderEvent(StandingOrderNotice Notice) : EventPayload, IStopCategorised
{
    /// <inheritdoc/>
    public StopCategory? StopCategory => Notice switch
    {
        { Kind: NoticeKind.Ended, State: StandingOrderState.Failed } => Events.StopCategory.StandingOrderFailure,
        { Kind: NoticeKind.RenewalNeeded } => Events.StopCategory.StandingOrderRenewal,
        _ => null,
    };

    /// <summary>Whether the event halts Advance Until by default.</summary>
    public InterruptionClass Interruption => StopCategory is null ? InterruptionClass.Informational : InterruptionClass.DecisionCritical;

    /// <inheritdoc/>
    public override void WriteCanonical(CanonicalWriter writer)
    {
        ArgumentNullException.ThrowIfNull(writer);
        writer.WriteInt32((int)Notice.Kind);
        writer.WriteUInt64(Notice.OrderId);
        writer.WriteInstant(Notice.At);
        writer.WriteInt32((int)Notice.State);
        writer.WriteOptionalInt32((int?)Notice.Reason);
    }
}

/// <summary>
/// The marker the book schedules for something due at an exact instant inside a phase: the end of
/// an order's required active time, or its expiry (PROC-ORDER-EXPIRY). Resolving it settles the
/// order at that instant.
/// </summary>
/// <param name="OrderId">The order something is due for.</param>
public sealed record StandingOrderDue(ulong OrderId) : EventPayload
{
    /// <inheritdoc/>
    public override void WriteCanonical(CanonicalWriter writer)
    {
        ArgumentNullException.ThrowIfNull(writer);
        writer.WriteUInt64(OrderId);
    }
}
