"""Compact authoring formats for the TIDR industrial registry (recipe completion directive, 28 Nov 2026).

Recipe DSL rows (content/recipes_dsl/*.tsv), tab separated:
  id  family  group  tech  kind  grade  inputs  outputs  equipment  competences  services  labour_ph  duration_d  yield  exec  notes
  inputs/outputs: comma list of key=qty; key is material[@BAND] | part | equipment (outputs) | infra_*/flow; alternatives joined by |
  competences: comp=level comma list; equipment/services: comma lists; '-' means none.
Catalogue rows (content/catalogue_dsl/*.tsv):
  materials.tsv: id name family unit bands(;) natural final props(k=v;)
  parts.tsv:     id name family grade unit rating_value rating_unit final
  equipment.tsv: id name family manufacture(;) operate(;) repair(;) tolerance bootstrap
'final' is a declared legitimate final use (household, institutional, construction, energy, transport, research, heritage, frontier) or '-'.
"""
import os

FAMILIES = {
 'AGR': 'Agriculture', 'FOOD': 'Food processing', 'FORS': 'Forestry and timber', 'TEXT': 'Textiles and clothing',
 'CONS': 'Construction materials', 'FERR': 'Ferrous metallurgy', 'NONF': 'Non-ferrous metallurgy', 'SPEC': 'Specialty materials',
 'CERG': 'Ceramics and glass', 'CHEM': 'Chemicals', 'PETR': 'Petrochemicals', 'BIOM': 'Biological manufacturing',
 'PHAR': 'Pharmaceuticals', 'MECH': 'Mechanical components', 'MTOOL': 'Machine tools', 'ELEC': 'Electrical equipment',
 'SEMI': 'Semiconductor manufacturing', 'COMP': 'Computing systems', 'COMM': 'Communications equipment', 'ENER': 'Energy equipment',
 'TRAN': 'Transportation equipment', 'SCIN': 'Scientific instruments', 'ENVI': 'Environmental equipment', 'AERO': 'Aerospace and frontier systems'}
PLANNED = {'AGR': 40, 'FOOD': 50, 'FORS': 30, 'TEXT': 35, 'CONS': 40, 'FERR': 55, 'NONF': 50, 'SPEC': 45, 'CERG': 35, 'CHEM': 60,
           'PETR': 40, 'BIOM': 35, 'PHAR': 30, 'MECH': 55, 'MTOOL': 45, 'ELEC': 55, 'SEMI': 45, 'COMP': 35, 'COMM': 30, 'ENER': 50,
           'TRAN': 45, 'SCIN': 30, 'ENVI': 30, 'AERO': 35}
# qualifying transformation kinds (count as canonical recipes) and non-qualifying process kinds (reported separately)
QUALIFYING = {'EXT': 'extraction', 'HAR': 'agricultural or biological harvest', 'BEN': 'beneficiation', 'REF': 'refining or primary production',
              'MFG': 'manufacture', 'ASM': 'assembly', 'FIN': 'finishing or treatment', 'REW': 'rework', 'REM': 'repair or remanufacture',
              'REC': 'recovery or recycling', 'BIO': 'bioprocess', 'FOO': 'food processing'}
NON_QUALIFYING = {'CON': 'construction or installation project', 'SVC': 'service operation', 'LOG': 'collection or logistics', 'QA': 'qualification or release service'}
GRADES = ['L0', 'L1', 'G1', 'G2', 'G3', 'G4']
EXEC = {'B': 'discrete batch', 'C': 'continuous flow', 'S': 'seasonal or biological growth', 'P': 'project-based', 'D': 'on-demand bespoke', 'R': 'repetitive assembly'}

def _items(s):
    out = {}
    if not s or s.strip() == '-':
        return out
    for it in s.split(','):
        it = it.strip()
        if not it:
            continue
        k, _, q = it.rpartition('=')
        if not k:
            raise ValueError(f'item without quantity: {it}')
        out[k.strip()] = float(q) if '.' in q or 'e' in q else int(q)
    return out

def _list(s):
    return [] if not s or s.strip() == '-' else [x.strip() for x in s.split(',') if x.strip()]

def load_recipes(cdir):
    d = os.path.join(cdir, 'recipes_dsl')
    out = []
    if not os.path.isdir(d):
        return out
    for fn in sorted(os.listdir(d)):
        if not fn.endswith('.tsv'):
            continue
        for ln, line in enumerate(open(os.path.join(d, fn), encoding='utf-8'), 1):
            if line.startswith('#') or not line.strip():
                continue
            c = line.rstrip('\n').split('\t')
            if len(c) < 15:
                raise ValueError(f'{fn}:{ln}: {len(c)} columns')
            rid, fam, grp, tech, kind, grade, ins, outs, eq, comp, svc, lab, dur, yld, ex = c[:15]
            r = {'id': rid, 'family': fam, 'group': grp, 'tech': tech, 'kind': kind, 'grade': grade,
                 'inputs': _items(ins), 'outputs': _items(outs), 'equipment': _list(eq),
                 'competences': {k: int(v) for k, v in _items(comp).items()}, 'services': _list(svc),
                 'labour_ph': float(lab), 'duration_d': float(dur), 'yield': float(yld), 'exec': ex,
                 '_source': fn}
            if len(c) > 15 and c[15].strip():
                r['note'] = c[15].strip()
            cu = {k: v for k, v in r['inputs'].items() if k.startswith('~')}
            if cu:
                r['consumes_unit'] = {}
                for k, v in cu.items():
                    del r['inputs'][k]
                    part, _, cond = k[1:].partition(':')
                    r['consumes_unit'][part] = v
                    r['consumes_unit']['condition'] = cond or 'worn'
            out.append(r)
    return out

def load_catalogue(cdir):
    d = os.path.join(cdir, 'catalogue_dsl')
    mats, parts, eqps, comps, svcs, bands = [], [], [], [], [], []
    if not os.path.isdir(d):
        return mats, parts, eqps, comps, svcs, bands, [], [], obs
    def rows(fn):
        p = os.path.join(d, fn)
        if not os.path.exists(p):
            return
        for line in open(p, encoding='utf-8'):
            if line.startswith('#') or not line.strip():
                continue
            yield line.rstrip('\n').split('\t')
    for c in rows('materials.tsv'):
        bl = c[4].split(';')
        m = {'id': c[0], 'name': c[1], 'family': c[2], 'unit': c[3], 'bands': [b.rstrip('+') for b in bl]}
        pb = [b.rstrip('+') for b in bl if b.endswith('+')]
        if pb: m['produced_bands'] = pb
        if c[5] != '-': m['natural'] = c[5]
        if c[6] != '-': m['final'] = c[6]
        if len(c) > 7 and c[7] != '-':
            m['props'] = {k: int(v) for k, v in (x.split('=') for x in c[7].split(';'))}
        mats.append(m)
    for c in rows('parts.tsv'):
        p = {'id': c[0], 'name': c[1], 'family': c[2], 'grade': c[3], 'unit': c[4], 'rating': {'value': float(c[5]), 'unit': c[6]}}
        if c[7] != '-': p['final'] = c[7]
        parts.append(p)
    for c in rows('equipment.tsv'):
        e = {'id': c[0], 'name': c[1], 'family': c[2], 'states': {}}
        for st, col in (('manufacture', 3), ('operate', 4), ('repair', 5)):
            if c[col] != '-': e['states'][st] = c[col].split(';')
            else: e['states'][st] = []
        if c[6] != '-': e['tolerance_class'] = c[6]
        if c[7] != '-': e['bootstrap'] = c[7]
        e['states']['maintain'] = list(e['states']['repair'])
        e['provenance'] = 'catalogue_dsl'
        eqps.append(e)
    for c in rows('competences.tsv'):
        comps.append({'id': c[0], 'name': c[1], 'occupation': c[2], 'acquire': [] if c[3] == '-' else c[3].split(';'),
                      'initial': c[4] == 'Y', 'tacit': c[5], 'training_years': [int(x) for x in c[6].split('-')]})
    for c in rows('services.tsv'):
        svcs.append({'id': c[0], 'name': c[1], 'provider': c[2], 'unit': c[3], 'needs': [] if c[4] == '-' else c[4].split(';'),
                     'kind': c[5] if len(c) > 5 else 'service'})
    finals = []
    for c in rows('final_uses.tsv'):
        finals.append((c[0], c[1]))
    obs = []
    for c in rows('observations.tsv'):
        o = {'id': c[0], 'name': c[1], 'owner': c[2]}
        if c[3] != '-': o['deposit'] = c[3]
        obs.append(o)
    for c in rows('bands_add.tsv'):
        bands.append((c[0], c[1], c[2] if len(c) > 2 else '-'))
    return mats, parts, eqps, comps, svcs, bands, obs, finals
