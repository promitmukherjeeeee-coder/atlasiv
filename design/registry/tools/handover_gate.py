"""One-time Engineering Handover and Production Readiness Gate (28 Nov 2026).
Runs the automated checks, writes build/version_manifest.json and build/handover_gate.json, and prints a status table.
Items that can only be verified on the owner's machine are reported as 'owner-side', never as passed.
Usage: python3 tools/handover_gate.py [--ci]"""
import hashlib, json, os, shutil, subprocess, sys
import yaml
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); B = os.path.join(ROOT, 'build')
CI = '--ci' in sys.argv
rows = []
def row(n, item, status, evidence): rows.append({'no': n, 'check': item, 'status': status, 'evidence': evidence})
def run(*a):
    p = subprocess.run([sys.executable, *a], cwd=ROOT, capture_output=True, text=True); return p.returncode, p.stdout + p.stderr
# 1 durable, version-controlled canonical files
required = ['content/taxonomy.tsv', 'content/resources.yaml', 'content/industry.yaml', 'content/discovery.yaml', 'content/terminal_channels.yaml',
            'content/recipe_classification.tsv', 'content/industrial_fixtures.yaml', 'registries/state_ownership.yaml', 'registries/outstanding.yaml',
            'specs/phase0/manifest.yaml', 'specs/phase0/amcr.yaml', 'specs/phase0/world_state.yaml', 'specs/phase0/interactions.yaml',
            'specs/phase0/commands.yaml', 'specs/phase0/events.yaml', 'specs/phase0/invariants.yaml', 'specs/phase0/fixtures.yaml',
            'docs/TIDR_Specification.md', 'docs/Industrial_Completion_Report.md', 'docs/Phase0_Engineering_Specification.md']
missing = [p for p in required if not os.path.exists(os.path.join(ROOT, p))]
in_git = subprocess.run(['git', 'rev-parse', '--is-inside-work-tree'], cwd=ROOT, capture_output=True, text=True).returncode == 0
row(1, 'canonical documents and registries in durable files', 'pass' if not missing else 'fail', f'{len(required) - len(missing)}/{len(required)} present' + ('' if in_git else '; not yet inside a git repository (owner commits on copy)'))
# 2 latest versions identifiable
canon = []
for d in ('content', 'registries', 'specs', 'tools', 'docs'):
    for dp, _, fs in os.walk(os.path.join(ROOT, d)):
        if '__pycache__' in dp: continue
        for f in sorted(fs):
            p = os.path.join(dp, f); canon.append((os.path.relpath(p, ROOT).replace(os.sep, '/'), hashlib.sha256(open(p, 'rb').read()).hexdigest()))
schemas = {}
for p in ('specs/phase0/manifest.yaml', 'specs/phase0/amcr.yaml', 'specs/phase0/world_state.yaml', 'specs/phase0/interactions.yaml', 'specs/phase0/commands.yaml', 'specs/phase0/events.yaml', 'specs/phase0/invariants.yaml', 'specs/phase0/fixtures.yaml', 'registries/state_ownership.yaml', 'registries/outstanding.yaml'):
    schemas[p] = (yaml.safe_load(open(os.path.join(ROOT, p))) or {}).get('schema')
# 4 validators executable and reproducible (run twice, compare hashes)
c1, o1 = run('tools/build.py'); h1 = json.load(open(os.path.join(B, 'tidr_registry.json')))['content_hash'] if c1 == 0 else None
c2, o2 = run('tools/build.py'); h2 = json.load(open(os.path.join(B, 'tidr_registry.json')))['content_hash'] if c2 == 0 else None
p1, _ = run('tools/phase0_validate.py'); r1 = hashlib.sha256(open(os.path.join(B, 'phase0_report.json'), 'rb').read()).hexdigest()
p2, _ = run('tools/phase0_validate.py'); r2 = hashlib.sha256(open(os.path.join(B, 'phase0_report.json'), 'rb').read()).hexdigest()
others = {t: run(f'tools/{t}.py')[0] for t in ('census', 'negative_tests', 'reference_checks')}
manifest = {'tidr_content_hash': h1, 'phase0_report_sha256': r1, 'schemas': schemas, 'files': dict(canon)}
json.dump(manifest, open(os.path.join(B, 'version_manifest.json'), 'w', encoding='utf-8', newline='\n'), indent=1, sort_keys=True)
row(2, 'latest version of every specification identifiable', 'pass' if all(schemas.values()) and h1 else 'fail', f'build/version_manifest.json: {len(canon)} files hashed; TIDR {h1}')
# 3 mechanics: structural representation and traceability
rep = json.load(open(os.path.join(B, 'phase0_report.json')))
t = rep['traceability']; total = sum(t.values())
row(3, 'every mechanic has structural representation and traceability', 'pass' if total == yaml.safe_load(open(os.path.join(ROOT, 'registries', 'state_ownership.yaml')))['counts']['mechanics'] and t.get('unlinked', 0) == 0 and not rep['errors'] else 'fail',
    f'{total} mechanics: {t}; field-level mapping of owner-linked rows is the Pass 2b worklist')
ok4 = c1 == c2 == 0 and h1 == h2 and p1 == p2 == 0 and r1 == r2 and all(v == 0 for v in others.values())
row(4, 'registry validators executable and reproducible', 'pass' if ok4 else 'fail', f'build x2 hash equal={h1 == h2}; phase0 x2 report equal={r1 == r2}; census/negative/reference exit {others}')
# 5 outstanding decisions individually recorded with responsible pass
od = yaml.safe_load(open(os.path.join(ROOT, 'registries', 'outstanding.yaml')))
items = od['owner_decisions'] + od['specification_items'] + od['calibration']
bad = [i['id'] for i in items if not (i.get('pass') or i.get('decide_by'))]
row(5, 'outstanding decisions recorded individually with responsible pass', 'pass' if not bad else 'fail', f'{len(items)} records; missing pass: {bad or "none"}')
# 6 no unresolved contradiction blocks the first milestone (Pass 1 Job 7)
blk = [i['id'] for i in items if i.get('blocks_job7')] + list(od.get('first_milestone_blockers') or [])
ws = yaml.safe_load(open(os.path.join(ROOT, 'specs', 'phase0', 'world_state.yaml')))
j7 = all(f in ws['entities']['ENT-STANDING_ORDER']['fields'] for f in ('f.order.expiry', 'f.order.expiry_policy'))
row(6, 'no unresolved architectural contradiction blocks the first implementation milestone', 'pass' if not blk and j7 else 'fail', f'blockers {blk or "none"}; J7 fields specified={j7}')
# 7 development environment installed, configured and tested
dn = shutil.which('dotnet')
if dn:
    b = subprocess.run(['dotnet', 'build', '-c', 'Release', os.path.join(ROOT, 'verification', 'AllocationReference')], capture_output=True, text=True)
    r = subprocess.run(['dotnet', 'run', '-c', 'Release', '--no-build', '--project', os.path.join(ROOT, 'verification', 'AllocationReference')], capture_output=True, text=True) if b.returncode == 0 else None
    env_ok = b.returncode == 0 and r is not None and r.returncode == 0
    row(7, 'development environment installed, configured and tested', 'pass (this machine only)' if env_ok else 'fail',
        f'dotnet {subprocess.run(["dotnet", "--version"], capture_output=True, text=True).stdout.strip()}; C# reference build+run {"ok" if env_ok else "failed"}; Godot, VS Code, Claude Code, MCP and graphics tools: run scripts/verify_environment on the owner machine')
else:
    row(7, 'development environment installed, configured and tested', 'owner-side', 'dotnet not found here; run scripts/verify_environment and scripts/verify_all on the owner machine')
# 8 Claude Code can read, modify, compile, execute and test the project
row(8, 'Claude Code can read, modify, compile, execute and test the project', 'owner-side', 'verified by the first Claude Code step of Job 7 (environment check, dotnet build, dotnet test, scripts/verify_all) on the owner repository')
auto_fail = [x for x in rows if x['status'] == 'fail']
json.dump({'rows': rows, 'automated_pass': not auto_fail}, open(os.path.join(B, 'handover_gate.json'), 'w', encoding='utf-8', newline='\n'), indent=1)
for x in rows: print(f'{x["no"]}. [{x["status"]}] {x["check"]} - {x["evidence"]}')
print('HANDOVER GATE:', 'automated checks PASS; owner-side items pending' if not auto_fail else 'FAIL')
sys.exit(1 if auto_fail else 0)
