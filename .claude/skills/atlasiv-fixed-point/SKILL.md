---
name: atlasiv-fixed-point
description: Use when adding or changing any quantity, rate, hazard or accounting arithmetic in the ATLASIV core.
---
# Fixed-point and units
- Units and scales come from `design/registry/specs/phase0/manifest.yaml#units`. Examples: t at 1e-6, MJ at 1e-3, ppm for ratios, int128 money in minor units.
- Multiply and divide through 128-bit intermediates. Overflow is checked and throws a diagnostic; it never wraps.
- Declare the rounding mode at each conversion. Rounding must never create stock: allocate with largest remainder and a stable-ID tie-break after the substantive rule.
- Discovery hazard H accumulates the integral of λ dt and is compared with T = -ln(1-U). Use the Pass 1 hazard primitives and never reroll T.
- Add FsCheck properties for associativity, conservation and bounds where they apply.
