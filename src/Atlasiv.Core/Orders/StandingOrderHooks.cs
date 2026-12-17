using Atlasiv.Core.Replay;
using Atlasiv.Core.Time;

namespace Atlasiv.Core.Orders;

// The hooks a standing order's terms are built from (Pass 1 spec section 7: "Pass 1 builds the
// data structures, state machine and stop-filter mechanism. The real triggers arrive with their
// systems."). The book asks them only at its commit and settle points. They must answer from
// simulation state alone, never from what the player watches or controls. Each hook is part of
// its order's terms, so it writes its canonical form (its type and any settings) for the state hash.

/// <summary>The power a standing order acts under. Its irreversible steps go ahead only while it holds.</summary>
public interface IOrderAuthority : ICanonicalForm
{
    /// <summary>Whether the authority still holds for <paramref name="order"/> at <paramref name="at"/>.</summary>
    bool Holds(StandingOrder order, Instant at);
}

/// <summary>When a standing order may start. Until it first holds, the order is paused and waits.</summary>
public interface IStartCondition : ICanonicalForm
{
    /// <summary>Whether <paramref name="order"/> may start at <paramref name="at"/>.</summary>
    bool Holds(StandingOrder order, Instant at);
}

/// <summary>A rule under which a standing order pauses itself. The order resumes when no rule holds.</summary>
public interface ISuspensionRule : ICanonicalForm
{
    /// <summary>Whether <paramref name="order"/> must pause at <paramref name="at"/>.</summary>
    bool Suspends(StandingOrder order, Instant at);
}

/// <summary>A constraint on how a standing order is carried out. A step it forbids counts as impossible.</summary>
public interface IOrderConstraint : ICanonicalForm
{
    /// <summary>Whether <paramref name="order"/> may take <paramref name="planned"/>.</summary>
    bool Allows(StandingOrder order, OrderStep planned);
}

/// <summary>
/// Carries out standing orders' commands. The real executors arrive with the systems that own
/// what the commands change; Pass 1 tests supply scripted ones.
/// </summary>
public interface IStandingOrderExecutor
{
    /// <summary>Plans <paramref name="order"/>'s step for <paramref name="phase"/>, without changing anything.</summary>
    OrderStep Plan(StandingOrder order, TimeInterval phase);

    /// <summary>
    /// Carries out <paramref name="planned"/>, which the book has checked and committed. What it
    /// changes belongs to other owners, so a real executor must make those changes through the
    /// owners, using the transaction protocol in Phase 0 commands.yaml (CLAUDE.md rule 11), never
    /// by writing their fields directly.
    /// </summary>
    void Apply(StandingOrder order, OrderStep planned, TimeInterval phase);
}
