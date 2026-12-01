using System;
using System.Collections.Generic;
using System.Linq;
using Atlasiv.Core.Orders;
using Xunit;

namespace Atlasiv.Core.Tests.Orders;

/// <summary>
/// The standing-order state machine (Pass 1 spec section 7; owner rulings J7-Q1 and J7-Q2 of
/// 1 Dec 2026): active, paused, partial, failed, completed, expired and cancelled. Failed,
/// completed, expired and cancelled are final.
/// </summary>
public sealed class StandingOrderStateMachineTests
{
    // The legal moves, written out by hand from the spec and the owner's rulings.
    private static readonly HashSet<(StandingOrderState From, StandingOrderState To)> Legal =
    [
        (StandingOrderState.Active, StandingOrderState.Paused),
        (StandingOrderState.Active, StandingOrderState.Partial),
        (StandingOrderState.Active, StandingOrderState.Failed),
        (StandingOrderState.Active, StandingOrderState.Completed),
        (StandingOrderState.Active, StandingOrderState.Expired),
        (StandingOrderState.Active, StandingOrderState.Cancelled),
        (StandingOrderState.Partial, StandingOrderState.Active),
        (StandingOrderState.Partial, StandingOrderState.Paused),
        (StandingOrderState.Partial, StandingOrderState.Failed),
        (StandingOrderState.Partial, StandingOrderState.Completed),
        (StandingOrderState.Partial, StandingOrderState.Expired),
        (StandingOrderState.Partial, StandingOrderState.Cancelled),
        (StandingOrderState.Paused, StandingOrderState.Active),
        (StandingOrderState.Paused, StandingOrderState.Partial),
        (StandingOrderState.Paused, StandingOrderState.Failed),
        (StandingOrderState.Paused, StandingOrderState.Expired),
        (StandingOrderState.Paused, StandingOrderState.Cancelled),
    ];

    public static TheoryData<StandingOrderState, StandingOrderState> AllPairs()
    {
        var data = new TheoryData<StandingOrderState, StandingOrderState>();
        foreach (var from in Enum.GetValues<StandingOrderState>())
        {
            foreach (var to in Enum.GetValues<StandingOrderState>())
            {
                data.Add(from, to);
            }
        }

        return data;
    }

    [Fact]
    public void There_are_exactly_the_seven_states_the_spec_and_the_owner_name()
    {
        Assert.Equal(
            ["Active", "Paused", "Partial", "Failed", "Completed", "Expired", "Cancelled"],
            Enum.GetNames<StandingOrderState>());
    }

    [Theory]
    [MemberData(nameof(AllPairs))]
    public void Only_the_listed_moves_are_legal(StandingOrderState from, StandingOrderState to)
    {
        Assert.Equal(Legal.Contains((from, to)), StandingOrderStateMachine.CanMove(from, to));
    }

    [Theory]
    [InlineData(StandingOrderState.Failed)]
    [InlineData(StandingOrderState.Completed)]
    [InlineData(StandingOrderState.Expired)]
    [InlineData(StandingOrderState.Cancelled)]
    public void Failed_completed_expired_and_cancelled_are_final(StandingOrderState state)
    {
        Assert.True(StandingOrderStateMachine.IsFinal(state));
        Assert.DoesNotContain(Enum.GetValues<StandingOrderState>(), to => StandingOrderStateMachine.CanMove(state, to));
    }

    [Theory]
    [InlineData(StandingOrderState.Active)]
    [InlineData(StandingOrderState.Paused)]
    [InlineData(StandingOrderState.Partial)]
    public void Active_paused_and_partial_are_live_and_can_always_be_cancelled_or_expire(StandingOrderState state)
    {
        Assert.False(StandingOrderStateMachine.IsFinal(state));
        Assert.True(StandingOrderStateMachine.CanMove(state, StandingOrderState.Cancelled));
        Assert.True(StandingOrderStateMachine.CanMove(state, StandingOrderState.Expired));
    }

    [Fact]
    public void A_paused_order_cannot_complete_without_first_running_again()
    {
        Assert.False(StandingOrderStateMachine.CanMove(StandingOrderState.Paused, StandingOrderState.Completed));
    }

    [Fact]
    public void An_undefined_state_is_refused()
    {
        Assert.Throws<ArgumentOutOfRangeException>(() => StandingOrderStateMachine.CanMove(0, StandingOrderState.Active));
        Assert.Throws<ArgumentOutOfRangeException>(() => StandingOrderStateMachine.IsFinal((StandingOrderState)99));
        Assert.Equal(7, Legal.Select(p => p.From).Concat(Legal.Select(p => p.To)).Distinct().Count());
    }
}
