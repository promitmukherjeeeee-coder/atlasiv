#!/usr/bin/env python3
"""Writes docs/owner_register.md and docs/mechanic_owner_index.md from registries/state_ownership.yaml."""
import os, yaml
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = yaml.safe_load(open(os.path.join(ROOT, 'registries', 'state_ownership.yaml')))
L = ["# Owner-System Register (rebuilt 27 Nov 2026)\n",
     f"The register now has {d['counts']['owner_systems']} owner systems, and every one of the {d['counts']['mechanics']} mechanics has exactly one primary owner or a declared non-state class. {d['counts']['explicit']} assignments come from explicit owner statements in the Mechanics tab, and {d['counts']['derived']} follow the series rules. This tab is the prose view; the machine-readable file is `registries/state_ownership.yaml` (schema {d['schema']}). The validator checks every owner tag in the TIDR against it.\n",
     "## How it was rebuilt\n"]
L += [f"- {p}" for p in d['provenance']]
L.append("\nThe single-writer rules (ADR-038) are unchanged:\n")
L += [f"- {r}" for r in d['rules']]
L.append("\n## Owner systems\n")
L.append("| ID | Name | Layer | Status | Owns | Primary mechanics |\n| --- | --- | --- | --- | --- | --- |")
for o in d['owner_systems']:
    L.append(f"| {o['id']} | {o['name']} | {o['layer']} | {o['status']} | {'; '.join(o['owns'])} | {o['mechanic_count']} |")
L.append("\nThree non-state classes hold the rest:\n")
for k, v in d['non_state_classes'].items(): L.append(f"- **{k}**: {v}; {d['counts']['by_owner'].get(k, 0)} mechanics.")
L.append("\n## Explicit statements that differ from the series rules\n\nIn each of these cases the explicit statement in the Mechanics tab stands. Pass 2b reviews each one.\n")
L.append("| Mechanic | Series rule | Explicit owner | Statement |\n| --- | --- | --- | --- |")
for x in d['explicit_vs_rule_differences']: L.append(f"| {x['mechanic']} | {x['rule']} | {x['explicit']} | {x['statement']} |")
L.append(f"\n## Status\n\nThe {d['counts']['derived']} derived assignments are proposed and need Pass 2b review, together with owned-variable entries at variable level. The decision is ADR-084 (proposed). The full per-mechanic index is in the sub-tab \"Mechanic owner index (generated)\".\n")
open(os.path.join(ROOT, 'docs', 'owner_register.md'), 'w', encoding='utf-8', newline='\n').write('\n'.join(L))
M = ["# Mechanic owner index (generated)\n", "Generated from `registries/state_ownership.yaml`. Basis \"explicit\" means the owner is stated in the Mechanics tab; \"derived\" means it follows the series rules and awaits Pass 2b review.\n",
     "| Mechanic | Title | Owner | Basis |", "| --- | --- | --- | --- |"]
for k, v in d['mechanic_owner_index'].items(): M.append(f"| {k} | {v['title'].replace('|', '/')} | {v['owner']} | {v['basis']} |")
open(os.path.join(ROOT, 'docs', 'mechanic_owner_index.md'), 'w', encoding='utf-8', newline='\n').write('\n'.join(M) + '\n')
print('written')
