using System;
using System.Collections.Generic;
using Atlasiv.Core.Events;
using Atlasiv.Core.Scheduling;

namespace Atlasiv.Core.Orders;

/// <summary>Why Advance Until returned control.</summary>
/// <remarks>There is no value 0, so a result that was never filled in is never mistaken for a real one.</remarks>
public enum AdvanceUntilStop
{
    /// <summary>It ran every turn it was allowed without a stop.</summary>
    HorizonReached = 1,

    /// <summary>An event the filter stops on resolved; its phase or turn end finished first.</summary>
    StopEvent = 2,

    /// <summary>A consistency check failed after a phase or turn end.</summary>
    ConsistencyCheckFailed = 3,
}

/// <summary>A consistency check that failed, and after which phase or turn end.</summary>
/// <param name="Entry">The phase or turn end after which it failed.</param>
/// <param name="Check">The check.</param>
/// <param name="Problem">What it found wrong.</param>
public sealed record ConsistencyFailure(TimelineEntry Entry, IConsistencyCheck Check, string Problem);

/// <summary>What an Advance Until call did and why it stopped.</summary>
/// <param name="Timeline">Every phase and turn end it resolved.</param>
/// <param name="Stop">Why it returned control.</param>
/// <param name="StoppedBy">The event that stopped it, for <see cref="AdvanceUntilStop.StopEvent"/>, or a stop event in the same phase or turn end as a failed check; null otherwise.</param>
/// <param name="Failures">The consistency checks that failed, for <see cref="AdvanceUntilStop.ConsistencyCheckFailed"/>; empty otherwise.</param>
public sealed record AdvanceUntilResult(
    SimulationTimeline Timeline, AdvanceUntilStop Stop, SimulationEvent<EventPayload>? StoppedBy, IReadOnlyList<ConsistencyFailure> Failures);

/// <summary>
/// Advance Until (Pass 1 spec section 7; clarifications 9, 10 and 11): runs the simulation phase
/// by phase and through turn ends until an event the filter stops on resolves, a consistency
/// check fails, or the horizon is reached.
/// </summary>
/// <remarks>
/// <para>An event stops it when:</para>
/// <list type="bullet">
/// <item>its payload has a <see cref="StopCategory"/> and the filter stops on that category; or</item>
/// <item>its payload has no category and the event is decision-critical (spec section 5).</item>
/// </list>
/// <para>
/// The phase (or turn end) in which it resolves always finishes first, so control returns only at
/// a boundary. Every phase is resolved: a quiet phase is never skipped, it simply does not hand
/// control back. Stopping and calling again carries on exactly where it left off.
/// </para>
/// <para>
/// The consistency checks run after every phase and turn end. The filter cannot turn them off: a
/// failure always stops Advance Until.
/// </para>
/// <para>
/// In-phase interruption points and conditional military interruptions are empty hooks in Pass 1
/// (<see cref="InPhaseInterruptionPoints"/>, <see cref="ConditionalMilitaryInterruptions"/>).
/// </para>
/// </remarks>
public sealed class AdvanceUntil
{
    private static readonly IInPhaseInterruptionPoint[] NoInPhasePoints = [];
    private static readonly IConditionalMilitaryInterruption[] NoMilitaryInterruptions = [];

    private readonly IConsistencyCheck[] _checks;

    /// <summary>Creates Advance Until with <paramref name="filter"/> and the consistency checks it always runs.</summary>
    /// <exception cref="ArgumentException">A check is null.</exception>
    public AdvanceUntil(AdvanceUntilFilter filter, IReadOnlyList<IConsistencyCheck> consistencyChecks)
    {
        ArgumentNullException.ThrowIfNull(filter);
        ArgumentNullException.ThrowIfNull(consistencyChecks);
        _checks = new IConsistencyCheck[consistencyChecks.Count];
        for (var i = 0; i < _checks.Length; i++)
        {
            _checks[i] = consistencyChecks[i] ?? throw new ArgumentException("A consistency check is null.", nameof(consistencyChecks));
        }

        Filter = filter;
    }

    /// <summary>The default filter and no consistency checks (Pass 1 has no state to check yet).</summary>
    public static AdvanceUntil Standard { get; } = new(AdvanceUntilFilter.Default, []);

    /// <summary>The in-phase interruption points. Always empty in Pass 1.</summary>
    public static IReadOnlyList<IInPhaseInterruptionPoint> InPhaseInterruptionPoints => NoInPhasePoints;

    /// <summary>The conditional military interruptions. Always empty in Pass 1: their rules are still open.</summary>
    public static IReadOnlyList<IConditionalMilitaryInterruption> ConditionalMilitaryInterruptions => NoMilitaryInterruptions;

    /// <summary>The player's filter.</summary>
    public AdvanceUntilFilter Filter { get; }

    /// <summary>The consistency checks, which run whatever the filter says.</summary>
    public IReadOnlyList<IConsistencyCheck> ConsistencyChecks => _checks;

    /// <summary>The same Advance Until with a different filter. The consistency checks stay.</summary>
    public AdvanceUntil WithFilter(AdvanceUntilFilter filter) => new(filter, _checks);

    /// <summary>
    /// Advances <paramref name="run"/> until it stops, or until <paramref name="maxTurnEnds"/>
    /// more turn ends have completed.
    /// </summary>
    /// <exception cref="ArgumentOutOfRangeException"><paramref name="maxTurnEnds"/> is negative.</exception>
    public AdvanceUntilResult Run(SimulationRun run, long maxTurnEnds)
    {
        ArgumentNullException.ThrowIfNull(run);
        var stops = new Stops(this);
        var timeline = run.RunTurns(maxTurnEnds, stops);
        if (stops.Failures.Count > 0)
        {
            // A stop event in the same phase is kept too, so neither reason is lost.
            return new AdvanceUntilResult(timeline, AdvanceUntilStop.ConsistencyCheckFailed, timeline.StoppedBy, stops.Failures);
        }

        return timeline.StoppedBy is { } stoppedBy
            ? new AdvanceUntilResult(timeline, AdvanceUntilStop.StopEvent, stoppedBy, [])
            : new AdvanceUntilResult(timeline, AdvanceUntilStop.HorizonReached, null, []);
    }

    private bool StopsOn(SimulationEvent<EventPayload> resolved) =>
        resolved.Payload is IStopCategorised { StopCategory: { } category }
            ? Filter.StopsOn(category)
            : resolved.Interruption == InterruptionClass.DecisionCritical;

    private sealed class Stops(AdvanceUntil advance) : IStopFilter
    {
        public List<ConsistencyFailure> Failures { get; } = [];

        public bool StopsOn(SimulationEvent<EventPayload> resolved) => advance.StopsOn(resolved);

        public bool StopsAfter(TimelineEntry completed)
        {
            foreach (var check in advance._checks)
            {
                if (check.Check(completed) is { } problem)
                {
                    Failures.Add(new ConsistencyFailure(completed, check, problem));
                }
            }

            return Failures.Count > 0;
        }
    }
}
