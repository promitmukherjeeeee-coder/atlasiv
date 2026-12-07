using Atlasiv.Core.Replay;

namespace Atlasiv.Core.Events;

/// <summary>
/// What an event carries. Each system defines its own payload records by deriving from this one,
/// so the simulation run's single event queue holds every system's events while keeping each
/// payload typed.
/// </summary>
/// <remarks>
/// An event waiting in the queue is part of the authoritative state, so every payload writes its
/// canonical form for the state hash (spec section 11).
/// </remarks>
public abstract record EventPayload : ICanonicalForm
{
    /// <inheritdoc/>
    public abstract void WriteCanonical(CanonicalWriter writer);
}
