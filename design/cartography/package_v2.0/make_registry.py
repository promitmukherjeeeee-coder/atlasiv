import json,csv,math,html
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
R=Path(__file__).resolve().parent; D=R/'data'
# Publicly documented reference point; coordinates refer to the selected feature, not its footprint.
points=[('Salt Lake Stadium','SPORT.STADIUM','signature_candidate',22.56904,88.40902,'way/28223030','https://mapcarta.com/W28223030'),('Victoria Memorial','CULT.MEMORIAL','signature_candidate',22.54496,88.34255,'way/36165294','https://mapcarta.com/W36165294'),('Howrah Bridge','TRANS.BRIDGE','signature_candidate',22.58509,88.3468,'way/325369042','https://mapcarta.com/W325369042'),('Dakshineswar Kali Temple','REL.TEMPLE','signature_candidate',22.65486,88.35754,'way/291865633','https://mapcarta.com/W291865633'),('Belur Math','REL.MONASTERY','signature_candidate',22.6324,88.35641,'way/356008793','https://mapcarta.com/W356008793'),('Howrah Station','TRANS.RAIL_TERMINAL','signature_candidate',22.5829,88.3428,'node/3321321335','https://mapcarta.com/Howrah_Station'),('Science City','CULT.SCIENCE_CENTRE','signature_candidate',22.54004,88.39601,'way/187721429','https://mapcarta.com/W187721429'),('Salt Lake Stadium metro station','TRANS.METRO_STATION','standard_candidate',22.57311,88.40308,'','https://en.wikipedia.org/wiki/Salt_Lake_Stadium_metro_station'),('Sealdah Station reference','TRANS.RAIL_TERMINAL','major_candidate',22.56642,88.37002,'','https://mapcarta.com/14859532')]
features=[]
for name,cls,rank,lat,lon,osm,url in points:
 features.append({'type':'Feature','geometry':{'type':'Point','coordinates':[lon,lat]},'properties':{'name':name,'functional_class':cls,'display_significance_proposed':rank,'osm_reference':osm,'source':url,'date_status':'public reference consulted 2026-11-30; not validated at target 2025-12-31','geometry_status':'point only; not surveyed footprint','wonder_status':'not assessed'}})
(D/'kolkata_control_points.geojson').write_text(json.dumps({'type':'FeatureCollection','features':features},indent=2))
more=[('Vidyasagar Setu','TRANS.BRIDGE','signature_candidate','cable-stayed bridge; footprint and alignment pending'),('Vivekananda Setu','TRANS.BRIDGE','signature_candidate','road/rail truss'),('Nivedita Setu','TRANS.BRIDGE','major_candidate','extradosed road crossing; separate from Vivekananda'),('Eden Gardens','SPORT.STADIUM','signature_candidate','cricket stadium; do not use heritage as function'),('Fort William','DEF.FORT','signature_candidate','fortification footprint'),('Writers’ Building','GOV.ADMIN','signature_candidate','historic administrative building; current use verify'),('Raj Bhavan','GOV.RESIDENCE','signature_candidate','official residence'),('St Paul’s Cathedral','REL.CHURCH','signature_candidate','cathedral'),('Indian Museum','CULT.MUSEUM','signature_candidate','museum'),('National Library','CULT.LIBRARY','signature_candidate','library'),('Marble Palace','CULT.HISTORIC_RESIDENCE','signature_candidate','historic residence; verify public function'),('Shaheed Minar','CULT.MEMORIAL','signature_candidate','commemorative monument'),('Biswa Bangla Gate','CULT.OBSERVATION','signature_candidate','observation/visitor landmark'),('Netaji Subhas Chandra Bose Airport','TRANS.AIRPORT','major_candidate','runway polygon and airport campus'),('Kolkata Dock System','TRANS.PORT','major_candidate','port complex; multiple docks'),('Haldia Dock Complex','TRANS.PORT','major_candidate','K07 candidate, not K09'),('Jadavpur University','EDU.UNIVERSITY','major_candidate','campus; separate institution record'),('University of Calcutta','EDU.UNIVERSITY','major_candidate','multi-site institution; do not draw one false footprint'),('Bose Institute','SCI.RESEARCH','major_candidate','research campus; verify site'),('Indian Statistical Institute','SCI.RESEARCH','major_candidate','research institute and educational function'),('Maidan','REC.PARK','major_candidate','open public grounds; area'),('Eco Park','REC.PARK','major_candidate','park and water body'),('East Kolkata Wetlands','ENV.WETLAND','protected_area','not building; Ramsar status; fisheries and agriculture overlay'),('Acharya Jagadish Chandra Bose Indian Botanic Garden','ENV.BOTANIC_GARDEN','major_candidate','botanic garden; land-use and conservation'),('Salt Lake Sector V','ECON.COMMERCIAL_DISTRICT','district_candidate','functional district, not one building'),('New Town','SETTLEMENT.PLANNED','settlement_candidate','settlement/urban morphology, not one building')]
with (D/'feature_registry.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['name','proposed_function_id','proposed_significance','latitude','longitude','osm_reference','source','geometry_status','notes'])
 for name,cls,rank,lat,lon,osm,url in points:w.writerow([name,cls,rank,lat,lon,osm,url,'reference point verified; footprint pending','no wonder designation; target-date validation pending'])
 for name,cls,rank,notes in more:w.writerow([name,cls,rank,'','','','','candidate; geometry not acquired',notes])
# K09 control overlay using exact local Mercator strip. No synthetic source geometry.
frame=json.loads((D/'frames.json').read_text())[-1]; xmin,ymin,xmax,ymax=frame['projection_extent_rad']; W,H=4096,2160
im=Image.new('RGBA',(W,H)); draw=ImageDraw.Draw(im); font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',28)
for i,(name,cls,rank,lat,lon,osm,url) in enumerate(points,1):
 x=(math.radians(lon+160)-xmin)/(xmax-xmin)*W;y=(ymax-math.asinh(math.tan(math.radians(lat))))/(ymax-ymin)*H
 draw.ellipse((x-8,y-8,x+8,y+8),fill='#a04437',outline='#fff2d8',width=2); draw.text((x+12,y-15),str(i),font=font,fill='#4c3425',stroke_width=2,stroke_fill='#f3e8ce')
im.save(R/'references/K09_control_points_overlay.png')
# Standardised glyph library: single functional silhouette; significance modifiers separate.
icons={
'STADIUM': '<ellipse cx="16" cy="16" rx="12" ry="8"/><ellipse cx="16" cy="16" rx="7" ry="4"/><path d="M16 8v4m0 8v4"/>',
'BRIDGE':'<path d="M3 22h26M6 22V12m20 10V12M6 12l10 10 10-10M6 12h20M10 12v10m12-10v10"/>',
'RAIL_TERMINAL':'<rect x="8" y="5" width="16" height="20" rx="3"/><path d="M8 13h16M12 25l-4 4m12-4 4 4"/><circle cx="12" cy="21" r="1"/><circle cx="20" cy="21" r="1"/>',
'METRO_STATION':'<rect x="5" y="5" width="22" height="22" rx="4"/><path d="M9 22V10l7 8 7-8v12"/>',
'AIRPORT':'<path d="M16 3v25m0-12L4 21v-3l12-9 12 9v3l-12-5m-6 11 6-3 6 3"/>',
'PORT':'<circle cx="16" cy="6" r="3"/><path d="M16 9v18M9 13h14M4 18c0 7 6 10 12 10s12-3 12-10M4 18l4 4m20-4-4 4"/>',
'TEMPLE':'<path d="M3 26h26M6 26V15h20v11M4 15l5-5 5 5m4 0 5-5 5 5M12 15V9l4-6 4 6v6M14 26v-6h4v6"/>',
'MONASTERY':'<path d="M4 26h24M6 26V12h20v14M4 12l12-7 12 7M11 26v-8h10v8"/><path d="M9 15h2m10 0h2"/>',
'CHURCH':'<path d="M4 27h24M7 27V14l9-6 9 6v13M16 8V2M12 5h8M13 27v-9h6v9"/>',
'MEMORIAL':'<path d="M4 27h24M7 23h18M12 23l2-17 2-3 2 3 2 17M9 25h14"/>',
'MUSEUM':'<path d="M3 10l13-6 13 6H3M5 25h22M3 28h26M8 12v11m8-11v11m8-11v11"/>',
'SCIENCE_CENTRE':'<path d="M13 4h6m-5 0v9L6 25q-1 3 3 3h14q4 0 3-3l-8-12V4M10 20h12"/><circle cx="17" cy="23" r="1"/>',
'LIBRARY':'<path d="M16 9c-4-4-9-4-13-2v19c4-2 9-2 13 1 4-3 9-3 13-1V7c-4-2-9-2-13 2v18M7 12l5 1m-5 5 5 1m8-6 5-1m-5 7 5-1"/>',
'UNIVERSITY':'<path d="M2 11l14-7 14 7-14 7zM7 14v9q9 6 18 0v-9M29 12v10"/>',
'RESEARCH':'<path d="M10 4h10m-8 0v9l-7 11h22l-7-11V4M9 19h14"/><circle cx="16" cy="21" r="1.5"/>',
'ADMIN':'<path d="M3 10l13-6 13 6M4 11h24M7 13v12m6-12v12m6-12v12m6-12v12M3 27h26"/><path d="M16 4V1h7"/>',
'RESIDENCE':'<path d="M3 27h26M6 27V13h20v14M3 13l13-8 13 8M13 27v-8h6v8M9 17h2m10 0h2"/>',
'FORT':'<path d="M4 27V8h5v4h5V8h5v4h5V8h4v19M4 27h24M13 27v-8h6v8"/>',
'HOSPITAL':'<rect x="4" y="4" width="24" height="24" rx="2"/><path d="M16 9v14M9 16h14"/>',
'FACTORY':'<path d="M3 27V14l9-6v7l8-6v7h9v11zM23 16V4h4v12M7 21h3m4 0h3m4 0h3"/>',
'WAREHOUSE':'<path d="M3 27V11l13-6 13 6v16zM9 27V15h14v12M9 19h14m-14 4h14"/>',
'MINE':'<path d="M6 6l20 20M3 15q3-12 15-12M26 6L6 26M14 3q12 0 15 12"/>',
'POWER':'<path d="M18 2L6 18h9l-2 12 13-17h-9z"/>',
'WATER':'<path d="M16 3C10 12 6 16 6 21a10 10 0 0 0 20 0C26 16 22 12 16 3Z"/>',
'PARK':'<path d="M16 3 6 14h5l-7 8h24l-7-8h5L16 3M16 22v7"/>',
'AQUACULTURE':'<path d="M3 16q10-12 20 0Q13 28 3 16Zm20 0 6-6v12z"/><circle cx="9" cy="15" r="1"/>',
'OBSERVATION':'<path d="M5 27h22M16 27V10M8 10h16M6 7h20M10 7V3h12v4"/>',
'COMMERCIAL':'<path d="M4 28V10h24v18M3 10l4-6h18l4 6M9 28v-9h14v9M4 15h24"/>'}
# render sheet with labels; glyphs intentionally visual candidates, not final game art.
labels=list(icons); cols=4; rows=(len(labels)+cols-1)//cols; ww=960; hh=100+rows*100+110
svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{ww}" height="{hh}" viewBox="0 0 {ww} {hh}"><rect width="100%" height="100%" fill="#f3e8ce"/><text x="28" y="38" font-family="Georgia" font-size="24" fill="#514536">ATLASIV · Functional Cartographic Glyphs</text><text x="28" y="64" font-family="Georgia" font-size="14" fill="#514536">Candidate reusable symbol sheet · function independent of significance</text>']
for i,key in enumerate(labels):
 x=28+(i%cols)*234;y=90+(i//cols)*100; svg.append(f'<g transform="translate({x+8},{y+6}) scale(1.35)" fill="none" stroke="#514536" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{icons[key]}</g><text x="{x+61}" y="{y+31}" font-family="Georgia" font-size="13" fill="#514536">{html.escape(key.replace("_"," ").title())}</text>')
base=90+rows*100
svg.append(f'<path d="M28 {base}H930" stroke="#a58e6b"/><text x="28" y="{base+22}" font-family="Georgia" font-size="16" fill="#514536">Separate significance frames (same primary glyph)</text>')
for i,(n,shape) in enumerate([('Standard',''),('Major','<circle cx="16" cy="16" r="15"/>'),('Signature','<path d="M16 0 32 16 16 32 0 16Z"/>'),('Great work','<circle cx="16" cy="16" r="15"/><circle cx="16" cy="16" r="13"/>')]):
 x=28+i*234;y=base+34; svg.append(f'<g transform="translate({x},{y}) scale(1.2)" fill="none" stroke="#92713c" stroke-width="1.15">{shape}</g><g transform="translate({x+8},{y+8}) scale(.7)" fill="none" stroke="#514536" stroke-width="1.8">{icons["STADIUM"]}</g><text x="{x+49}" y="{y+23}" font-family="Georgia" font-size="13" fill="#514536">{n}</text>')
svg.append('</svg>');(R/'functional_symbol_sheet.svg').write_text(''.join(svg))
(D/'functional_glyph_paths.json').write_text(json.dumps(icons,indent=2))
