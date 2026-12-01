using System;
using Atlasiv.Core.Numerics;

namespace Atlasiv.Core.Orders;

/// <summary>How much of a standing order's next step can be carried out, as its executor plans it.</summary>
/// <remarks>There is no value 0, so a plan that was never filled in is refused.</remarks>
public enum Fulfilment
{
    /// <summary>The whole step.</summary>
    Full = 1,

    /// <summary>Only part of the step, under the order's declared terms.</summary>
    Partial = 2,

    /// <summary>None of it: the step cannot be carried out.</summary>
    Impossible = 3,

    /// <summary>None of it: the step cannot be paid for.</summary>
    Unaffordable = 4,
}

/// <summary>
/// The next step of a standing order, as its executor plans it for one phase: how much of it can
/// be carried out, what it costs, and whether it can be undone.
/// </summary>
public sealed record OrderStep
{
    /// <summary>Creates a step.</summary>
    /// <param name="fulfilment">How much of the step can be carried out.</param>
    /// <param name="cost">What committing it costs, in the money's 64-bit base units; never negative.</param>
    /// <param name="irreversible">Whether it cannot be undone. An irreversible step needs the order's authority to hold.</param>
    /// <exception cref="ArgumentOutOfRangeException">The fulfilment is not a defined value.</exception>
    /// <exception cref="SimulationDomainException">The cost is negative (it comes from game data; ENG-004).</exception>
    public OrderStep(Fulfilment fulfilment, long cost, bool irreversible)
    {
        if (fulfilment is < Fulfilment.Full or > Fulfilment.Unaffordable)
        {
            throw new ArgumentOutOfRangeException(nameof(fulfilment), fulfilment, "Not a fulfilment.");
        }

        if (cost < 0)
        {
            throw new SimulationDomainException(nameof(cost), cost, "A step's cost cannot be negative.");
        }
        Fulfilment = fulfilment;
        Cost = cost;
        Irreversible = irreversible;
    }

    /// <summary>How much of the step can be carried out.</summary>
    public Fulfilment Fulfilment { get; }

    /// <summary>What committing it costs, in base money units. Once committed it is never refunded.</summary>
    public long Cost { get; }

    /// <summary>Whether it cannot be undone.</summary>
    public bool Irreversible { get; }
}
