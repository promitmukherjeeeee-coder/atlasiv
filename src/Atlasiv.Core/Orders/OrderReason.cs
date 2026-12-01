namespace Atlasiv.Core.Orders;

/// <summary>Why a standing order is paused or failed (Pass 1 spec section 7; owner rulings J7-Q2 and J7-Q3).</summary>
/// <remarks>There is no value 0, so a reason that was never set is never mistaken for a real one.</remarks>
public enum OrderReason
{
    /// <summary>Its start condition has not yet held (owner ruling J7-Q2).</summary>
    WaitingForStartCondition = 1,

    /// <summary>One of its suspension rules holds.</summary>
    SuspensionRule = 2,

    /// <summary>Its next step cannot be carried out, or would break one of its constraints.</summary>
    Impossible = 3,

    /// <summary>Its next step cannot be paid for, or would take its committed costs past its spending limit.</summary>
    Unaffordable = 4,

    /// <summary>Its next step is irreversible and its authority no longer holds.</summary>
    Unauthorised = 5,

    /// <summary>It reached its expiry under the renew-prompt policy and waits for the issuer to renew or cancel it (owner ruling J7-Q3).</summary>
    AwaitingRenewal = 6,
}
