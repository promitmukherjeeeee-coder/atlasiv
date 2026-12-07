using System;
using System.Collections.Generic;
using Atlasiv.Core.Replay;
using Atlasiv.Core.Time;

namespace Atlasiv.Core.Orders;

/// <summary>
/// Everything an issuer sets on a standing order: the fields of Pass 1 spec section 7 (issuer,
/// authority, target, limits, start condition, constraints, priority, suspension rules, exception
/// policy, expiry), the expiry policy of the 28 Nov 2026 amendment, the fallback of owner ruling
/// J7-Q4, and the command the order carries out.
/// </summary>
/// <param name="OrderId">The order's ID, chosen by the issuer; also its idempotency key (CMD-ORDER-ISSUE). A placeholder 64-bit ID until Pass 2.</param>
/// <param name="Issuer">The entity that issues the order (a placeholder 64-bit entity ID until Pass 2).</param>
/// <param name="Authority">The power the order acts under.</param>
/// <param name="Target">The entity the order acts on (a placeholder 64-bit entity ID until Pass 2).</param>
/// <param name="Command">What the order carries out.</param>
/// <param name="Limits">The order's limits.</param>
/// <param name="StartCondition">When the order may start; null to start at once.</param>
/// <param name="Constraints">How the order may be carried out; checked in the order given.</param>
/// <param name="Priority">The order's place in each phase's commit: lower numbers commit first, then lower IDs.</param>
/// <param name="SuspensionRules">When the order pauses itself; checked in the order given.</param>
/// <param name="ExceptionPolicy">What the order does when its next step is blocked.</param>
/// <param name="Expiry">The instant the order expires; null for none. Must be after the instant it is issued.</param>
/// <param name="ExpiryPolicy">What happens at expiry; required with an expiry and refused without one.</param>
/// <param name="Fallback">The order that starts in this one's place when it expires; required with, and only with, the fallback-order policy.</param>
public sealed record StandingOrderTerms(
    ulong OrderId,
    ulong Issuer,
    IOrderAuthority Authority,
    ulong Target,
    StandingOrderCommand Command,
    OrderLimits Limits,
    IStartCondition? StartCondition,
    IReadOnlyList<IOrderConstraint> Constraints,
    int Priority,
    IReadOnlyList<ISuspensionRule> SuspensionRules,
    ExceptionPolicy ExceptionPolicy,
    Instant? Expiry,
    ExpiryPolicy? ExpiryPolicy,
    StandingOrderTerms? Fallback) : ICanonicalForm
{
    /// <summary>
    /// Writes the terms in their declared order. Open types (the hooks and the command) are tagged with
    /// their type; lists keep the order the issuer gave, which is the order they are checked in.
    /// </summary>
    public void WriteCanonical(CanonicalWriter writer)
    {
        ArgumentNullException.ThrowIfNull(writer);
        writer.WriteUInt64(OrderId);
        writer.WriteUInt64(Issuer);
        writer.WriteTagged(Authority);
        writer.WriteUInt64(Target);
        writer.WriteTagged(Command);
        writer.WriteOptionalInt64(Limits.SpendingCap);
        writer.WriteTagged(StartCondition);
        writer.WriteCount(Constraints.Count);
        foreach (var constraint in Constraints)
        {
            writer.WriteTagged(constraint);
        }

        writer.WriteInt32(Priority);
        writer.WriteCount(SuspensionRules.Count);
        foreach (var rule in SuspensionRules)
        {
            writer.WriteTagged(rule);
        }

        writer.WriteInt32((int)ExceptionPolicy.OnImpossible);
        writer.WriteInt32((int)ExceptionPolicy.OnUnaffordable);
        writer.WriteInt32((int)ExceptionPolicy.OnUnauthorised);
        writer.WriteOptionalInstant(Expiry);
        writer.WriteOptionalInt32((int?)ExpiryPolicy);
        writer.WriteBoolean(Fallback is not null);
        Fallback?.WriteCanonical(writer);
    }
}
