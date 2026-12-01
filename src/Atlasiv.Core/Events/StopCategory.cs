namespace Atlasiv.Core.Events;

/// <summary>
/// The kinds of event Advance Until can stop on (Pass 1 spec section 7). The first eleven are the
/// spec's default stop list. <see cref="StandingOrderRenewal"/> also stops by default (owner
/// ruling J7-Q3, 1 Dec 2026). <see cref="EraTransition"/> does not, unless the player adds it
/// (spec clarification 10).
/// </summary>
/// <remarks>There is no value 0, so a category that was never set is never mistaken for a real one.</remarks>
public enum StopCategory
{
    /// <summary>War declaration or incursion.</summary>
    WarDeclarationOrIncursion = 1,

    /// <summary>Succession crisis.</summary>
    SuccessionCrisis = 2,

    /// <summary>First contact.</summary>
    FirstContact = 3,

    /// <summary>Major disaster.</summary>
    MajorDisaster = 4,

    /// <summary>Famine threshold.</summary>
    FamineThreshold = 5,

    /// <summary>Hostile plot.</summary>
    HostilePlot = 6,

    /// <summary>Treaty needing action.</summary>
    TreatyNeedingAction = 7,

    /// <summary>Standing-order failure.</summary>
    StandingOrderFailure = 8,

    /// <summary>Project milestone.</summary>
    ProjectMilestone = 9,

    /// <summary>Major discovery.</summary>
    MajorDiscovery = 10,

    /// <summary>Imminent rebellion or constitutional crisis.</summary>
    ImminentRebellionOrConstitutionalCrisis = 11,

    /// <summary>A standing order reached its expiry and asks to be renewed or cancelled (owner ruling J7-Q3).</summary>
    StandingOrderRenewal = 12,

    /// <summary>A step switch is announced (an informational event; spec clarification 10).</summary>
    EraTransition = 13,
}

/// <summary>An event payload that may belong to one of the <see cref="Events.StopCategory"/> kinds Advance Until can stop on.</summary>
public interface IStopCategorised
{
    /// <summary>The event's stop category, or null if it has none.</summary>
    StopCategory? StopCategory { get; }
}
