using System;
using System.Collections.Generic;
using System.Linq;
using System.Reflection;

namespace Atlasiv.Core.Replay;

/// <summary>A first-party expansion and its exact version (spec section 11). There are no third-party mods (hard rule 7).</summary>
/// <param name="Id">The expansion's identifier.</param>
/// <param name="Version">Its exact version.</param>
public sealed record ExpansionVersion(string Id, string Version);

/// <summary>The hash of one body of content (for example the TIDR registry bundle; ADR-077).</summary>
/// <param name="Name">What the content is; unique within a manifest.</param>
/// <param name="Hash">Its hash, as its producer writes it (for example SHA-256 in hexadecimal).</param>
public sealed record ContentHash(string Name, string Hash);

/// <summary>
/// The parts of the campaign manifest that describe the build and the content (spec section 11;
/// ADR-039): the core build identifier, which is always the running build's, and the ruleset and
/// schema versions, the active first-party expansions in load order and the content hashes, which
/// the caller supplies. The run adds the rest (<see cref="CampaignManifest"/>).
/// </summary>
/// <remarks>
/// <para>
/// Expansions keep the order given, because load order matters; no two may share an ID. Content
/// hashes are kept in ascending ordinal order of name, so the order they are given in does not
/// matter; no two may share a name.
/// </para>
/// <para>Two identities are equal when every field is, lists included.</para>
/// </remarks>
public sealed record CampaignIdentity
{
    private readonly string _coreBuild = string.Empty;
    private readonly string _rulesetVersion = string.Empty;
    private readonly string _schemaVersion = string.Empty;
    private readonly IReadOnlyList<ExpansionVersion> _expansions = [];
    private readonly IReadOnlyList<ContentHash> _contentHashes = [];

    /// <summary>Creates an identity for the running build (<see cref="CurrentCoreBuild"/>).</summary>
    /// <exception cref="ArgumentException">Two expansions share an ID, or two content hashes share a name.</exception>
    public CampaignIdentity(
        string rulesetVersion,
        string schemaVersion,
        IReadOnlyList<ExpansionVersion> expansions,
        IReadOnlyList<ContentHash> contentHashes)
    {
        CoreBuild = CurrentCoreBuild;
        RulesetVersion = rulesetVersion;
        SchemaVersion = schemaVersion;
        Expansions = expansions;
        ContentHashes = contentHashes;
    }

    /// <summary>
    /// The core build identifier of the running library: its informational version, which the .NET
    /// SDK stamps with the commit it was built from, so builds from different commits differ. A
    /// build with uncommitted changes is not told apart from its commit (ENG-017).
    /// </summary>
    public static string CurrentCoreBuild { get; } =
        typeof(CampaignIdentity).Assembly.GetCustomAttribute<AssemblyInformationalVersionAttribute>()?.InformationalVersion
        ?? throw new InvalidOperationException("The core library has no informational version.");

    /// <summary>
    /// The core build identifier: always <see cref="CurrentCoreBuild"/>, so a replay on another build is
    /// refused. Only tests set another, to stand for a different build.
    /// </summary>
    public string CoreBuild { get => _coreBuild; internal init => _coreBuild = value ?? throw new ArgumentNullException(nameof(value)); }

    /// <summary>The simulation ruleset version.</summary>
    public string RulesetVersion { get => _rulesetVersion; init => _rulesetVersion = value ?? throw new ArgumentNullException(nameof(value)); }

    /// <summary>The schema version.</summary>
    public string SchemaVersion { get => _schemaVersion; init => _schemaVersion = value ?? throw new ArgumentNullException(nameof(value)); }

    /// <summary>The active first-party expansions with their exact versions, in load order.</summary>
    /// <exception cref="ArgumentException">Two share an ID.</exception>
    public IReadOnlyList<ExpansionVersion> Expansions
    {
        get => _expansions;
        init
        {
            ArgumentNullException.ThrowIfNull(value);
            var copy = value.ToArray();
            if (copy.Select(e => e.Id).Distinct(StringComparer.Ordinal).Count() != copy.Length)
            {
                throw new ArgumentException("Two expansions share an ID.", nameof(value));
            }

            _expansions = copy;
        }
    }

    /// <summary>The content hashes, in ascending ordinal order of name.</summary>
    /// <exception cref="ArgumentException">Two share a name.</exception>
    public IReadOnlyList<ContentHash> ContentHashes
    {
        get => _contentHashes;
        init
        {
            ArgumentNullException.ThrowIfNull(value);
            var sorted = value.OrderBy(h => h.Name, StringComparer.Ordinal).ToArray();
            for (var i = 1; i < sorted.Length; i++)
            {
                if (string.Equals(sorted[i].Name, sorted[i - 1].Name, StringComparison.Ordinal))
                {
                    throw new ArgumentException("Two content hashes share the name \"" + sorted[i].Name + "\".", nameof(value));
                }
            }

            _contentHashes = sorted;
        }
    }

    /// <inheritdoc/>
    public bool Equals(CampaignIdentity? other) =>
        other is not null
        && string.Equals(CoreBuild, other.CoreBuild, StringComparison.Ordinal)
        && string.Equals(RulesetVersion, other.RulesetVersion, StringComparison.Ordinal)
        && string.Equals(SchemaVersion, other.SchemaVersion, StringComparison.Ordinal)
        && Expansions.SequenceEqual(other.Expansions)
        && ContentHashes.SequenceEqual(other.ContentHashes);

    /// <inheritdoc/>
    public override int GetHashCode() => HashCode.Combine(
        StringComparer.Ordinal.GetHashCode(CoreBuild),
        StringComparer.Ordinal.GetHashCode(RulesetVersion),
        StringComparer.Ordinal.GetHashCode(SchemaVersion),
        Expansions.Count,
        ContentHashes.Count);

    internal void WriteCanonical(CanonicalWriter writer)
    {
        writer.WriteString(CoreBuild);
        writer.WriteString(RulesetVersion);
        writer.WriteString(SchemaVersion);
        writer.WriteCount(Expansions.Count);
        foreach (var expansion in Expansions)
        {
            writer.WriteString(expansion.Id);
            writer.WriteString(expansion.Version);
        }

        writer.WriteCount(ContentHashes.Count);
        foreach (var hash in ContentHashes)
        {
            writer.WriteString(hash.Name);
            writer.WriteString(hash.Hash);
        }
    }
}
