using Atlasiv.Core.Events;
using Atlasiv.Core.Scheduling;

namespace Atlasiv.Core.Orders;

/// <summary>
/// Decides when a run stops early. A run that resolves a stopping event finishes the phase (or
/// turn end) it is in and then stops, so control always returns at a phase boundary (spec
/// clarification 9). <see cref="AdvanceUntil"/> builds its stop list and consistency checks on this.
/// </summary>
public interface IStopFilter
{
    /// <summary>Whether <paramref name="resolved"/> stops the run at the end of the current phase or turn end.</summary>
    bool StopsOn(SimulationEvent<EventPayload> resolved);

    /// <summary>
    /// Whether the run stops now that <paramref name="completed"/> has finished. Called once after
    /// every phase and turn end. Advance Until runs its consistency checks here.
    /// </summary>
    bool StopsAfter(TimelineEntry completed) => false;
}
