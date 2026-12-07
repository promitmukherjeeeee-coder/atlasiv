using System;
using System.Collections.Generic;
using Atlasiv.Core.Replay;
using Atlasiv.Core.Scheduling;
using Atlasiv.Core.Tests.Scheduling;
using Atlasiv.Core.Time;
using Xunit;

namespace Atlasiv.Core.Tests.Replay;

/// <summary>
/// The campaign manifest (spec section 11; ADR-039): every run records it at the head of its input
/// log, and a replay from that log refuses a run whose manifest differs in any field.
/// </summary>
public sealed class CampaignManifestTests
{
    private static readonly CampaignIdentity Identity = new(
        "ruleset 1",
        "schema 1",
        [new ExpansionVersion("first", "1.0"), new ExpansionVersion("second", "2.1")],
        [new ContentHash("registry", "aa"), new ContentHash("creative", "bb")]);

    [Fact]
    public void A_new_run_writes_its_manifest_at_the_head_of_the_input_log()
    {
        var log = new InputLog();
        var run = Start(log);

        var manifest = Assert.IsType<CampaignManifest>(log.Manifest);
        Assert.Same(run.Manifest, manifest);
        Assert.Equal(Identity, manifest.Identity);
        Assert.Equal(CampaignIdentity.CurrentCoreBuild, manifest.Identity.CoreBuild);   // always the running build
        Assert.Equal(RunHarness.Seed, manifest.WorldSeed);
        Assert.Equal(new ExecutionConfiguration(SubstepBudget: 4), manifest.Execution);
        Assert.Equal(run.InitialStateHash, manifest.InitialConditionsHash);
    }

    [Fact]
    public void A_run_from_a_log_with_the_same_manifest_is_accepted()
    {
        var log = new InputLog();
        Start(log).RunTurns(1);

        var replay = Start(log);

        Assert.Null(replay.Manifest.FirstDifference(log.Manifest!));
    }

    public static TheoryData<ManifestField> Changes() =>
    [
        ManifestField.CoreBuild, ManifestField.RulesetVersion, ManifestField.SchemaVersion, ManifestField.Expansions,
        ManifestField.ContentHashes, ManifestField.ExecutionConfiguration, ManifestField.WorldSeed, ManifestField.InitialConditions,
    ];

    [Theory]
    [MemberData(nameof(Changes))]
    public void A_run_whose_manifest_differs_in_any_field_is_refused(ManifestField field)
    {
        var log = new InputLog();
        Start(log);

        var identity = field switch
        {
            ManifestField.CoreBuild => Identity with { CoreBuild = "another build" },   // stands for a replay on a different build
            ManifestField.RulesetVersion => Identity with { RulesetVersion = "ruleset 2" },
            ManifestField.SchemaVersion => Identity with { SchemaVersion = "schema 2" },
            ManifestField.Expansions => Identity with { Expansions = [Identity.Expansions[1], Identity.Expansions[0]] },  // load order
            ManifestField.ContentHashes => Identity with { ContentHashes = [new ContentHash("registry", "ab"), new ContentHash("creative", "bb")] },
            _ => Identity,
        };

        var error = Assert.Throws<CampaignManifestMismatchException>(() => Start(
            log,
            identity,
            seed: field == ManifestField.WorldSeed ? RunHarness.Seed + 1 : RunHarness.Seed,
            budget: field == ManifestField.ExecutionConfiguration ? 5 : 4,
            walkerStart: field == ManifestField.InitialConditions ? 1 : 0));

        Assert.Equal(field, error.Field);
    }

    [Fact]
    public void Content_hashes_are_compared_by_name_whatever_order_they_are_given_in()
    {
        var log = new InputLog();
        Start(log);

        var reordered = Identity with { ContentHashes = [Identity.ContentHashes[1], Identity.ContentHashes[0]] };

        Assert.Null(Start(log, reordered).Manifest.FirstDifference(log.Manifest!));
    }

    [Fact]
    public void Two_content_hashes_with_the_same_name_are_refused()
    {
        Assert.Throws<ArgumentException>(() => Identity with { ContentHashes = [new ContentHash("a", "1"), new ContentHash("a", "2")] });
    }

    [Fact]
    public void Two_expansions_with_the_same_id_are_refused()
    {
        Assert.Throws<ArgumentException>(() => Identity with { Expansions = [new ExpansionVersion("a", "1"), new ExpansionVersion("a", "2")] });
    }

    private static SimulationRun Start(
        InputLog log, CampaignIdentity? identity = null, ulong seed = RunHarness.Seed, int budget = 4, long walkerStart = 0) =>
        new(new SimulationSetup(
            seed,
            new ScriptedLeadingEdge(TurnStep.OneYear),
            ReferenceUndertaking.Uncalibrated,
            new List<ISimulationSystem> { new Walker(6, start: walkerStart) },
            log,
            identity ?? Identity,
            budget));
}
