using System;
using System.Linq;
using System.Numerics;
using Atlasiv.Core.Numerics;
using FsCheck;
using FsCheck.Fluent;
using Xunit;

namespace Atlasiv.Core.Tests.Numerics;

/// <summary>
/// Parallel consistency (spec section 13; issue #13): integer reductions give identical results
/// with 1, 2 and 8 worker threads, including where a reduction overflows.
/// </summary>
public sealed class ParallelReductionTests
{
    private static readonly int[] WorkerCounts = [1, 2, 8];

    // Up to about five chunks, so the work really is split between workers.
    private static readonly Gen<long[]> Values =
        from count in Gen.Choose(0, (5 * ParallelReduction.ChunkSize) + 7)
        from values in Gen.ArrayOf(NumericGen.Raw(), count)
        select values;

    [Fact]
    public void A_sum_is_exact_and_the_same_with_1_2_and_8_workers() =>
        NumericGen.Check(Prop.ForAll(Arb.From(Values), values =>
        {
            var expected = values.Aggregate(BigInteger.Zero, (total, v) => total + v);
            return WorkerCounts.All(workers => (BigInteger)ParallelReduction.Sum(values, workers) == expected);
        }));

    [Fact]
    public void A_reduction_that_can_overflow_gives_the_same_value_or_the_same_overflow_with_1_2_and_8_workers() =>
        NumericGen.Check(Prop.ForAll(Arb.From(Values), values =>
        {
            // A 64-bit checked sum: whether it overflows depends on how the values are grouped,
            // so the grouping must not depend on the number of workers.
            var outcomes = WorkerCounts.Select(workers => Outcome(values, workers)).ToArray();
            return outcomes.All(o => o == outcomes[0]);
        }));

    [Fact]
    public void A_reduction_reports_the_first_chunks_error_whichever_thread_hit_it_first()
    {
        var values = new long[3 * ParallelReduction.ChunkSize];
        values[0] = long.MaxValue;
        values[1] = 1;                                                  // overflows in chunk 0
        values[(2 * ParallelReduction.ChunkSize) + 0] = long.MinValue;
        values[(2 * ParallelReduction.ChunkSize) + 1] = -1;             // and in chunk 2

        foreach (var workers in WorkerCounts)
        {
            var error = Assert.Throws<OverflowException>(() => CheckedSum(values, workers, tagChunks: true));
            Assert.Equal("chunk 0", error.Message);
        }
    }

    [Fact]
    public void An_empty_reduction_is_the_identity()
    {
        Assert.Equal(Int128.Zero, ParallelReduction.Sum(Array.Empty<long>(), 8));
        Assert.Equal(42L, ParallelReduction.Reduce(0, 2, 42L, (_, acc) => acc, (a, b) => a + b));
    }

    [Fact]
    public void Fewer_than_one_worker_is_refused()
    {
        Assert.Throws<ArgumentOutOfRangeException>(() => ParallelReduction.Sum(new long[] { 1 }, 0));
    }

    private static string Outcome(long[] values, int workers)
    {
        try
        {
            return CheckedSum(values, workers, tagChunks: false).ToString(System.Globalization.CultureInfo.InvariantCulture);
        }
        catch (OverflowException)
        {
            return "overflow";
        }
    }

    private static long CheckedSum(long[] values, int workers, bool tagChunks) =>
        ParallelReduction.Reduce(
            values.Length,
            workers,
            0L,
            (i, acc) =>
            {
                try
                {
                    return checked(acc + values[i]);
                }
                catch (OverflowException) when (tagChunks)
                {
                    throw new OverflowException("chunk " + (i / ParallelReduction.ChunkSize).ToString(System.Globalization.CultureInfo.InvariantCulture));
                }
            },
            (a, b) => checked(a + b));
}
