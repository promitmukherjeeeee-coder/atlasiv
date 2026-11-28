# Pass 1 amendment, 28 Nov 2026 (J7 detail and test toolset)

Source: design/registry/docs/Toolset_and_Roadmap_Amendment_28Nov2026.md, section 2. Phase 0 records: design/registry/specs/phase0/world_state.yaml#ENT-STANDING_ORDER, commands.yaml (CMD-ORDER-*, PROC-ORDER-EXPIRY), invariants.yaml#INV-TIME-03.

## 2. Effect on Pass 1

| Pass 1 item | Change |
|---|---|
| Section 7 Orders and Advance Until hooks, **J7 standing-order expiry** | The field is now specified in detail (Phase 0 `ENT-STANDING_ORDER`):<br>• `expiry` is an optional clock timestamp. Absent means no expiry. It must be later than `issued`.<br>• `expiry_policy` is one of `expire`, `renew_prompt` or `fallback_order`.<br>• `state` gains `expired`. |
| J7 invariants and tests | INV-TIME-03: an order past its expiry never commits. Expiry is processed by PROC-ORDER-EXPIRY at phase P3, emitting EV-ORDER-ENDED.<br>Revising or cancelling an order references the current pending state.<br>Required tests: expiry exactly at a phase boundary; an expired order is not executed; the policy outcome for each of the three values; save/load or replay across expiry; equal hashes for 1-year and 50-year steps whose boundaries straddle the expiry. |
| Sections 12 and 13 toolset | GdUnit4Net is added for client tests only. The core stays Godot-free. GitHub Actions gains the Linux ARM runner and the registry job. |
| Other Pass 1 modules and jobs | **No change.** Time, Numerics, Random, Events, Scheduling, Replay and Test systems are as specified. |

**Jobs affected.** Only **J7** gains content, and only detail: its scope is unchanged. Jobs J1 to J6 are not affected, except possibly the CI configuration of whichever job created the GitHub Actions workflow. If it already has a matrix, keep it and drop the duplicate `engine` job from `atlasiv-verify.yml`. Later jobs (J8 onward) are unchanged. They should use `atlasiv-determinism`, `atlasiv-fixed-point` and `atlasiv-tests`.

