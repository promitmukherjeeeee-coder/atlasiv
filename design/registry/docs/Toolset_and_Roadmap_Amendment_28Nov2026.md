# ATLASIV toolset, Pass 1 and roadmap amendment (28 Nov 2026)

This document records three changes:
- the commissioned toolset;
- the effect of the industrial completion and Phase 0 work on Pass 1 and the roadmap;
- the one-time Engineering Handover gate.

Proposed ADRs: ADR-085 (Phase 0 specification set), ADR-086 (TIDR compact authoring format) and ADR-087 (toolset). They become binding when the owner approves them; that approval is OD-21.

## 1. Toolset (replaces roadmap section "Toolset"; ADR-087)

### Tier 1: install and configure first (needed for Job 7)

**Claude Code**
- Desktop app or VS Code extension.
- Reads `CLAUDE.md` and `.claude/skills/`.
- Check: `claude --version`.

**VS Code**
- Extensions: C# Dev Kit and C#.
- Check: `code --version`.

**.NET SDK**
- Version 8 LTS or newer. The project targets `net8.0` because Godot 4.7 runs on .NET 8.
- Checks: `dotnet --list-sdks` and `dotnet build`.

**Godot 4 .NET**
- The 4.7.x stable .NET build, with **Godot Export Templates** of the same version.
- Set the environment variables `GODOT_BIN` and `GODOT_PATH` to the editor executable.
- Check: `godot --version`.

**Git and GitHub**
- Git, the GitHub CLI and a GitHub repository with Actions enabled.
- Checks: `git --version` and `gh auth status`.

**Godot MCP** (`@coding-solo/godot-mcp`)
- Register it: `claude mcp add godot -- npx @coding-solo/godot-mcp`. Alternatively, the repository `.mcp.json` registers it.
- It needs Node.js.
- Check: `claude mcp list`.

**Matt Pocock Skills**
- Install: `claude plugins install mattpocock-skills`.
- Check: `/plugin` list.

**Godot Expert Skills**
- Repository: `edemaistre/godot-expert-skills` (v0.1, targets Godot 4.7.2).
- Install: `npx skills add edemaistre/godot-expert-skills`.
- Its guidance targets GDScript. ATLASIV client code is C#, so `atlasiv-godot-client` takes precedence.

**EL4CTEO Godot Agent Skills**
- Not located by web search on 28 Nov 2026 (OPEN-08).
- The owner supplies the repository URL; it is then installed into `.claude/skills/`.

**ATLASIV custom skills (9; atlasiv-cartography added 30 Nov 2026)**
- They are in `.claude/skills/`:
  - `atlasiv-pass-job`
  - `atlasiv-determinism`
  - `atlasiv-fixed-point`
  - `atlasiv-ownership`
  - `atlasiv-tests`
  - `atlasiv-registry`
  - `atlasiv-godot-client`
  - `atlasiv-assets`
  - `atlasiv-cartography`
- Check: they appear in the Claude Code skill list.

**Python 3.12 + PyYAML**
- Used by the registry and specification validators.
- Check: `python -c "import yaml"`.

### Tier 2: graphics and geography (needed from Pass 2 geometry and Pass 10; not needed for Job 7)

- **QGIS** and **GDAL**: geometry inspection and scripted conversion. Record provenance and licence for every dataset.
- **Inkscape**: vector icons and UI.
- **ImageMagick**: batch raster conversion.
- **Blender**: headless asset scripts. **Blender MCP** is optional and only for exploration.
- **Krita or GIMP**: painting.
- **Audacity**: audio.

The skill `atlasiv-assets` gives the pipeline rules.

### Tier 3: testing and production

- **The project's existing test framework.** It is kept unchanged from J1 to J6.
- **FsCheck**: property tests (Pass 1 section 13).
- **BenchmarkDotNet**: the performance baseline (Pass 1 section 13).
- **GdUnit4Net** (`gdUnit4.api` + `gdUnit4.test.adapter`): for **Godot client tests only**. It is first used in Prototype P2 and Pass 10, and it needs `GODOT_BIN`.
- **GitHub Actions**: `.github/workflows/atlasiv-verify.yml` has three jobs:
  - registry and specification validators;
  - engine build and test on Windows, Linux, macOS (ARM) and Linux ARM;
  - a cross-platform replay-hash comparison.
- **Godot Export Templates**: same version as the editor.
- **Project verification scripts**:
  - `scripts/verify_environment.(sh|ps1)` (toolset check);
  - `scripts/verify_all.(sh|ps1)` (all reproducible checks);
  - `design/registry/tools/handover_gate.py`.

## 2. Effect on Pass 1

| Pass 1 item | Change |
|---|---|
| Section 7 Orders and Advance Until hooks, **J7 standing-order expiry** | The field is now specified in detail (Phase 0 `ENT-STANDING_ORDER`):<br>• `expiry` is an optional clock timestamp. Absent means no expiry. It must be later than `issued`.<br>• `expiry_policy` is one of `expire`, `renew_prompt` or `fallback_order`.<br>• `state` gains `expired`. |
| J7 invariants and tests | INV-TIME-03: an order past its expiry never commits. Expiry is processed by PROC-ORDER-EXPIRY at phase P3, emitting EV-ORDER-ENDED.<br>Revising or cancelling an order references the current pending state.<br>Required tests: expiry exactly at a phase boundary; an expired order is not executed; the policy outcome for each of the three values; save/load or replay across expiry; equal hashes for 1-year and 50-year steps whose boundaries straddle the expiry. |
| Sections 12 and 13 toolset | GdUnit4Net is added for client tests only. The core stays Godot-free. GitHub Actions gains the Linux ARM runner and the registry job. |
| Other Pass 1 modules and jobs | **No change.** Time, Numerics, Random, Events, Scheduling, Replay and Test systems are as specified. |

**Jobs affected.** Only **J7** gains content, and only detail: its scope is unchanged. Jobs J1 to J6 are not affected, except possibly the CI configuration of whichever job created the GitHub Actions workflow. If it already has a matrix, keep it and drop the duplicate `engine` job from `atlasiv-verify.yml`. Later jobs (J8 onward) are unchanged. They should use `atlasiv-determinism`, `atlasiv-fixed-point` and `atlasiv-tests`.

## 3. Effect on the roadmap

- **No new pass, no renumbering.** The industrial completion was a content commission before Phase 0. The Phase 0 specifications are engineering documents B and D. They are produced early, and they feed:
  - Pass 2 (state store, identities, snapshot and save);
  - Pass 2b (dependency layer and the 419 field-level owner review);
  - Pass 3 (conservation and solver contracts);
  - Gate 1 (VS-A skeleton fixture).
- **Gate 2 and later** are unchanged. Every deferred contract and command names its closure pass.
- **Engine implementation of TIDR and industry** belongs to Gate 1 (one dummy system), then Pass 3 (production solver contracts), then Pass 4 and 7d (implementation). It was **not** done now, which is correct.
- **The 419 owner assignments** stay rule-based until Pass 2b, which consumes `build/traceability.csv` (284 owner-linked mechanics) and the Phase 0 field-owner tables.

## 4. Engineering Handover and Production Readiness Gate (one time)

Run `python3 design/registry/tools/handover_gate.py`. Results in this workspace on 28 Nov 2026:

| # | Check | Status |
|---:|---|---|
| 1 | canonical documents and registries in durable files | pass (20/20). Version control starts when the owner commits them |
| 2 | latest version of every specification identifiable | pass (`build/version_manifest.json`, 88 files hashed) |
| 3 | every mechanic has structural representation and traceability | pass (489; 193 entity-linked, 284 owner-linked, 12 engine or static, 0 unlinked) |
| 4 | validators executable and reproducible | pass (two runs give identical hashes) |
| 5 | outstanding decisions individually recorded with responsible pass | pass (19 records in `registries/outstanding.yaml`) |
| 6 | no unresolved contradiction blocks the first milestone | pass (no blockers; J7 fields specified) |
| 7 | development environment installed, configured and tested | pass **in this workspace only** (.NET 8.0.134; C# reference built and run). The owner machine is verified by `scripts/verify_environment` |
| 8 | Claude Code can read, modify, compile, execute and test the project | **owner-side**. Verified by step 1 of the Job 7 Claude Code session |

**The gate is satisfied for all automatable items.** Items 7 and 8 complete on the owner machine, at the start of Job 7.
