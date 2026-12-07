using System;
using Atlasiv.Core.Replay;
using Atlasiv.Core.Time;

namespace Atlasiv.Core.Orders;

/// <summary>
/// One standing order as the book holds it (Phase 0 ENT-STANDING_ORDER, owner OS-TIME): its terms,
/// its state and reason, when it was issued and ended, what it has committed, and how long it has
/// spent carrying out its command. Only the <see cref="StandingOrderBook"/> changes it.
/// </summary>
public sealed class StandingOrder
{
    private long _activeSecondsBefore;
    private Instant _progressingSince;

    internal StandingOrder(StandingOrderTerms terms, Instant issuedAt, StandingOrderState state, OrderReason? reason)
    {
        Terms = terms;
        IssuedAt = issuedAt;
        State = state;
        Reason = reason;
        Started = terms.StartCondition is null;
        _progressingSince = issuedAt;
    }

    /// <summary>The order's ID.</summary>
    public ulong OrderId => Terms.OrderId;

    /// <summary>The order's current terms (a revision changes its command or expiry).</summary>
    public StandingOrderTerms Terms { get; internal set; }

    /// <summary>The order's state.</summary>
    public StandingOrderState State { get; private set; }

    /// <summary>Why it is paused or failed; null otherwise.</summary>
    public OrderReason? Reason { get; private set; }

    /// <summary>When it was issued.</summary>
    public Instant IssuedAt { get; }

    /// <summary>When it ended; null while it is live.</summary>
    public Instant? EndedAt { get; private set; }

    /// <summary>
    /// Everything it has committed, in base money units, summed in 128 bits (spec clarification
    /// 14). It only ever grows: a pause, failure,
    /// expiry or cancellation never refunds a committed cost (spec section 7).
    /// </summary>
    public Int128 CommittedCost { get; private set; }

    /// <summary>Whether its start condition has held (always true for an order without one).</summary>
    public bool Started { get; internal set; }

    /// <summary>Whether it is carrying out its command (active or partial), so its elapsed time counts.</summary>
    public bool IsProgressing => State is StandingOrderState.Active or StandingOrderState.Partial;

    /// <summary>Whether it reached its expiry under the renew-prompt policy and waits for the issuer to renew or cancel it.</summary>
    public bool IsAwaitingRenewal => Reason == OrderReason.AwaitingRenewal;

    /// <summary>The seconds it has spent active or partial up to <paramref name="at"/>.</summary>
    /// <exception cref="ArgumentOutOfRangeException"><paramref name="at"/> is before the order's last change.</exception>
    public long ActiveSecondsAt(Instant at)
    {
        if (!IsProgressing)
        {
            return _activeSecondsBefore;
        }

        if (at < _progressingSince)
        {
            throw new ArgumentOutOfRangeException(nameof(at), at, "The order's progress is known only from its last change, " + _progressingSince + ".");
        }

        return checked(_activeSecondsBefore + at.SecondsSince(_progressingSince));
    }

    /// <summary>The instant its required active time runs out if it keeps progressing; null when it is not progressing or has no set length.</summary>
    internal Instant? CompletionDue
    {
        get
        {
            if (!IsProgressing || Terms.Command.RequiredActiveSeconds is not { } required)
            {
                return null;
            }

            var remaining = checked(required - _activeSecondsBefore);
            return _progressingSince.AddSeconds(remaining > 0 ? remaining : 0);
        }
    }

    internal void Move(StandingOrderState to, OrderReason? reason, Instant at)
    {
        if (to != State)
        {
            if (!StandingOrderStateMachine.CanMove(State, to))
            {
                throw new InvalidOperationException("Standing order " + OrderId + " cannot move from " + State + " to " + to + ".");
            }

            if (IsProgressing)
            {
                _activeSecondsBefore = ActiveSecondsAt(at);
            }

            State = to;
            if (IsProgressing)
            {
                _progressingSince = at;
            }

            if (StandingOrderStateMachine.IsFinal(to))
            {
                EndedAt = at;
            }
        }

        Reason = reason;
    }

    // The whole order, for the state hash: terms, state, reason, times, committed cost and progress.
    internal void WriteState(CanonicalWriter writer)
    {
        Terms.WriteCanonical(writer);
        writer.WriteInt32((int)State);
        writer.WriteOptionalInt32((int?)Reason);
        writer.WriteInstant(IssuedAt);
        writer.WriteOptionalInstant(EndedAt);
        writer.WriteInt128(CommittedCost);
        writer.WriteBoolean(Started);
        writer.WriteInt64(_activeSecondsBefore);
        writer.WriteInstant(_progressingSince);
    }

    internal void AddCommitted(long cost) => CommittedCost = checked(CommittedCost + cost);
}
