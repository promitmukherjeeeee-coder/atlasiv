using Atlasiv.Core.Events;
using Atlasiv.Core.Scheduling;

namespace Atlasiv.Core.Orders;

/// <summary>
/// A rare, formally defined point inside a phase at which the player may act (Pass 1 spec section
/// 5). Pass 1 defines none: it is an empty hook (clarification 9), and control returns only at
/// phase and turn-end boundaries.
/// </summary>
public interface IInPhaseInterruptionPoint
{
    /// <summary>Whether resolving <paramref name="resolved"/> hands control to the player before the phase ends.</summary>
    bool InterruptsAt(SimulationEvent<EventPayload> resolved);
}

/// <summary>
/// A conditional military interruption: a campaign running under standing orders stops for a
/// strategically significant event that needs authorisation (spec section 7; M43). Its rules are
/// still open, so Pass 1 defines none: it is an empty hook (clarification 9).
/// </summary>
public interface IConditionalMilitaryInterruption
{
    /// <summary>Whether resolving <paramref name="resolved"/> needs the player's authorisation before the campaign continues.</summary>
    bool InterruptsAt(SimulationEvent<EventPayload> resolved);
}

/// <summary>
/// A state-consistency check that Advance Until runs after every phase and turn end. A failure
/// always stops it, whatever the filter (spec section 7). The real checks arrive with the state
/// store and ledgers (Passes 2 and 3).
/// </summary>
public interface IConsistencyCheck
{
    /// <summary>Checks the state after <paramref name="completed"/>. Returns null if it is consistent, or what is wrong.</summary>
    string? Check(TimelineEntry completed);
}
