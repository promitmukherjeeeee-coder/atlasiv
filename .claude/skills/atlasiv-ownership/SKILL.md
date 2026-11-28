---
name: atlasiv-ownership
description: Use when code reads or writes ATLASIV world state across systems, or when adding a field, command or event.
---
# Single-writer ownership
- Look up the field in `design/registry/specs/phase0/world_state.yaml`. The owner listed there is the only writer.
- A write by another system is only allowed through an interaction contract in `interactions.yaml` or a command transaction in `commands.yaml`. It must be validated against the commit snapshot and rejected atomically.
- New fields, commands or events go into the specs first. Run `python3 design/registry/tools/phase0_validate.py` and expect 0 errors before you write code.
- Actor-facing reads (AI, UI, previews, errors) use OS-INFO observations, never objective truth.
