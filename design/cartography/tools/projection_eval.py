"""G1-a projection evaluation (design-side, Python reference; not engine code).
Reproduces the ALPMP v0.1 lookup-table projection from package_v2.0/data/projection_lut.npz, re-checks the package's
recorded validation (MAP-01) and frame fixtures (MAP-02), and compares candidates on common metrics:
  ALPMP v0.1 (16:9, as packaged), ALPMP-12:7 (same construction, polar derivative refitted to ADR-050's 43,200x25,200),
  Equal Earth, Winkel Tripel, capped Mercator (+-85.0511 and a 12:7 cap), equirectangular (baseline).
Metrics are computed on (a) the whole sphere, area-weighted, and (b) land and ocean inside the K01 Old World envelope
using the packaged coarse land polygons. A full-globe land weighting needs the G3 Natural Earth acquisition.
Writes build/projection_evaluation.json and docs/projection_evaluation.md. Exit 1 if a reproduction check fails."""
import json, math, os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PKG = os.path.join(ROOT, 'package_v2.0'); DATA = os.path.join(PKG, 'data'); B = os.path.join(ROOT, 'build'); D = os.path.join(ROOT, 'docs')
os.makedirs(B, exist_ok=True); os.makedirs(D, exist_ok=True)
K = math.pi / 180; fails = []
lut = np.load(os.path.join(DATA, 'projection_lut.npz'))
LONS, LATS, XGRID, SEAM, ALPHA = lut['lon'], lut['lat'], lut['x'], float(lut['seam']), float(lut['alpha'])
rec = json.load(open(os.path.join(DATA, 'projection_validation.json')))

# ---------- ALPMP latitude function (verbatim mathematics of build_reference.py, parameterised by aspect)
p0, p1 = math.pi / 6, math.pi / 3; Lw = p1 - p0; y0 = math.asinh(math.tan(p0)); d0 = 1 / math.cos(p0); s0 = d0 * math.tan(p0)
def polar_derivative(W, H): return (math.pi * H / W - y0 - Lw * d0 / 2 - Lw ** 2 * s0 / 12) / (Lw / 2 + math.pi / 2 - p1)
def make_Y(D1):
    def Y(lat):
        p = np.abs(np.asarray(lat, dtype=float)) * K; t = np.clip((p - p0) / Lw, 0, 1)
        m = y0 + Lw * (d0 * (t ** 4 / 2 - t ** 3 + t) + Lw * s0 * (t ** 4 / 4 - 2 * t ** 3 / 3 + t ** 2 / 2) + D1 * (-t ** 4 / 2 + t ** 3))
        return np.sign(lat) * np.where(p <= p0, np.arcsinh(np.tan(np.minimum(p, p0))), m + np.maximum(p - p1, 0) * D1)
    return Y
D1_169 = polar_derivative(43440, 24435); D1_127 = polar_derivative(43200, 25200)
Y169, Y127 = make_Y(D1_169), make_Y(D1_127)
def interp_x(lon, lat):
    lo, la = np.broadcast_arrays(np.asarray(lon, float), np.asarray(lat, float)); turns = np.floor((lo - SEAM) / 360)
    u = ((lo - SEAM) % 360) * 2; v = (np.clip(la, -90, 90) + 90) * 4
    i = np.minimum(u.astype(int), 719); j = np.minimum(v.astype(int), 719); a = u - i; b = v - j
    g = XGRID
    return (1 - b) * ((1 - a) * g[j, i] + a * g[j, i + 1]) + b * ((1 - a) * g[j + 1, i] + a * g[j + 1, i + 1]) + turns * 2 * math.pi
def alpmp_forward(Y):
    return lambda lon, lat: (interp_x(lon, lat), Y(lat))
def alpmp_inverse(x, y, Y):
    x, y = np.asarray(x, float), np.asarray(y, float); lo = np.full_like(y, -90.); hi = np.full_like(y, 90.)
    for _ in range(52):
        mid = (lo + hi) / 2; m = Y(mid) < y; lo = np.where(m, mid, lo); hi = np.where(m, hi, mid)
    lat = (lo + hi) / 2; k = np.floor(x / (2 * math.pi)); z = x - k * 2 * math.pi
    v = (lat + 90) * 4; j = np.clip(np.floor(v).astype(int), 0, 719); f = v - j
    lon = np.empty_like(lat)
    for n in range(lat.size):  # row-wise monotone inversion
        row = (1 - f.flat[n]) * XGRID[j.flat[n]] + f.flat[n] * XGRID[j.flat[n] + 1]
        lon.flat[n] = np.interp(z.flat[n], row, LONS) + 360 * k.flat[n]
    return lon, lat

# ---------- MAP-01 reproduction checks
chk = {}
chk['lut_shape'] = list(XGRID.shape); chk['alpha_matches_record'] = ALPHA == rec['selected_alpha']
chk['polar_derivative_matches_record'] = abs(D1_169 - rec['polar_derivative']) < 1e-12
chk['aspect_16_9'] = abs(2 * math.pi / (2 * float(Y169(90))) - 16 / 9) < 1e-12
dx = np.diff(XGRID, axis=1) / np.diff(LONS * K); chk['x_strictly_monotone'] = bool((dx > 0).all()); chk['min_horizontal_derivative'] = float(dx.min())
yy = Y169(np.linspace(-90, 90, 72001)); chk['y_strictly_monotone'] = bool((np.diff(yy) > 0).all())
chk['finite_poles'] = bool(np.isfinite(Y169(90.0)) and abs(float(Y169(90.0)) - math.pi * 24435 / 43440) < 1e-12)
rng = np.random.default_rng(20261130); a = rng.uniform(SEAM, SEAM + 360, 4000); b = rng.uniform(-89.999, 89.999, 4000)
x, y = alpmp_forward(Y169)(a, b); a1, b1 = alpmp_inverse(x, y, Y169)
chk['roundtrip_max_lon_deg'] = float(np.max(np.abs(a1 - a))); chk['roundtrip_max_lat_deg'] = float(np.max(np.abs(b1 - b)))
chk['roundtrip_within_1e-9_deg'] = chk['roundtrip_max_lon_deg'] < 1e-9 and chk['roundtrip_max_lat_deg'] < 1e-9
# seam continuity: points just either side of the seam map to opposite canvas edges
xl, _ = alpmp_forward(Y169)(np.array([SEAM + 1e-9]), np.array([0.0])); xr, _ = alpmp_forward(Y169)(np.array([SEAM + 360 - 1e-9]), np.array([0.0]))
chk['seam_maps_to_edges'] = bool(abs(xl[0]) < 1e-6 and abs(xr[0] - 2 * math.pi) < 1e-6)
for k_, v_ in chk.items():
    if isinstance(v_, bool) and not v_: fails.append(f'MAP-01 {k_}')

# ---------- MAP-02 frames
frames = {f['id']: f for f in json.load(open(os.path.join(DATA, 'frames.json')))}
cx, cy = alpmp_forward(Y169)(88.3639, 22.5726); fr = {}
for z in range(3, 12):
    fid = f'K{z - 1:02d}'; e = frames[fid]['projection_extent_rad']
    hw = math.pi * (4096 / 6) / (256 * 2 ** z); hh = math.pi * (2160 / 6) / (256 * 2 ** z)
    fr[fid] = max(abs(e[0] - (cx - hw)), abs(e[2] - (cx + hw)), abs(e[1] - (cy - hh)), abs(e[3] - (cy + hh)))
k9, k10 = frames['K09']['projection_extent_rad'], frames['K10']['projection_extent_rad']
half_ok = abs((k10[2] - k10[0]) * 2 - (k9[2] - k9[0])) < 1e-12 and abs((k10[3] - k10[1]) * 2 - (k9[3] - k9[1])) < 1e-12
centre_ok = abs((k10[0] + k10[2]) - (k9[0] + k9[2])) < 1e-12 and abs((k10[1] + k10[3]) - (k9[1] + k9[3])) < 1e-12
pix_ok = all(abs(f['pixel_to_x_y'][0] - (f['projection_extent_rad'][2] - f['projection_extent_rad'][0]) / 4096) < 1e-15 for f in frames.values())
map02 = {'max_extent_error_rad_K02_K10': max(fr.values()), 'K10_half_of_K09': half_ok, 'same_centre': centre_ok, 'pixel_affine_consistent': pix_ok}
if not (map02['max_extent_error_rad_K02_K10'] < 1e-9 and half_ok and centre_ok and pix_ok): fails.append('MAP-02 frames')

# ---------- candidates (all return x,y in radians-like plane units; aspect from extent)
def equal_earth(lon, lat):
    A1, A2, A3, A4 = 1.340264, -0.081106, 0.000893, 0.003796; M = math.sqrt(3) / 2
    l = np.radians(((np.asarray(lon) - SEAM) % 360) - 180); th = np.arcsin(M * np.sin(np.radians(lat)))
    x = 2 * math.sqrt(3) * l * np.cos(th) / (3 * (9 * A4 * th ** 8 + 7 * A3 * th ** 6 + 3 * A2 * th ** 2 + A1))
    y = th * (A4 * th ** 8 + A3 * th ** 6 + A2 * th ** 2 + A1); return x, y
def winkel_tripel(lon, lat):
    l = np.radians(((np.asarray(lon) - SEAM) % 360) - 180); p = np.radians(lat); c1 = 2 / math.pi
    al = np.arccos(np.cos(p) * np.cos(l / 2)); sinc = np.where(al == 0, 1.0, np.sin(al) / np.where(al == 0, 1, al))
    x = 0.5 * (l * c1 + 2 * np.cos(p) * np.sin(l / 2) / sinc); y = 0.5 * (p + np.sin(p) / sinc); return x, y
def mercator(cap):
    def f(lon, lat):
        l = np.radians(((np.asarray(lon) - SEAM) % 360)); p = np.radians(np.clip(lat, -cap, cap)); return l, np.arcsinh(np.tan(p))
    return f
def equirect(lon, lat): return np.radians(((np.asarray(lon) - SEAM) % 360)), np.radians(lat)
cap127 = math.degrees(math.atan(math.sinh(math.pi * 25200 / 43200)))  # Mercator cap giving a 12:7 canvas
CANDS = {'ALPMP v0.1 (16:9)': alpmp_forward(Y169), 'ALPMP-12:7 variant': alpmp_forward(Y127), 'Equal Earth': equal_earth,
         'Winkel Tripel': winkel_tripel, 'Mercator capped 85.05 deg': mercator(85.0511), f'Mercator capped {cap127:.2f} deg (12:7)': mercator(cap127),
         'Equirectangular': equirect}
# sample grid (cell centres, 1 deg), area weights cos(lat)
glon, glat = np.meshgrid(np.arange(SEAM + 0.5, SEAM + 360, 1.0), np.arange(-89.5, 90, 1.0)); wgt = np.cos(np.radians(glat))
# K01 coarse land mask (Old World envelope only)
land = None
try:
    from shapely.geometry import shape
    from shapely import contains_xy, union_all
    g = json.load(open(os.path.join(DATA, 'K01_coarse_geometry.json')))
    polys = [shape(f['geometry']) for f in g['features'] if f['kind'] == 'land_polygon']
    waters = [shape(f['geometry']) for f in g['features'] if f['kind'] == 'water_polygon']
    L = union_all(polys); Wt = union_all(waters) if waters else None
    ulon = np.where(glon < -56.34, glon + 360, glon)
    inenv = (ulon >= -56.34) & (ulon <= 209.92) & (glat >= -43) & (glat <= 83)
    lm = contains_xy(L, ulon, glat) | contains_xy(L, ulon - 360, glat) | contains_xy(L, ulon + 360, glat)
    if Wt is not None: lm &= ~(contains_xy(Wt, ulon, glat) | contains_xy(Wt, ulon - 360, glat) | contains_xy(Wt, ulon + 360, glat))
    land = lm & inenv; ocean = (~lm) & inenv
except Exception as ex:  # shapely missing: sphere-only metrics
    land_err = str(ex)
eps = 1e-4
def metrics(f):
    def P(lo, la): x, y = f(lo, la); return np.asarray(x, float), np.asarray(y, float)
    x0, y0_ = P(glon, glat)
    xe, ye = P(glon + eps, glat); xw, yw = P(glon - eps, glat); xn, yn = P(glon, np.minimum(glat + eps, 89.9999)); xs, ys = P(glon, glat - eps)
    h = np.radians(eps) * np.cos(np.radians(glat)); k = np.radians(eps)
    a11 = (xe - xw) / (2 * h); a21 = (ye - yw) / (2 * h); a12 = (xn - xs) / (2 * k); a22 = (yn - ys) / (2 * k)
    det = np.abs(a11 * a22 - a12 * a21); tr = a11 ** 2 + a12 ** 2 + a21 ** 2 + a22 ** 2
    disc = np.sqrt(np.maximum(tr * tr - 4 * det * det, 0)); smax = np.sqrt((tr + disc) / 2); smin = det / np.maximum(smax, 1e-300)
    valid = np.isfinite(det) & (det > 1e-12)
    anis = smax / np.maximum(smin, 1e-300); la = np.log(np.where(valid, det, 1.0))
    def stats(m):
        m = m & valid
        w = wgt[m]; lam = la[m] - np.average(la[m], weights=w)  # area scale relative to its own weighted mean
        return {'rms_log_anisotropy': float(np.sqrt(np.average(np.log(anis[m]) ** 2, weights=w))), 'rms_log_area_scale': float(np.sqrt(np.average(lam ** 2, weights=w))),
                'p95_anisotropy': float(np.quantile(anis[m], 0.95)), 'max_area_ratio': float(np.exp(lam.max() - lam.min()))}
    xs_all, ys_all = P(np.linspace(SEAM, SEAM + 360, 721)[:, None] * np.ones((1, 361)), np.ones((721, 1)) * np.linspace(-90, 90, 361)[None, :])
    width = float(np.nanmax(xs_all) - np.nanmin(xs_all)); height = float(np.nanmax(ys_all) - np.nanmin(ys_all))
    sphere = np.ones_like(glat, bool); out = {'aspect_w_h': width / height, 'canvas_at_43200_wide': [43200, round(43200 * height / width)], 'sphere': stats(sphere),
           'sphere_area_not_represented': float(wgt[~valid].sum() / wgt.sum())}
    if land is not None: out['oldworld_land'] = stats(land); out['oldworld_ocean'] = stats(ocean); out['objective_land'] = out['oldworld_land']['rms_log_anisotropy'] + 0.25 * out['oldworld_land']['rms_log_area_scale']
    return out
cmp_ = {n: metrics(f) for n, f in CANDS.items()}
qual = {'ALPMP v0.1 (16:9)': 'finite pole edges; seam -160 deg (cuts Alaska); LUT inverse; land-weighted warp', 'ALPMP-12:7 variant': 'as ALPMP; polar derivative refitted (D1=%.4f); not the packaged LUT aspect' % D1_127,
        'Equal Earth': 'equal area; pole lines; analytic forward, iterative inverse; curved meridians complicate tiling and picking', 'Winkel Tripel': 'compromise; no closed-form inverse (Newton); curved edges',
        'Mercator capped 85.05 deg': 'conformal; square canvas; extreme polar area inflation; drops polar caps', 'Equirectangular': 'baseline only'}
res = {'reproduction_MAP01': chk, 'frames_MAP02': map02, 'D1_16_9': D1_169, 'D1_12_7': D1_127, 'D1_12_7_positive': D1_127 > 0, 'mercator_cap_for_12_7_deg': cap127,
       'land_weighting': 'K01 Old World envelope coarse land polygons' if land is not None else 'unavailable: ' + land_err, 'candidates': cmp_, 'qualitative': qual, 'failures': fails,
       'limits': ['coarse land only; full-globe land weighting, palaeogeography, label density, tiling memory and picking benchmarks are G1-b/G2/G3 work', 'Python reference, not the C# runtime kernel']}
json.dump(res, open(os.path.join(B, 'projection_evaluation.json'), 'w', encoding='utf-8', newline='\n'), indent=1)
with open(os.path.join(D, 'projection_evaluation.md'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('# Projection evaluation G1-a (generated by tools/projection_eval.py)\n\nDesign-side reference. Not a ratification. Numbers recompute from package_v2.0 data.\n\n')
    f.write(f'## MAP-01 reproduction\n\n```\n{json.dumps(chk, indent=1)}\n```\n\n## MAP-02 frames\n\n```\n{json.dumps(map02, indent=1)}\n```\n\n')
    f.write(f'ALPMP polar derivative for 16:9 = {D1_169:.6f}; for ADR-050 12:7 = {D1_127:.6f} (positive: the construction admits both). Mercator cap giving 12:7 = {cap127:.2f} deg.\n\n')
    f.write('## Candidate metrics (area-weighted; area scale relative to each projection\'s own mean)\n\n| Candidate | Aspect | Canvas at 43,200 wide | Sphere RMS log anis. | Sphere RMS log area | Old-World land RMS log anis. | Old-World land RMS log area | Land objective | Sphere area not shown | Notes |\n|---|---:|---|---:|---:|---:|---:|---:|---:|---|\n')
    for n, m in cmp_.items():
        ol = m.get('oldworld_land', {}); f.write(f'| {n} | {m["aspect_w_h"]:.4f} | {m["canvas_at_43200_wide"][0]}x{m["canvas_at_43200_wide"][1]} | {m["sphere"]["rms_log_anisotropy"]:.3f} | {m["sphere"]["rms_log_area_scale"]:.3f} | {ol.get("rms_log_anisotropy", float("nan")):.3f} | {ol.get("rms_log_area_scale", float("nan")):.3f} | {m.get("objective_land", float("nan")):.3f} | {100 * m["sphere_area_not_represented"]:.1f}% | {qual.get(n, "")} |\n')
    f.write('\nLimits: ' + '; '.join(res['limits']) + '.\n')
print('MAP-01', 'pass' if not [x for x in fails if x.startswith('MAP-01')] else 'FAIL', f'roundtrip lon {chk["roundtrip_max_lon_deg"]:.2e} lat {chk["roundtrip_max_lat_deg"]:.2e}')
print('MAP-02', 'pass' if 'MAP-02 frames' not in fails else 'FAIL', map02)
for n, m in cmp_.items(): print(f'{n:40s} aspect {m["aspect_w_h"]:.4f} sphere anis {m["sphere"]["rms_log_anisotropy"]:.3f} area {m["sphere"]["rms_log_area_scale"]:.3f} land-obj {m.get("objective_land", float("nan")):.3f} lost {100 * m["sphere_area_not_represented"]:.1f}%')
sys.exit(1 if fails else 0)
