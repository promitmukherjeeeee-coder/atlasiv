# ATLASIV: instructions for Claude Code

ATLASIV is a single-player grand-strategy simulation of real Earth from 10,000 BCE until the first faster-than-light test. The owner, Promit, is not a programmer: he reads your summaries and test results, not the code. Write every summary for him in plain language.

- **Core:** a headless C#/.NET simulation (no Godot dependency).
- **Client:** a Godot 4 .NET client (later passes).

## Sources of truth

- `docs/01` to `docs/07` are exports of the master design documents. They are read-only here. If code and docs disagree, the docs win. Report the disagreement; never change a doc to match the code.
- `docs/04_pass1_spec.md` is the confirmed spec for the current pass. `docs/06_computational_doctrine.md` is binding for all engineering.
- `design/docs/Pass1_Amendment_28Nov2026.md` amends `docs/04_pass1_spec.md` (J7 standing-order expiry detail and the test toolset). Read it with the spec; it is part of the source of truth for what it covers. It is the only file in `design/docs/` with this status: the rest of `design/docs/` is a second copy of the master documents, and `docs/` wins if they differ.
- `docs/PASS1_PLAN.md` is the job list. Work one job at a time, in order.
- `registry/` holds the draft machine-readable registries (interface, mechanics, ownership, dependencies). Do not edit them in Pass 1.
- `design/registry/` holds design data (TIDR registry, Phase 0 specifications). It is not compiled into the engine yet. Do not edit design data unless the job says so.

## Current pass: Pass 1, Time and Resolution

Jobs J1 to J6 are done. Job 7 is next.

In scope: clock and calendar, steps and phases, step transitions, the event queue, resolution order, standing-order and Advance Until hooks, fixed-point numerics, counter-based random streams, adaptive-integration hooks, the input log, the replay hash, tests and benchmarks.

Out of scope: the world state store and identifiers (Pass 2), ledgers and solvers (Pass 3), any real game system, and anything in Godot. Pass 1 code is a plain .NET library with no Godot dependency.

## Commands

- Engine: `dotnet build` and `dotnet test`. Benchmarks: `dotnet run -c Release --project bench/Atlasiv.Benchmarks`.
- Registry and specifications: `python3 design/registry/tools/build.py`, then `census.py`, `phase0_validate.py`, `negative_tests.py` and `reference_checks.py`.
- Everything at once: `scripts/verify_all.sh` (or `scripts/verify_all.ps1` on Windows).
- Cartography (design-side): `python3 design/cartography/tools/verify_package.py` and `python3 design/cartography/tools/projection_eval.py`.
- Creative content: `python3 design/creative/tools/check_creative.py design/creative design/registry`. After any registry change, regenerate the encyclopaedia with `design/creative/tools/build_encyclopaedia.py` (usage in `design/creative/README.md`).

## Hard rules

1. Determinism. The same campaign manifest and inputs give bit-identical state on every machine. Parallelism, logging, UI, the player's view and which country the player controls never change computational detail or results.
   - The canonical hash must match on Windows, Linux and macOS (x64 and ARM) and with 1, 2 or 8 worker threads.
   - No wall-clock time and no unordered parallel reduction.
2. Numerics (ADR-004). No `float` or `double` in authoritative state or its update rules. Every quantity declares its unit and scale (and its rounding) in the data schema; there is no single format for everything.
   - Counts, money and mass use 64-bit integer base units.
   - Rates, probabilities and other dimensionless values use scaled fixed point, with Q32.32 as the default format.
   - Multiplication and division use `Int128` intermediates with checked overflow. Overflow is an error, never a silent wrap.
3. Randomness (ADR-006). No `System.Random`. All randomness comes from the counter-based generator keyed by (seed, turn, phase, system, entity, draw index). Previews, rejected orders and rendering never draw from authoritative streams.
4. No library math functions (`Math.Exp`, `Math.Log` and so on) in authoritative code. Use the integer or table-based versions with test vectors.
5. Iterate entities in ascending stable-ID order. Never depend on dictionary, hash-set or thread order.
6. Dates display as BCE and CE, with no year zero. Internal years are astronomical (1 BCE = 0).
7. No modding, plugin or extension API. Only the source code is published.
8. Never invent a value the spec leaves open (tolerances, thresholds, reference undertaking). Use a named placeholder constant, mark it `// CALIBRATE`, and list it in your summary.
9. Simulate the maximum meaningful complexity with the minimum necessary computation: run systems only when due, and never add per-second ticking.
10. Time. Keep the confirmed phase and turn-end order and the event ordering key (timestamp, stage, priority, stable id). Never add a second scheduler.
11. Ownership (ADR-038 and ADR-084). There are 29 owner systems, and every mutable field has exactly one owner.
    - Writes go through the owner. Cross-owner changes use the transaction protocol in `design/registry/specs/phase0/commands.yaml`.
    - Do not invent new owners.
12. Tests. Use the project's existing test framework, FsCheck for properties and BenchmarkDotNet for performance. Never report a test as passing unless it ran. Godot client tests (later passes) use GdUnit4Net.
13. Scope. Implement only the job asked for.
14. Content safety. Hazardous domains stay at a strategic, abstract level: weapons, pathogens, nuclear processing and cyber. FTL is fictional.
15. **Cartography.** Do no map, projection or Godot client work unless the job names a cartography gate (G1-b in Pass 2, G2 at Prototype P2, G4 and G5 in Pass 10). Never take geography from concept art or screenshots. ADR-050 is 12:7, with ALPMP re-derived for 12:7 in Pass 2 (OD-22, decided 30 Nov 2026).
16. **Creative content.** Use `design/creative/` when a job needs names, culture or religion data, personas, great works, event text, dilemmas, story arcs or encyclopaedia text. Story types and arcs never create simulation events. Dilemma options issue existing commands only. Follow the respect policy in Creative 02 section 6. Use British spelling. Play never requires a language model.

## Working method for each job

1. Create a branch named `pass1/jN-short-name`.
2. Read the spec sections listed for the job in `docs/PASS1_PLAN.md`, and any amendment in `design/docs/Pass1_Amendment_28Nov2026.md`.
3. Read the relevant Phase 0 records under `design/registry/specs/phase0/`. For J7 these are:
   - `ENT-STANDING_ORDER`;
   - `CMD-ORDER-ISSUE`, `CMD-ORDER-REVISE` and `CMD-ORDER-CANCEL`;
   - `PROC-ORDER-EXPIRY`;
   - `INV-TIME-03`.
4. Plan the change in a few lines. Write the tests first, then the code. Keep each change small.
5. Run `dotnet build` and `dotnet test` locally until they are green.
6. Run `scripts/verify_all`. Report the commands and their actual results.
7. Commit, push and open a pull request. Wait for CI on all runners.
8. Add any engineering decision you made (with alternatives and reason) to `docs/decisions-log.md`.
9. Finish with a summary for the owner: what was built, what the tests prove, the CI result, decisions taken, placeholders left, and what the next job is. Do not merge; the owner merges.

If something in the spec is ambiguous or contradictory, stop and ask the owner rather than guessing. Then record the question and the owner's answer, or that it is still open, in `design/registry/registries/outstanding.yaml`. This file is the one exception to "do not edit design data".

## Layout

Keep the existing structure and naming of `src/`, `tests/`, `bench/` and the solution files.

```
src/Atlasiv.Core/          simulation library (no Godot)
tests/Atlasiv.Core.Tests/  xUnit and FsCheck tests
bench/Atlasiv.Benchmarks/  BenchmarkDotNet
docs/                      design docs (read-only), plan, decisions log, reports
registry/                  draft registries (not used until Pass 2)
design/docs/               second export of the master documents (Vision, Mechanics, Doctrine, ADRs, Roadmap, Pass 1 spec, Ledger)
design/registry/content/   TIDR technology and industrial registry
design/registry/registries/  owner register and outstanding items
design/registry/specs/phase0/  World-State Schema (B), Interaction Contracts (D), commands, events, invariants, fixtures
design/registry/tools/     Python validators
design/registry/docs/      specifications and reports
scripts/                   verification scripts
```

- `design/cartography/`: the in-game map directive (package v2.0, kept verbatim in `package_v2.0/`), its G0 audit and gate plan, and design-side validation tools. The map is **not** part of Pass 1.
- `design/creative/`: creative content (language seeds, culture and religion archetypes, personas, great works, event catalogue, dilemmas, story arcs, encyclopaedia) and its tools. Design data, not engine code.
