namespace Atlasiv.Core.Orders;

/// <summary>
/// What happens when a standing order reaches its expiry (28 Nov 2026 amendment; Phase 0
/// f.order.expiry_policy; owner rulings J7-Q3 and J7-Q4). Whatever the policy, an order never
/// commits at or after its expiry (INV-TIME-03).
/// </summary>
/// <remarks>There is no value 0, so a policy that was never set is refused.</remarks>
public enum ExpiryPolicy
{
    /// <summary>The order ends as expired.</summary>
    Expire = 1,

    /// <summary>The order pauses and the issuer is asked to renew it with a later expiry or cancel it.</summary>
    RenewPrompt = 2,

    /// <summary>The order ends as expired and the fallback order stored on it starts in its place.</summary>
    FallbackOrder = 3,
}
