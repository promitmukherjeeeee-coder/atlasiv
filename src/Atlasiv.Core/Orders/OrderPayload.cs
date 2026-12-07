using Atlasiv.Core.Replay;

namespace Atlasiv.Core.Orders;

/// <summary>
/// What an order asks for. Each system that takes orders defines its own payload records by
/// deriving from this one. Every payload writes its canonical form, which the input log's
/// canonical serialization uses (spec section 11).
/// </summary>
public abstract record OrderPayload : ICanonicalForm
{
    /// <inheritdoc/>
    public abstract void WriteCanonical(CanonicalWriter writer);
}
