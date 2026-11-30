"""Network-connected machine: stage *user-supplied dated* OSM PBF extracts.
Requires osmium-tool. This is a clipping/inventory helper, not a complete GIS pipeline.
Use dated extracts for the chosen target date; do not combine inconsistent snapshots.
"""
import argparse, json, pathlib, subprocess, hashlib
p=argparse.ArgumentParser();p.add_argument('--pbf',nargs='+',required=True);p.add_argument('--snapshot-date',required=True);p.add_argument('--output',default='osm_stage');a=p.parse_args()
r=pathlib.Path(__file__).resolve().parent; out=pathlib.Path(a.output);out.mkdir(parents=True,exist_ok=True)
paths=[pathlib.Path(x).resolve() for x in a.pbf]
for x in paths:
 if not x.is_file():raise SystemExit(f'Missing input: {x}')
def sha(x):
 h=hashlib.sha256()
 with open(x,'rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
 return h.hexdigest()
# Multiple overlapping PBFs need a proper same-date merge; osmium merge deduplicates identical objects. Verify complete relations and source coverage after extract.
merged=paths[0]
if len(paths)>1:
 merged=out/'merged.osm.pbf'; subprocess.run(['osmium','merge',*[str(x) for x in paths],'-o',str(merged),'--overwrite'],check=True)
frames=json.loads((r/'data/frames.json').read_text()); records=[]
for f in frames[3:]: # K04–K10 detailed only; K01–K03 use generalized Natural Earth
 w,s,e,n=f['geographic_envelope_unwrapped_deg']; pad=.05; bbox=f'{w-pad},{s-pad},{e+pad},{n+pad}'; dest=out/(f['id']+'.osm.pbf')
 subprocess.run(['osmium','extract','-b',bbox,'-s','smart','-o',str(dest),'--overwrite',str(merged)],check=True)
 # Geographic data remains WGS84. Verify relations and edges; export with QGIS/GDAL/pyosmium using explicit thematic schema.
 records.append({'fixture':f['id'],'bbox_with_guard':bbox,'path':str(dest),'sha256':sha(dest),'snapshot_date_claimed_by_operator':a.snapshot_date,'geometry_status':'extract only; completeness and date unvalidated'})
(out/'ingest_inventory.json').write_text(json.dumps({'source_files':[{'path':str(x),'sha256':sha(x)} for x in paths],'records':records,'attribution':'© OpenStreetMap contributors (ODbL), openstreetmap.org/copyright'},indent=2))
