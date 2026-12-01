namespace Atlasiv.Core.Orders;

/// <summary>
/// Where a standing order stands (Pass 1 spec section 7, the 28 Nov 2026 amendment, and owner
/// ruling J7-Q1 of 1 Dec 2026). Active, paused and partial orders are live; the other four are
/// final. The Phase 0 record's "suspended" is <see cref="Paused"/>, and an order waiting for its
/// start condition is paused too (owner ruling J7-Q2).
/// </summary>
/// <remarks>There is no value 0, so a state that was never set is refused rather than read as active.</remarks>
public enum StandingOrderState
{
    /// <summary>Carrying out its command in full.</summary>
    Active = 1,

    /// <summary>Doing nothing and committing nothing until it may resume; its reason says why.</summary>
    Paused = 2,

    /// <summary>Carrying out only part of its command, under its declared terms; its reason says why.</summary>
    Partial = 3,

    /// <summary>Ended because it could not be carried out; its reason says why.</summary>
    Failed = 4,

    /// <summary>Ended because its command was fully carried out.</summary>
    Completed = 5,

    /// <summary>Ended at its expiry.</summary>
    Expired = 6,

    /// <summary>Ended by its issuer.</summary>
    Cancelled = 7,
}
