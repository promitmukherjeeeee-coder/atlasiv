using Atlasiv.Core.Events;
using Atlasiv.Core.Replay;
using Atlasiv.Core.Time;

namespace Atlasiv.Core.Scheduling;

/// <summary>
/// A system the scheduler runs: it registers in one stage with a natural period, runs when that
/// period is due, and resolves the events it created.
/// </summary>
public interface ISimulationSystem
{
    /// <summary>The system's ID, stage and natural period. Read once, when the run starts.</summary>
    SystemRegistration Registration { get; }

    /// <summary>
    /// Runs the system once, in its stage, covering <paramref name="covered"/>: all the time since
    /// its last run (or since the epoch), in one pass (spec clarification 8).
    /// </summary>
    void Run(SystemContext context, TimeInterval covered);

    /// <summary>Resolves <paramref name="resolved"/>, an event this system scheduled, at its timestamp and stage.</summary>
    void Resolve(SimulationEvent<EventPayload> resolved, SystemContext context);

    /// <summary>
    /// Writes the system's authoritative state for the state hash (spec section 11): every field in a
    /// fixed order, entities in ascending stable-ID order (hard rule 5). Called after every phase
    /// and turn end, and once when the run starts. It must not change anything. Caches that can be
    /// rebuilt from the state, such as a propagator cache (ENG-014), are left out.
    /// </summary>
    void WriteState(CanonicalWriter writer);
}
