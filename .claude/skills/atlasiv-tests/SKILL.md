---
name: atlasiv-tests
description: Use when writing ATLASIV tests - unit, property, replay, cross-platform hash, benchmark or Godot client tests.
---
# Test conventions
- Engine: keep the project's existing test framework. Use FsCheck for properties (conservation, ordering, bounds) and BenchmarkDotNet for the performance baseline, with results recorded with hardware and build.
- Exit tests for Pass 1 are in the Pass 1 spec section 13:
  - identical replay hashes on Windows, Linux and macOS including ARM (GitHub Actions matrix);
  - a 1,000-turn synthetic scenario;
  - 50-year versus 1-year step convergence.
- Use the Phase 0 fixtures (`fixtures.yaml` FX0-*) and the reference programs (`design/registry/verification/`) as expected values. The C# result must match the Python reference.
- Godot client (Pass 10 onward): GdUnit4Net (`gdUnit4.api` with `gdUnit4.test.adapter`) with `GODOT_BIN` set. Client tests never decide simulation truth.
- Report only tests that actually ran, with counts.
