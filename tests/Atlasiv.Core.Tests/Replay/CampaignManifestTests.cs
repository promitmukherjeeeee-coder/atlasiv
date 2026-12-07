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
        "core 1.0+abc",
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

    public static TheoryData<string> Changes() =>
    [
        "core build", "ruleset version", "schema version", "expansions", "content hashes",
        "execution configuration", "world seed", "initial conditions",
    ];

    [Theory]
    [MemberData(nameof(Changes))]
    public void A_run_whose_manifest_differs_in_any_field_is_refused(string field)
    {
        var log = new InputLog();
        Start(log);

        var identity = field switch
        {
            "core build" => Identity with { CoreBuild = "core 1.0+def" },
            "ruleset version" => Identity with { RulesetVersion = "ruleset 2" },
            "schema version" => Identity with { SchemaVersion = "schema 2" },
            "expansions" => Identity with { Expansions = [Identity.Expansions[1], Identity.Expansions[0]] },  // load order
            "content hashes" => Identity with { ContentHashes = [new ContentHash("registry", "ab"), new ContentHash("creative", "bb")] },
            _ => Identity,
        };

        var error = Assert.Throws<CampaignManifestMismatchException>(() => Start(
            log,
            identity,
            seed: field == "world seed" ? RunHarness.Seed + 1 : RunHarness.Seed,
            budget: field == "execution configuration" ? 5 : 4,
            walkerStart: field == "initial conditions" ? 1 : 0));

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
