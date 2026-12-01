using System;
using Atlasiv.Core.Numerics;

namespace Atlasiv.Core.Orders;

/// <summary>
/// A standing order's limits (Pass 1 spec section 7). Pass 1 has one: a cap on the total cost it
/// may commit, which development orders will use (A17). Further limits arrive with their systems.
/// </summary>
public sealed record OrderLimits
{
    /// <summary>No limits.</summary>
    public static readonly OrderLimits None = new(spendingCap: null);

    /// <summary>Creates limits.</summary>
    /// <param name="spendingCap">The most the order may ever commit, in the money's 64-bit base units; null for no cap.</param>
    /// <exception cref="SimulationDomainException">The cap is negative (it comes from game data; ENG-004).</exception>
    public OrderLimits(long? spendingCap)
    {
        if (spendingCap is < 0)
        {
            throw new SimulationDomainException(nameof(spendingCap), spendingCap, "A spending cap cannot be negative.");
        }

        SpendingCap = spendingCap;
    }

    /// <summary>The most the order may ever commit, in base money units; null for no cap.</summary>
    public long? SpendingCap { get; }
}
