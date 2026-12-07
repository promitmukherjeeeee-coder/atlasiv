using System;
using System.Linq;

namespace Atlasiv.Core.Replay;

/// <summary>
/// The execution configuration recorded in the campaign manifest (spec section 11): the settings
/// of the run that are not game content. The number of worker threads is not one of them: it must
/// never change a result (hard rule 1), so a replay on any number of workers must be accepted.
/// </summary>
/// <param name="SubstepBudget">The substep budget (spec section 10, clarification 13).</param>
public sealed record ExecutionConfiguration(int SubstepBudget);

/// <summary>
/// The campaign manifest (spec section 11; ADR-039): the core build identifier, ruleset and schema
/// versions, active first-party expansions in load order, content hashes, execution configuration,
/// world seed and initial-conditions hash. A run writes it at the head of its input log; a replay
/// requires an identical manifest.
/// </summary>
public sealed class CampaignManifest : ICanonicalForm
{
    internal CampaignManifest(CampaignIdentity identity, ExecutionConfiguration execution, ulong worldSeed, UInt128 initialConditionsHash)
    {
        Identity = identity;
        Execution = execution;
        WorldSeed = worldSeed;
        InitialConditionsHash = initialConditionsHash;
    }

    /// <summary>The build, versions, expansions and content hashes.</summary>
    public CampaignIdentity Identity { get; }

    /// <summary>The execution configuration.</summary>
    public ExecutionConfiguration Execution { get; }

    /// <summary>The world seed.</summary>
    public ulong WorldSeed { get; }

    /// <summary>The state hash of the initial conditions: the run's state before turn 1.</summary>
    public UInt128 InitialConditionsHash { get; }

    /// <summary>The first field, in the order of <see cref="ManifestField"/>, in which <paramref name="other"/> differs from this manifest; null if they are identical.</summary>
    public ManifestField? FirstDifference(CampaignManifest other)
    {
        ArgumentNullException.ThrowIfNull(other);
        var (a, b) = (Identity, other.Identity);
        return !string.Equals(a.CoreBuild, b.CoreBuild, StringComparison.Ordinal) ? ManifestField.CoreBuild
            : !string.Equals(a.RulesetVersion, b.RulesetVersion, StringComparison.Ordinal) ? ManifestField.RulesetVersion
            : !string.Equals(a.SchemaVersion, b.SchemaVersion, StringComparison.Ordinal) ? ManifestField.SchemaVersion
            : !a.Expansions.SequenceEqual(b.Expansions) ? ManifestField.Expansions
            : !a.ContentHashes.SequenceEqual(b.ContentHashes) ? ManifestField.ContentHashes
            : Execution != other.Execution ? ManifestField.ExecutionConfiguration
            : WorldSeed != other.WorldSeed ? ManifestField.WorldSeed
            : InitialConditionsHash != other.InitialConditionsHash ? ManifestField.InitialConditions
            : null;
    }

    /// <summary>Writes every field in the order of <see cref="ManifestField"/>.</summary>
    public void WriteCanonical(CanonicalWriter writer)
    {
        ArgumentNullException.ThrowIfNull(writer);
        Identity.WriteCanonical(writer);
        writer.WriteInt32(Execution.SubstepBudget);
        writer.WriteUInt64(WorldSeed);
        writer.WriteUInt128(InitialConditionsHash);
    }
}

/// <summary>A field of the campaign manifest (spec section 11), in the order it is compared and written.</summary>
/// <remarks>There is no value 0, so a field that was never set is never mistaken for a real one.</remarks>
public enum ManifestField
{
    /// <summary>The core build identifier.</summary>
    CoreBuild = 1,

    /// <summary>The simulation ruleset version.</summary>
    RulesetVersion = 2,

    /// <summary>The schema version.</summary>
    SchemaVersion = 3,

    /// <summary>The active first-party expansions, with versions, in load order.</summary>
    Expansions = 4,

    /// <summary>The content hashes.</summary>
    ContentHashes = 5,

    /// <summary>The execution configuration.</summary>
    ExecutionConfiguration = 6,

    /// <summary>The world seed.</summary>
    WorldSeed = 7,

    /// <summary>The initial-conditions hash.</summary>
    InitialConditions = 8,
}

/// <summary>
/// A run was started from an input log whose campaign manifest differs from the run's own: a replay
/// requires an identical manifest (spec section 11).
/// </summary>
public sealed class CampaignManifestMismatchException : InvalidOperationException
{
    /// <summary>Creates the error with no message.</summary>
    public CampaignManifestMismatchException()
    {
    }

    /// <summary>Creates the error with a message.</summary>
    public CampaignManifestMismatchException(string message)
        : base(message)
    {
    }

    /// <summary>Creates the error with a message and the error that caused it.</summary>
    public CampaignManifestMismatchException(string message, Exception innerException)
        : base(message, innerException)
    {
    }

    /// <summary>Creates the error for a manifest that differs first in <paramref name="field"/>.</summary>
    public CampaignManifestMismatchException(ManifestField field, string message)
        : base(message)
    {
        Field = field;
    }

    /// <summary>The first field that differs; null if not given.</summary>
    public ManifestField? Field { get; }
}
