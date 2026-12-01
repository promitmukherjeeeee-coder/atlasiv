using System;

namespace Atlasiv.Core.Orders;

/// <summary>Whether a blocked standing order pauses (and tries again next phase) or fails.</summary>
/// <remarks>There is no value 0, so a response that was never set is refused.</remarks>
public enum BlockResponse
{
    /// <summary>Pause, and try again at the next phase's commit.</summary>
    Pause = 1,

    /// <summary>Fail: the order ends.</summary>
    Fail = 2,
}

/// <summary>
/// A standing order's exception policy: what it does when its next step is impossible,
/// unaffordable or unauthorised (Pass 1 spec section 7: such orders "become paused, partial or
/// failed"). The issuer sets every response; there is no default.
/// </summary>
public sealed record ExceptionPolicy
{
    /// <summary>Creates a policy.</summary>
    /// <exception cref="ArgumentOutOfRangeException">A response is not a defined value.</exception>
    public ExceptionPolicy(BlockResponse onImpossible, BlockResponse onUnaffordable, BlockResponse onUnauthorised)
    {
        OnImpossible = Check(onImpossible);
        OnUnaffordable = Check(onUnaffordable);
        OnUnauthorised = Check(onUnauthorised);
    }

    /// <summary>What to do when the next step is impossible or breaks a constraint.</summary>
    public BlockResponse OnImpossible { get; }

    /// <summary>What to do when the next step is unaffordable or over the spending limit.</summary>
    public BlockResponse OnUnaffordable { get; }

    /// <summary>What to do when the next step is irreversible and the order's authority no longer holds.</summary>
    public BlockResponse OnUnauthorised { get; }

    internal BlockResponse For(OrderReason reason) => reason switch
    {
        OrderReason.Impossible => OnImpossible,
        OrderReason.Unaffordable => OnUnaffordable,
        OrderReason.Unauthorised => OnUnauthorised,
        _ => throw new ArgumentOutOfRangeException(nameof(reason), reason, "Only a blocked step has an exception response."),
    };

    private static BlockResponse Check(BlockResponse response) =>
        response is BlockResponse.Pause or BlockResponse.Fail
            ? response
            : throw new ArgumentOutOfRangeException(nameof(response), response, "A block response is Pause or Fail.");
}
