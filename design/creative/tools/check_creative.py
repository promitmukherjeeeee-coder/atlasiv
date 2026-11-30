"""ATLASIV creative content checker (Creative 01-04). Usage: python check_creative.py <creative_dir> <registry_dir>
Exit code 0 = all checks pass. Read-only.
C04 checks only warn: the encyclopaedia is regenerated from notes when the registry changes."""
import sys, os, re, json
import yaml

cdir, rdir = sys.argv[1], sys.argv[2]
fails = []
def check(name, ok, detail=''):
    print(f"{'PASS' if ok else 'FAIL'} {name}{(' - ' + detail) if detail else ''}")
    if not ok: fails.append(name)
def warn(name, ok, detail=''):
    print(f"{'PASS' if ok else 'WARN'} {name}{(' - ' + detail) if detail else ''}")
def read(n): return open(os.path.join(cdir, n), encoding='utf-8').read()

reg = json.load(open(os.path.join(rdir, 'build/tidr_registry.json')))
def vals(x): return list(x.values()) if isinstance(x, dict) else list(x)
c1 = read('ATLASIV_Creative_01_Language_Seeds.md')
c2 = read('ATLASIV_Creative_02_Culture_and_Religion.md')
c3 = read('ATLASIV_Creative_03_Event_Catalogue.md')
c4 = read('ATLASIV_Creative_04_Encyclopaedia.md')

# 01 language seeds
lf = re.findall(r'^### (LF-\d\d) ', c1, re.M)
check('C01 40 unique language seeds', len(lf) == 40 and len(set(lf)) == 40, f'{len(lf)} found')
codes_def = set(re.findall(r'^\| ((?:PN|PL)-[A-Z]+(?: / (?:PN|PL)-[A-Z]+)?) \|', c1, re.M))
codes_def = {c for d in codes_def for c in d.split(' / ')}
codes_used = set(re.findall(r'\b((?:PN|PL)-[A-Z]+)\b', c1.split('## 3.')[0]))
check('C01 name patterns used are defined', codes_used <= codes_def, f'undefined: {sorted(codes_used - codes_def)}')

# 02 culture and religion
blocks_def = set(re.findall(r'\b([A-Z]{2,5}-[A-Z]{2,8})\b', c2.split('## 4.')[0]))
rows = {k: re.findall(rf'^\| ({k}-\d{{2,3}}) \|(.*)$', c2, re.M) for k in ('CA', 'MA', 'HA', 'RA', 'PF', 'GW', 'PS')}
ids = {i for k in ('CA', 'MA', 'HA', 'RA') for i, _ in rows[k]}
for k, v in rows.items():
    check(f'C02 {k} ids unique', len(v) == len({i for i, _ in v}), f'{len(v)} rows')
lin_ok = all(re.search(r'\| (LF-\d\d|UNATT) \|', '|' + rest) for i, rest in rows['CA'] + rows['MA'])
check('C02 every CA/MA row names a lineage', lin_ok)
lf_refs = set(re.findall(r'\bLF-\d\d\b', c2)); check('C02 lineage refs exist in C01', lf_refs <= set(lf), f'unknown: {sorted(lf_refs - set(lf))}')
refs = set(re.findall(r'\b((?:CA|MA|HA|RA)-\d\d)\b', c2)); check('C02 archetype cross-refs resolve', refs <= ids, f'unknown: {sorted(refs - ids)}')
sig = set()
for k in ('CA', 'HA', 'RA'):
    for i, rest in rows[k]:
        sig |= set(re.findall(r'\b((?:SUB|SET|DES|RES|MAR|INH|STR|POL|LAW|ARCH|ART|FOOD|FUN|FEST|CAL|WAR|AGE|COS|GOD|AFT|RIT|CLR|TXT|SPC|ETH|DIET|MIS|SYN|STATE)-[A-Z]+)\b', rest.split('|')[-2]))
check('C02 signature blocks are defined in sections 2-3', sig <= blocks_def, f'undefined: {sorted(sig - blocks_def)}')

pf = [r.split('|') for _, r in rows['PF']]
check('C02 at least 500 historical personas', len(pf) >= 500, f'{len(pf)} personas')
check('C02 persona kinds are BIRTH or DEED', all(c[4].strip() in ('BIRTH', 'DEED') for c in pf))
names_pf = [c[0].strip() for c in pf]
check('C02 persona names unique', len(names_pf) == len(set(names_pf)))

# 03 events
ev = set(yaml.safe_load(open(os.path.join(rdir, 'specs/phase0/events.yaml')))['events'])
cm = set(yaml.safe_load(open(os.path.join(rdir, 'specs/phase0/commands.yaml')))['commands'])
st = re.findall(r'^\| (ST-[A-Z]{3}-\d\d) \|', c3, re.M)
check('C03 at least 224 unique story types', len(st) >= 224 and len(set(st)) == len(st), f'{len(st)} found')
dl = re.findall(r'\*\*(DL-[A-Z]{3}-\d\d):', c3)
check('C03 at least 96 unique dilemmas', len(dl) >= 96 and len(set(dl)) == len(dl), f'{len(dl)} found')
for k in ('SC', 'CH'):
    r3 = re.findall(rf'^\| ({k}-\d\d) \|', c3, re.M)
    check(f'C03 {k} ids unique', len(r3) == len(set(r3)), f'{len(r3)} rows')
arcs = re.findall(r'^\| (ARC-\d\d) \|(.*)$', c3, re.M)
check('C03 story arcs unique', len(arcs) == len({a for a, _ in arcs}), f'{len(arcs)} arcs')
arc_refs = {x for _, rest in arcs for x in re.findall(r'\b(?:ST|DL)-[A-Z]{3}-\d\d\b', rest)}
check('C03 arc stages and follow-ups resolve', arc_refs <= set(st) | set(dl), f'unknown: {sorted(arc_refs - set(st) - set(dl))}')
evr = set(re.findall(r'\bEV-[A-Z-]+[A-Z]\b', c3)); check('C03 EV refs exist in Phase 0 events', evr <= ev, f'unknown: {sorted(evr - ev)}')
cmr = set(re.findall(r'\bCMD-[A-Z]+-[A-Z_]+\b', c3)); check('C03 CMD refs exist in Phase 0 commands', cmr <= cm, f'unknown: {sorted(cmr - cm)}')

techs = {t['slug'] for t in vals(reg['techs'])}
pf_tech = {m for c in pf for m in re.findall(r'tech:([a-z0-9_]+)', c[5])}
check('C02 persona technology deeds exist in the registry', pf_tech <= techs, f'unknown: {sorted(pf_tech - techs)}')

# 04 encyclopaedia
slugs = set(re.findall(r'^\*\*[^*]+\*\* `([a-z0-9_]+)`', c4, re.M))
need = {t['slug'] for t in vals(reg['techs'])} | {m['id'] for m in vals(reg['materials'])}
warn('C04 every technology and material has an entry', need <= slugs, f'missing {len(need - slugs)}')
m = re.search(r'content hash (sha256:[0-9a-f]+)', c4)
warn('C04 built from the current registry', bool(m) and str(reg.get('content_hash', '')).startswith(m.group(1)), 'regenerate if the registry changed')

print('creative_check:', 'all checks passed' if not fails else f'{len(fails)} failed')
sys.exit(1 if fails else 0)
