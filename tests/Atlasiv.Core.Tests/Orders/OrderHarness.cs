using System;
using System.Collections.Generic;
using Atlasiv.Core.Orders;
using Atlasiv.Core.Replay;
using Atlasiv.Core.Time;

namespace Atlasiv.Core.Tests.Orders;

/// <summary>Shared helpers for standing-order tests.</summary>
internal static class OrderHarness
{
    public const ulong Issuer = 7;

    public static Instant Date(long year, int month, int day) => Instant.FromDate(new CalendarDate(year, month, day));

    /// <summary>The 1-year step's quarter starting on the 1st of <paramref name="month"/> in <paramref name="year"/>.</summary>
    public static TimeInterval Quarter(long year, int month) =>
        new(Date(year, month, 1), month == 10 ? Date(year + 1, 1, 1) : Date(year, month + 3, 1));

    public static readonly ExceptionPolicy PauseOnAll = new(BlockResponse.Pause, BlockResponse.Pause, BlockResponse.Pause);

    public static readonly ExceptionPolicy FailOnAll = new(BlockResponse.Fail, BlockResponse.Fail, BlockResponse.Fail);

    /// <summary>Terms for order <paramref name="id"/>, with the given hooks or permissive defaults.</summary>
    public static StandingOrderTerms Terms(
        ulong id,
        IOrderAuthority? authority = null,
        long? requiredActiveSeconds = null,
        OrderLimits? limits = null,
        IStartCondition? start = null,
        IReadOnlyList<IOrderConstraint>? constraints = null,
        int priority = 0,
        IReadOnlyList<ISuspensionRule>? suspension = null,
        ExceptionPolicy? exceptions = null,
        Instant? expiry = null,
        ExpiryPolicy? expiryPolicy = null,
        StandingOrderTerms? fallback = null,
        string label = "work") =>
        new(
            id,
            Issuer,
            authority ?? Authority.Granted(),
            Target: 100 + id,
            new Work(label) { RequiredActiveSeconds = requiredActiveSeconds },
            limits ?? OrderLimits.None,
            start,
            constraints ?? [],
            priority,
            suspension ?? [],
            exceptions ?? PauseOnAll,
            expiry,
            expiryPolicy,
            fallback);
}

/// <summary>A test command carrying a label.</summary>
internal sealed record Work(string Label) : StandingOrderCommand
{
    protected override void WriteFields(CanonicalWriter writer) => writer.WriteString(Label);
}

/// <summary>An authority the test can grant and withdraw.</summary>
internal sealed class Authority : IOrderAuthority
{
    public bool Held { get; set; }

    public static Authority Granted() => new() { Held = true };

    public bool Holds(StandingOrder order, Instant at) => Held;

    public void WriteCanonical(CanonicalWriter writer) => writer.WriteBoolean(Held);
}

/// <summary>A switch the test flips, used as a start condition or a suspension rule.</summary>
internal sealed class Switch : IStartCondition, ISuspensionRule
{
    public bool On { get; set; }

    public bool Holds(StandingOrder order, Instant at) => On;

    public bool Suspends(StandingOrder order, Instant at) => On;

    public void WriteCanonical(CanonicalWriter writer) => writer.WriteBoolean(On);
}

/// <summary>A constraint that forbids irreversible steps.</summary>
internal sealed class NoIrreversibleSteps : IOrderConstraint
{
    public bool Allows(StandingOrder order, OrderStep step) => !step.Irreversible;

    public void WriteCanonical(CanonicalWriter writer)
    {
    }
}

/// <summary>
/// An executor whose next step for each order is set by the test (a full, reversible, free step
/// unless told otherwise). Records every step it is asked to apply.
/// </summary>
internal sealed class ScriptedExecutor : IStandingOrderExecutor
{
    private readonly Dictionary<ulong, OrderStep> _next = [];

    public List<(ulong OrderId, Instant At, OrderStep Step)> Applied { get; } = [];

    public OrderStep Default { get; set; } = new(Fulfilment.Full, 0, irreversible: false);

    public void Next(ulong orderId, OrderStep step) => _next[orderId] = step;

    public OrderStep Plan(StandingOrder order, TimeInterval phase) =>
        _next.TryGetValue(order.OrderId, out var step) ? step : Default;

    public void Apply(StandingOrder order, OrderStep step, TimeInterval phase) => Applied.Add((order.OrderId, phase.Start, step));
}
