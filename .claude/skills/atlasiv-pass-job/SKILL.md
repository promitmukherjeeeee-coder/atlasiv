---
name: atlasiv-pass-job
description: Use when starting or finishing an ATLASIV engineering pass job (for example "Job 7 of Pass 1"). Gives the read-plan-test-implement-verify loop and the reporting format.
---
# ATLASIV pass job workflow
1. Locate the job in `design/docs/Pass1_Specification.md` (or the named pass spec) and any dated amendment in `design/docs/`.
2. List the Phase 0 records it touches. Search `design/registry/specs/phase0/*.yaml` for the entity, command, process and invariant IDs.
3. Write the plan in at most 10 lines: files to add or change, tests to add, and the invariants exercised.
4. Write failing tests first, then implement the smallest change that makes them pass.
5. Run `dotnet build`, `dotnet test` and `scripts/verify_all`. Never claim a result you did not see.
6. Report: what changed, tests added, commands run with their actual output summary, and open questions. Put open questions in `design/registry/registries/outstanding.yaml` with a responsible pass.
Do not start the next job without the owner.
