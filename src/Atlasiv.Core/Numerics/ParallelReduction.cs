using System;
using System.Runtime.ExceptionServices;
using System.Threading.Tasks;

namespace Atlasiv.Core.Numerics;

/// <summary>
/// Integer reductions that may run on several worker threads and give identical results whatever
/// the number of workers (hard rule 1; spec section 13, parallel consistency).
/// </summary>
/// <remarks>
/// <para>
/// The items are cut into fixed chunks of <see cref="ChunkSize"/> consecutive items. The cut
/// depends only on the number of items, never on the number of workers. Each chunk is folded on
/// its own, from the identity and in index order, into its own slot. The chunks' results are then
/// combined on one thread in chunk order. So the grouping, and with it any overflow, is the same
/// for 1, 2 or 8 workers; only which thread folds which chunk changes.
/// </para>
/// <para>
/// If chunks throw, the error of the lowest chunk throws, whichever thread hit its error first.
/// The fold and the combine must be pure functions of their arguments.
/// </para>
/// </remarks>
public static class ParallelReduction
{
    /// <summary>
    /// The number of items in each chunk. Fixed: it decides how partial results are grouped, so
    /// changing it could change where a reduction overflows. It is not a game value.
    /// </summary>
    public const int ChunkSize = 1024;

    /// <summary>The exact 128-bit sum of <paramref name="values"/> (spec clarification 14), on up to <paramref name="workers"/> threads.</summary>
    /// <exception cref="ArgumentOutOfRangeException"><paramref name="workers"/> is below 1.</exception>
    /// <exception cref="SimulationOverflowException">The sum leaves the 128-bit range.</exception>
    public static Int128 Sum(ReadOnlyMemory<long> values, int workers) =>
        Reduce(
            values.Length,
            workers,
            Accumulator.Zero,
            (i, total) => total.Add(values.Span[i]),
            static (a, b) => a.Add(b)).Total;

    /// <summary>
    /// Reduces the items 0 to <paramref name="count"/> − 1 on up to <paramref name="workers"/>
    /// threads: each chunk folds its items with <paramref name="accumulate"/>, starting from
    /// <paramref name="identity"/>, and the chunks' results are combined in chunk order with
    /// <paramref name="combine"/>, starting from <paramref name="identity"/>.
    /// </summary>
    /// <typeparam name="TAccumulate">The partial result: an integer type, never floating point (hard rule 2).</typeparam>
    /// <exception cref="ArgumentOutOfRangeException"><paramref name="count"/> is negative or <paramref name="workers"/> is below 1.</exception>
    public static TAccumulate Reduce<TAccumulate>(
        int count,
        int workers,
        TAccumulate identity,
        Func<int, TAccumulate, TAccumulate> accumulate,
        Func<TAccumulate, TAccumulate, TAccumulate> combine)
    {
        ArgumentOutOfRangeException.ThrowIfNegative(count);
        ArgumentOutOfRangeException.ThrowIfLessThan(workers, 1);
        ArgumentNullException.ThrowIfNull(accumulate);
        ArgumentNullException.ThrowIfNull(combine);

        var chunks = (count + ChunkSize - 1) / ChunkSize;
        var partials = new TAccumulate[chunks];
        var errors = new ExceptionDispatchInfo?[chunks];
        Parallel.For(0, chunks, new ParallelOptions { MaxDegreeOfParallelism = workers }, chunk =>
        {
            try
            {
                var end = int.Min(count, (chunk + 1) * ChunkSize);
                var acc = identity;
                for (var i = chunk * ChunkSize; i < end; i++)
                {
                    acc = accumulate(i, acc);
                }

                partials[chunk] = acc;
            }
#pragma warning disable CA1031 // Every error is kept and the lowest chunk's is rethrown below.
            catch (Exception error)
#pragma warning restore CA1031
            {
                errors[chunk] = ExceptionDispatchInfo.Capture(error);
            }
        });

        var result = identity;
        for (var chunk = 0; chunk < chunks; chunk++)
        {
            errors[chunk]?.Throw();
            result = combine(result, partials[chunk]);
        }

        return result;
    }
}
