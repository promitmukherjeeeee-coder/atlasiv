using Atlasiv.Core.Replay;

namespace Atlasiv.Core.Orders;

/// <summary>
/// The command a standing order carries out (Phase 0 f.order.command_type and f.order.parameters).
/// Each system that takes standing orders derives its own commands from this record.
/// </summary>
/// <remarks>
/// Its canonical form (spec section 11) is <see cref="RequiredActiveSeconds"/>, then the derived
/// command's own fields, written by <see cref="WriteFields"/>.
/// </remarks>
public abstract record StandingOrderCommand : ICanonicalForm
{
    /// <summary>
    /// How long the order must spend carrying the command out (active or partial) before it is
    /// complete, in elapsed seconds; null for an order with no set length. It is real elapsed
    /// time, so it is the same whatever the turn step, and across a step switch (spec section 4).
    /// Time spent paused does not count. Must be positive when given.
    /// </summary>
    public long? RequiredActiveSeconds { get; init; }

    /// <inheritdoc/>
    public void WriteCanonical(CanonicalWriter writer)
    {
        System.ArgumentNullException.ThrowIfNull(writer);
        writer.WriteOptionalInt64(RequiredActiveSeconds);
        WriteFields(writer);
    }

    /// <summary>Writes the derived command's own fields, in their fixed order.</summary>
    protected abstract void WriteFields(CanonicalWriter writer);
}
