"""Negative validator tests (directive s63). Each case copies the registry to a temporary directory,
injects one isolated defect and checks that tools/build.py reports it. Production data is never modified.
Exit 1 if any defect goes undetected."""
import os, shutil, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
H = '# id\tfamily\tgroup\ttech\tkind\tgrade\tinputs\toutputs\tequipment\tcompetences\tservices\tlabour_ph\tduration_d\tyield\texec\tnotes\n'
def row(rid='neg_case', fam='FERR', tech='bloomery_iron', kind='REF', grade='L1', ins='iron_ore@LOW_GRADE=2,charcoal=1', outs='bloom_iron@SLAGGY=1', eq='bloomery_furnace', comp='smithing=1', svc='-', lab='10', dur='1', y='1.0', ex='B'):
    return '\t'.join([rid, fam, 'neg', tech, kind, grade, ins, outs, eq, comp, svc, lab, dur, y, ex, 'negative fixture']) + '\n'
CASES = [
 ('N01 unknown technology', {'r': row(tech='no_such_tech')}, 'unknown tech no_such_tech'),
 ('N02 unknown material', {'r': row(ins='unobtainium=1')}, 'unknown material, part, equipment or flow'),
 ('N03 unknown owner', {'svc': 'svc_neg\tNeg\tOS-NOWHERE\tunit\t-\tservice\n'}, 'owner tag OS-NOWHERE'),
 ('N04 incompatible quality band', {'r': row(ins='iron_ore@ULTRA_GRADE=2,charcoal=1')}, 'bad band'),
 ('N05 unsupported equipment', {'r': row(eq='no_such_machine')}, 'unknown equipment no_such_machine'),
 ('N06 hard self-prerequisite cycle', {'tech': 'neg_cyc_a\tNeg A\tIND.FER.BLM\tPROCESS\tEST\tH3\tCRAFT_EXPOSURE\temp: t:neg_cyc_b\tN\nneg_cyc_b\tNeg B\tIND.FER.BLM\tPROCESS\tEST\tH3\tCRAFT_EXPOSURE\temp: t:neg_cyc_a\tN\n'}, 'cycle without bootstrap'),
 ('N07 no viable bootstrap (equipment never manufacturable)', {'eq': 'neg_machine\tNeg machine\tmachine_tools\tt:no_such_tech\t-\t-\t-\t-\n', 'r': row(eq='neg_machine')}, 'neg_machine'),
 ('N08 OR group with no valid alternative', {'tech': 'neg_or_group\tNeg OR\tIND.FER.BLM\tPROCESS\tEST\tH3\tCRAFT_EXPOSURE\temp: t:no_a|t:no_b\tN\n'}, 'neg_or_group unreachable'),
 ('N09 missing unit conversion (fractional count output)', {'r': row(outs='iron_tool=0.5')}, 'is not an integer'),
 ('N10 no legitimate input producer', {'mat': 'neg_orphan_mat\tNeg\tferrous_metallurgy\tt\tANY\t-\t-\t-\n', 'r': row(ins='neg_orphan_mat@ANY=1')}, 'not runnable from bootstrap'),
 ('N11 duplicate canonical id', {'r': row(rid='bloomery_smelt')}, 'duplicate recipe bloomery_smelt'),
 ('N12 conflicting definition (duplicate material id)', {'mat': 'steel\tSteel again\tferrous_metallurgy\tt\tANY\t-\t-\t-\n'}, 'duplicate material steel'),
 ('N13 unaccounted output (no outputs)', {'r': row(outs='-')}, 'no outputs'),
 ('N14 illegal parameter (yield above one)', {'r': row(y='1.5')}, 'outside (0,1]'),
 ('N15 duplicate equivalent recipe', {'r': row(rid='neg_dup_a') + row(rid='neg_dup_b')}, 'hidden duplicate'),
 ('N16 unqualified substitution', {'r': row(ins='iron_ore@LOW_GRADE|silica_sand@NOT_A_BAND=2,charcoal=1')}, 'bad band'),
 ('N17 negative quantity', {'r': row(ins='iron_ore@LOW_GRADE=-2,charcoal=1')}, 'non-positive quantity'),
 ('N18 unknown industrial family', {'r': row(fam='XXX')}, 'unknown family XXX'),
 ('N19 product without consumer or final use', {'mat': 'neg_dead_end\tNeg\tferrous_metallurgy\tt\tANY\t-\t-\t-\n', 'r': row(outs='neg_dead_end@ANY=1')}, 'neg_dead_end@ANY has no consumer'),
 ('N20 unknown owner in catalogue final-use overlay', {'final': 'no_such_part\thousehold\t-\n'}, 'final_uses: unknown target no_such_part'),
]
def run(name, inj, expect):
    tmp = tempfile.mkdtemp(prefix='atlasiv_neg_')
    try:
        for d in ('content', 'registries', 'tools'):
            shutil.copytree(os.path.join(ROOT, d), os.path.join(tmp, d), ignore=shutil.ignore_patterns('__pycache__'))
        os.makedirs(os.path.join(tmp, 'docs'), exist_ok=True)
        c = os.path.join(tmp, 'content')
        if 'r' in inj: open(os.path.join(c, 'recipes_dsl', 'zz_negative.tsv'), 'w', encoding='utf-8', newline='\n').write(H + inj['r'])
        if 'mat' in inj: open(os.path.join(c, 'catalogue_dsl', 'materials.tsv'), 'a').write(inj['mat'])
        if 'eq' in inj: open(os.path.join(c, 'catalogue_dsl', 'equipment.tsv'), 'a').write(inj['eq'])
        if 'svc' in inj: open(os.path.join(c, 'catalogue_dsl', 'services.tsv'), 'a').write(inj['svc'])
        if 'final' in inj: open(os.path.join(c, 'catalogue_dsl', 'final_uses.tsv'), 'a').write(inj['final'])
        if 'tech' in inj: open(os.path.join(c, 'tech_batch99_negative.tsv'), 'w', encoding='utf-8', newline='\n').write(inj['tech'])
        p = subprocess.run([sys.executable, os.path.join(tmp, 'tools', 'build.py'), tmp], capture_output=True, text=True)
        out = p.stdout + p.stderr
        flagged = ('ERRORS 0 | WARNINGS 0' not in out)
        return flagged and expect in out, out
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
fails = 0
for name, inj, expect in CASES:
    ok, out = run(name, inj, expect)
    print(('DETECTED ' if ok else 'MISSED   ') + name)
    if not ok:
        fails += 1
        print('   expected:', expect); print('   got:', [l for l in out.splitlines() if 'ERROR' in l or 'WARN' in l][:4])
print(f'{len(CASES) - fails}/{len(CASES)} injected defects detected')
sys.exit(1 if fails else 0)
