using System;

namespace Atlasiv.Core.Orders;

/// <summary>
/// Which state changes a standing order may make (Pass 1 spec section 7; owner rulings J7-Q1 and
/// J7-Q2). A live order (active, paused or partial) can always be cancelled, expire or fail, and
/// can move between the live states, except that a paused order must run again before it can
/// complete. Failed, completed, expired and cancelled are final.
/// </summary>
public static class StandingOrderStateMachine
{
    /// <summary>Whether <paramref name="state"/> is final: failed, completed, expired or cancelled.</summary>
    /// <exception cref="ArgumentOutOfRangeException"><paramref name="state"/> is not a defined state.</exception>
    public static bool IsFinal(StandingOrderState state) => Check(state) switch
    {
        StandingOrderState.Active or StandingOrderState.Paused or StandingOrderState.Partial => false,
        _ => true,
    };

    /// <summary>Whether an order in state <paramref name="from"/> may move to <paramref name="to"/>.</summary>
    /// <exception cref="ArgumentOutOfRangeException">Either state is not a defined state.</exception>
    public static bool CanMove(StandingOrderState from, StandingOrderState to)
    {
        Check(to);
        if (IsFinal(from) || from == to)
        {
            return false;
        }

        return !(from == StandingOrderState.Paused && to == StandingOrderState.Completed);
    }

    private static StandingOrderState Check(StandingOrderState state) =>
        state is >= StandingOrderState.Active and <= StandingOrderState.Cancelled
            ? state
            : throw new ArgumentOutOfRangeException(nameof(state), state, "Not a standing-order state.");
}
