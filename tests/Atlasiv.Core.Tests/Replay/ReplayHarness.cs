using System;
using Atlasiv.Core.Events;
using Atlasiv.Core.Orders;
using Atlasiv.Core.Randomness;
using Atlasiv.Core.Replay;
using Atlasiv.Core.Scheduling;
using Atlasiv.Core.Time;

namespace Atlasiv.Core.Tests.Replay;

/// <summary>
/// A test system with real state: three walkers (entities 1 to 3) whose positions move by a random
/// step in every phase, from <paramref name="drawsFromTurn"/> on, and by the amounts of any
/// <see cref="Push"/> orders. It runs in phase stage 6 in every phase of every step.
/// </summary>
internal sealed class Walker(uint id, long drawsFromTurn = 1, long start = 0) : ISimulationSystem
{
    private readonly long[] _positions = [start, start, start];

    public SystemRegistration Registration { get; } = new(id, ResolutionStage.Phase(6), NaturalPeriod.PhaseOf(TurnStep.OneMonth));

    public long Position(int entity) => _positions[entity - 1];

    public void Run(SystemContext context, TimeInterval covered)
    {
        foreach (var order in context.Orders)
        {
            if (order.Payload is Push push)
            {
                _positions[0] = checked(_positions[0] + push.Amount);
            }
        }

        if (context.Turn < drawsFromTurn)
        {
            return;
        }

        for (var entity = 1; entity <= _positions.Length; entity++)
        {
            var draws = new RandomDraws(context.Draws((ulong)entity));
            _positions[entity - 1] = checked(_positions[entity - 1] + draws.NextInRange(-10, 10));
        }
    }

    public void Resolve(SimulationEvent<EventPayload> resolved, SystemContext context) =>
        throw new InvalidOperationException("The walker schedules no events.");

    public void WriteState(CanonicalWriter writer)
    {
        writer.WriteCount(_positions.Length);
        foreach (var position in _positions)
        {
            writer.WriteInt64(position);
        }
    }
}

/// <summary>An order that pushes walker 1 by <paramref name="Amount"/>.</summary>
internal sealed record Push(long Amount) : OrderPayload
{
    public override void WriteCanonical(CanonicalWriter writer) => writer.WriteInt64(Amount);
}

/// <summary>
/// A test system that, in phase 1 of turn 1, schedules one event carrying <paramref name="text"/>
/// for <paramref name="at"/>, and does nothing when it resolves. It holds no state of its own.
/// </summary>
internal sealed class Reminder(uint id, Instant at, string text) : ISimulationSystem
{
    public SystemRegistration Registration { get; } = new(id, ResolutionStage.Phase(4), NaturalPeriod.PhaseOf(TurnStep.OneMonth));

    public void Run(SystemContext context, TimeInterval covered)
    {
        if (context.Turn == 1 && context.Slot == TurnSlot.Phase(1))
        {
            context.Schedule(at, ResolutionStage.Phase(4), 0, InterruptionClass.Informational, new Tests.Scheduling.Note(text));
        }
    }

    public void Resolve(SimulationEvent<EventPayload> resolved, SystemContext context)
    {
    }

    public void WriteState(CanonicalWriter writer)
    {
    }
}
