using System;
using System.Collections.Generic;
using System.Linq;
using Atlasiv.Core.Orders;
using Atlasiv.Core.Time;
using FsCheck;
using FsCheck.Fluent;
using Xunit;
using static Atlasiv.Core.Tests.Orders.OrderHarness;

namespace Atlasiv.Core.Tests.Orders;

/// <summary>
/// Properties of the standing-order book over random histories (Pass 1 spec section 7): committed
/// costs are never refunded, a final state is never left, every change follows the state machine,
/// and no irreversible step is applied while the order's authority does not hold.
/// </summary>
public sealed class StandingOrderPropertyTests
{
    private sealed record PhaseScript(int Fulfilment, int Cost, bool Irreversible, bool AuthorityHeld, bool Suspended, bool Cancel);

    [Fact]
    public void Over_any_history_costs_are_never_refunded_final_states_stick_and_no_irreversible_step_lacks_authority()
    {
        var script =
            from policy in Gen.Elements(PauseOnAll, FailOnAll, new ExceptionPolicy(BlockResponse.Pause, BlockResponse.Fail, BlockResponse.Pause))
            from cap in Gen.Elements<long?>(null, 150, 400)
            from phases in Gen.ListOf(
                from fulfilment in Gen.Choose(1, 4)
                from cost in Gen.Choose(0, 100)
                from irreversible in Gen.Elements(true, false)
                from held in Gen.Frequency((3, Gen.Constant(true)), (1, Gen.Constant(false)))
                from suspended in Gen.Frequency((4, Gen.Constant(false)), (1, Gen.Constant(true)))
                from cancel in Gen.Frequency((15, Gen.Constant(false)), (1, Gen.Constant(true)))
                select new PhaseScript(fulfilment, cost, irreversible, held, suspended, cancel),
                24)
            select (Policy: policy, Cap: cap, Phases: phases.ToArray());

        Check.One(Config.QuickThrowOnFailure.WithMaxTest(300), Prop.ForAll(script.ToArbitrary(), s =>
        {
            var authority = Authority.Granted();
            var suspension = new Switch();
            var executor = new AuthorityWatchingExecutor(authority);
            var book = new StandingOrderBook(executor);
            book.Issue(Issuer, Terms(1, authority: authority, exceptions: s.Policy, limits: new OrderLimits(s.Cap), suspension: [suspension]), Date(-9999, 1, 1));

            Int128 lastCost = 0;
            (StandingOrderState State, Instant? EndedAt, Int128 Cost)? final = null;
            var phase = Quarter(-9999, 1);
            foreach (var p in s.Phases)
            {
                executor.Next = new OrderStep((Fulfilment)p.Fulfilment, p.Cost, p.Irreversible);
                authority.Held = p.AuthorityHeld;
                suspension.On = p.Suspended;
                if (p.Cancel)
                {
                    book.Cancel(Issuer, 1, phase.Start);
                }

                book.Commit(phase);
                var order = book.Find(1)!;

                Assert.True(order.CommittedCost >= lastCost, "A committed cost was refunded.");
                lastCost = order.CommittedCost;
                if (final is { } f)
                {
                    Assert.Equal(f, (order.State, order.EndedAt, order.CommittedCost));
                }
                else if (StandingOrderStateMachine.IsFinal(order.State))
                {
                    final = (order.State, order.EndedAt, order.CommittedCost);
                }

                phase = new TimeInterval(phase.End, phase.End.AddSeconds(phase.Seconds));
            }

            Assert.True(s.Cap is not { } cap || lastCost <= cap, "The spending cap was passed.");
            Assert.DoesNotContain(executor.Applied, a => a.Irreversible && !a.AuthorityHeld);
            Assert.All(book.History.Where(t => t.From is { } from && from != t.To), t => Assert.True(StandingOrderStateMachine.CanMove(t.From!.Value, t.To)));
        }));
    }

    private sealed class AuthorityWatchingExecutor(Authority authority) : IStandingOrderExecutor
    {
        public OrderStep Next { get; set; } = new(Fulfilment.Full, 0, irreversible: false);

        public List<(bool Irreversible, bool AuthorityHeld)> Applied { get; } = [];

        public OrderStep Plan(StandingOrder order, TimeInterval phase) => Next;

        public void Apply(StandingOrder order, OrderStep planned, TimeInterval phase) => Applied.Add((planned.Irreversible, authority.Held));
    }
}
