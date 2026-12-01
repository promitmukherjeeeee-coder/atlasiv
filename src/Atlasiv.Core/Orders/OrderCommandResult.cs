using System.Collections.Generic;

namespace Atlasiv.Core.Orders;

/// <summary>
/// How a standing-order command was settled (Phase 0 commands.yaml outcome classes). Only
/// <see cref="Accepted"/> changes anything.
/// </summary>
/// <remarks>There is no value 0, so an outcome that was never set is never mistaken for a real one.</remarks>
public enum OrderCommandOutcome
{
    /// <summary>The command was carried out.</summary>
    Accepted = 1,

    /// <summary>The same request was already carried out; nothing changes (an issue is idempotent per order ID).</summary>
    AlreadyApplied = 2,

    /// <summary>The command is malformed or names something that does not exist; nothing changes.</summary>
    InvalidInput = 3,

    /// <summary>The actor may not give this command; nothing changes.</summary>
    Unauthorised = 4,

    /// <summary>The rules forbid the command in the order's current state; nothing changes.</summary>
    RuleRejection = 5,
}

/// <summary>The result of a standing-order command: its outcome, why it was refused, and what it reports.</summary>
/// <param name="Outcome">How the command was settled.</param>
/// <param name="Refusal">Why it was refused, in plain words; null when it was not.</param>
/// <param name="Notices">What the run should publish as events, in order.</param>
public sealed record OrderCommandResult(OrderCommandOutcome Outcome, string? Refusal, IReadOnlyList<StandingOrderNotice> Notices);
