---
name: atlasiv-determinism
description: Use whenever writing or reviewing ATLASIV engine code that affects simulation state, ordering, parallelism, hashing or replay.
---
# Determinism checklist
- Iterate collections in a defined order. Use sorted keys or stable IDs, never `Dictionary` or `HashSet` enumeration order, for authoritative results.
- Never touch these in core code: `DateTime.Now`, `Stopwatch` (except in benchmarks), `System.Random`, `Guid.NewGuid`, culture-sensitive formatting, or floating point.
- Parallel work must reduce in a fixed order. Results must be identical for 1, 2 and 8 workers. Add a test.
- Randomness comes from keyed counter streams (ADR-006). The key is entity, purpose and episode, never call order.
- Hashing uses canonical serialization: sorted fields, fixed-point integers and invariant encoding.
- Every new state-changing path needs a replay test: run, save, load and rerun must give equal hashes.
