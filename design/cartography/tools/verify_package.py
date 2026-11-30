"""G0 integrity check: verifies package_v2.0 against its SHA256SUMS.txt and that no file was added or removed. Exit 1 on mismatch."""
import hashlib, os, sys
ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'package_v2.0')
listed = {}
for line in open(os.path.join(ROOT, 'SHA256SUMS.txt'), encoding='utf-8'):
    if line.strip():
        h, p = line.split(None, 1); listed[p.strip().lstrip('*').lstrip('./')] = h
bad = [p for p, h in listed.items() if not os.path.exists(os.path.join(ROOT, p)) or hashlib.sha256(open(os.path.join(ROOT, p), 'rb').read()).hexdigest() != h]
actual = {os.path.relpath(os.path.join(d, f), ROOT).replace(os.sep, '/') for d, _, fs in os.walk(ROOT) for f in fs} - {'SHA256SUMS.txt'}
extra = sorted(actual - set(listed))
print(f'listed {len(listed)} | mismatched or missing {len(bad)} | unlisted extra {len(extra)}')
for p in bad: print('MISMATCH', p)
for p in extra: print('EXTRA', p)
sys.exit(1 if bad or extra else 0)
