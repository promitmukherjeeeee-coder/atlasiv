using System;
using System.Collections.Generic;
using System.Linq;
using Atlasiv.Core.Events;

namespace Atlasiv.Core.Orders;

/// <summary>
/// The player's Advance Until filter: which <see cref="StopCategory"/> kinds of event stop it
/// (Pass 1 spec section 7). It starts from <see cref="Default"/> and can be customised by adding
/// or removing categories. It has no say over consistency checks, which always run (see
/// <see cref="AdvanceUntil"/>).
/// </summary>
/// <remarks>Immutable: <see cref="With"/> and <see cref="Without"/> return a new filter.</remarks>
public sealed class AdvanceUntilFilter : IEquatable<AdvanceUntilFilter>
{
    /// <summary>
    /// The default stop list: the eleven categories of spec section 7, and the renewal prompt
    /// (owner ruling J7-Q3). Era transitions are not on it (spec clarification 10).
    /// </summary>
    public static readonly AdvanceUntilFilter Default = new(
    [
        StopCategory.WarDeclarationOrIncursion,
        StopCategory.SuccessionCrisis,
        StopCategory.FirstContact,
        StopCategory.MajorDisaster,
        StopCategory.FamineThreshold,
        StopCategory.HostilePlot,
        StopCategory.TreatyNeedingAction,
        StopCategory.StandingOrderFailure,
        StopCategory.ProjectMilestone,
        StopCategory.MajorDiscovery,
        StopCategory.ImminentRebellionOrConstitutionalCrisis,
        StopCategory.StandingOrderRenewal,
    ]);

    /// <summary>A filter that stops on no category.</summary>
    public static readonly AdvanceUntilFilter None = new([]);

    // Ascending, no repeats.
    private readonly StopCategory[] _categories;

    private AdvanceUntilFilter(IEnumerable<StopCategory> categories) =>
        _categories = categories.Distinct().Order().ToArray();

    /// <summary>The categories that stop Advance Until, in ascending order.</summary>
    public IReadOnlyList<StopCategory> Categories => _categories;

    /// <summary>Whether an event of <paramref name="category"/> stops Advance Until.</summary>
    public bool StopsOn(StopCategory category) => Array.BinarySearch(_categories, Check(category)) >= 0;

    /// <summary>This filter, also stopping on <paramref name="category"/>.</summary>
    /// <exception cref="ArgumentOutOfRangeException"><paramref name="category"/> is not a defined category.</exception>
    public AdvanceUntilFilter With(StopCategory category) =>
        StopsOn(category) ? this : new AdvanceUntilFilter(_categories.Append(category));

    /// <summary>This filter, no longer stopping on <paramref name="category"/>.</summary>
    /// <exception cref="ArgumentOutOfRangeException"><paramref name="category"/> is not a defined category.</exception>
    public AdvanceUntilFilter Without(StopCategory category) =>
        StopsOn(category) ? new AdvanceUntilFilter(_categories.Where(c => c != category)) : this;

    /// <inheritdoc/>
    public bool Equals(AdvanceUntilFilter? other) => other is not null && _categories.AsSpan().SequenceEqual(other._categories);

    /// <inheritdoc/>
    public override bool Equals(object? obj) => Equals(obj as AdvanceUntilFilter);

    /// <inheritdoc/>
    public override int GetHashCode()
    {
        var hash = 0;
        foreach (var category in _categories)
        {
            hash = unchecked((hash * 31) + (int)category);
        }

        return hash;
    }

    private static StopCategory Check(StopCategory category) =>
        category is >= StopCategory.WarDeclarationOrIncursion and <= StopCategory.EraTransition
            ? category
            : throw new ArgumentOutOfRangeException(nameof(category), category, "Not a stop category.");
}
