"""ALPMP v0.1 offline candidate and registered reference raster builder.
Requires numpy scipy geopandas shapely matplotlib basemap basemap-data pyogrio.
Optional argv[1]: Natural Earth admin-0 shapefile. Coarse data only; not final art.
"""
import sys,math,json
from pathlib import Path
import numpy as np
from scipy.ndimage import gaussian_filter
from scipy.integrate import cumulative_trapezoid
from shapely import contains_xy,union_all
from shapely.geometry import Polygon,LineString,mapping
import geopandas as gpd,pyogrio
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection,PolyCollection
from mpl_toolkits.basemap import Basemap
ROOT=Path(__file__).resolve().parent; DATA=ROOT/'data'; REF=ROOT/'references'; DATA.mkdir(exist_ok=True); REF.mkdir(exist_ok=True)
SEAM=-160.; W,H=43440,24435; OW,OH=4096,2160; CX,CY=88.3639,22.5726; K=math.pi/180
LONS=np.linspace(SEAM,SEAM+360,721); LATS=np.linspace(-90,90,721); LAM=(LONS-SEAM)*K
p0=math.pi/6; p1=math.pi/3; L=p1-p0; y0=math.asinh(math.tan(p0)); d0=1/math.cos(p0); s0=d0*math.tan(p0)
D1=(math.pi*H/W-y0-L*d0/2-L**2*s0/12)/(L/2+math.pi/2-p1)
def Y(lat):
 p=np.abs(np.asarray(lat,dtype=float))*K; t=np.clip((p-p0)/L,0,1)
 m=y0+L*(d0*(t**4/2-t**3+t)+L*s0*(t**4/4-2*t**3/3+t**2/2)+D1*(-t**4/2+t**3))
 return np.sign(lat)*np.where(p<=p0,np.arcsinh(np.tan(np.minimum(p,p0))),m+np.maximum(p-p1,0)*D1)
YGRID=Y(LATS)
NE=Path(sys.argv[1]) if len(sys.argv)>1 else Path(pyogrio.__file__).parent/'tests/fixtures/naturalearth_lowres/naturalearth_lowres.shp'
land=union_all(gpd.read_file(NE).to_crs(4326).geometry.values)
xx,yy=np.meshgrid(((LONS+180)%360)-180,LATS); mask=contains_xy(land,xx,yy).astype(float)
sm=gaussian_filter(mask[:,:-1],sigma=(16,10),mode=('nearest','wrap')); sm=np.column_stack((sm,sm[:,0]))
def smooth(t): t=np.clip(t,0,1); return t*t*(3-2*t)
amp=smooth((np.abs(LATS)-30)/18)*smooth((90-np.abs(LATS))/12); means=np.trapezoid(sm,LAM,axis=1)/(2*math.pi)
def make_x(a):
 d=1+a*amp[:,None]*(means[:,None]-sm); c=cumulative_trapezoid(d,LAM,axis=1,initial=0); return c*(2*math.pi/c[:,-1])[:,None]
def interp_x(lon,lat,grid):
 lo,la=np.broadcast_arrays(np.asarray(lon,dtype=float),np.asarray(lat,dtype=float)); turns=np.floor((lo-SEAM)/360); u=((lo-SEAM)%360)*2; v=(np.clip(la,-90,90)+90)*4
 i=np.minimum(u.astype(int),719); j=np.minimum(v.astype(int),719); a=u-i; b=v-j
 return (1-b)*((1-a)*grid[j,i]+a*grid[j,i+1])+b*((1-a)*grid[j+1,i]+a*grid[j+1,i+1])+turns*2*math.pi
sslon,sslat=np.meshgrid(np.arange(-179.25,180,1.5),np.arange(-79.25,80,1.5)); ssland=contains_xy(land,sslon,sslat); eps=.001
def metric(g):
 xlon=(interp_x(sslon+eps,sslat,g)-interp_x(sslon-eps,sslat,g))/(2*eps*K*np.cos(sslat*K)); xlat=(interp_x(sslon,sslat+eps,g)-interp_x(sslon,sslat-eps,g))/(2*eps*K); ylat=(Y(sslat+eps)-Y(sslat-eps))/(2*eps*K)
 det=xlon*ylat; tr=xlon*xlon+xlat*xlat+ylat*ylat; disc=np.sqrt(np.maximum(tr*tr-4*det*det,0)); ratio=(tr+disc)/(2*det); q=np.log(ratio); a=np.abs(np.log(det)); w=np.cos(sslat*K)
 def calc(m): return {'rms_log_anisotropy':float(np.sqrt(np.average(q[m]**2,weights=w[m]))),'rms_log_area_scale':float(np.sqrt(np.average(a[m]**2,weights=w[m]))),'median_anisotropy':float(np.median(ratio[m]))}
 return {'land':calc(ssland),'ocean':calc(~ssland)}
options=[]
for a in [0,.1,.2,.3,.4,.5,.6,.7]:
 m=metric(make_x(a)); options.append({'alpha':a,**m,'objective':m['land']['rms_log_anisotropy']+.25*m['land']['rms_log_area_scale']})
selected=min(options,key=lambda d:d['objective']); ALPHA=selected['alpha']; XGRID=make_x(ALPHA)
np.savez_compressed(DATA/'projection_lut.npz',lon=LONS,lat=LATS,x=XGRID,y=YGRID,alpha=ALPHA,seam=SEAM)
def forward(lon,lat): return interp_x(lon,lat,XGRID),Y(lat)
def inverse(x,y):
 x,y=np.broadcast_arrays(np.asarray(x,dtype=float),np.asarray(y,dtype=float)); flatx=x.ravel(); flaty=y.ravel(); lo=np.full_like(flaty,-90.); hi=np.full_like(flaty,90.)
 for _ in range(43):
  mid=(lo+hi)/2; m=Y(mid)<flaty; lo=np.where(m,mid,lo); hi=np.where(m,hi,mid)
 lat=(lo+hi)/2; lon=np.empty_like(lat)
 for n,(a,b) in enumerate(zip(flatx,lat)):
  k=np.floor(a/(2*math.pi)); z=a-k*2*math.pi; v=(b+90)*4; j=int(np.clip(np.floor(v),0,719)); frac=v-j; row=(1-frac)*XGRID[j]+frac*XGRID[j+1]; lon[n]=np.interp(z,row,LONS)+360*k
 return lon.reshape(x.shape),lat.reshape(x.shape)
rng=np.random.default_rng(414); a=rng.uniform(SEAM,SEAM+360,3000); b=rng.uniform(-89.999,89.999,3000); x,y=forward(a,b); a1,b1=inverse(x,y)
report={'candidate':'ALPMP v0.1','selected_alpha':ALPHA,'seam_deg':SEAM,'polar_derivative':D1,'aspect':float(2*math.pi/(Y(90)-Y(-90))),'min_horizontal_derivative':float(np.min(np.diff(XGRID,axis=1)/np.diff(LAM))), 'min_vertical_sample_derivative':float(np.min(np.diff(YGRID)/(np.diff(LATS)*K))),'roundtrip_max_lon_deg':float(np.max(abs(a1-a))), 'roundtrip_max_lat_deg':float(np.max(abs(b1-b))), 'sweep':options,'limitations':['Land mask is coarse bundled Natural Earth, unknown vintage; diagnostic samples exclude |latitude| >=80.','Not equal-area or conformal outside ±30 degrees; not final optimum.','Poles are finite edges; physical pole has no unique longitude.','Seam crosses Alaska; seam-safe canonical geometry required.','Spherical distortion diagnostics, not ellipsoidal geodesic truth.']}
(DATA/'projection_validation.json').write_text(json.dumps(report,indent=2))
cx,cy=forward(CX,CY); ratio=OW/OH
lo,la=np.meshgrid(np.linspace(-42,198,481),np.linspace(-43,83,253)); fx,fy=forward(lo,la); x0,x1=float(fx.min()),float(fx.max()); ya,yb=float(fy.min()),float(fy.max()); mx,my=(x0+x1)/2,(ya+yb)/2; hx=max((x1-x0)/2,(yb-ya)/2*ratio); hy=hx/ratio
frames=[('K01',None,(mx-hx,my-hy,mx+hx,my+hy))]
for z in range(3,12):
 hw=math.pi*(OW/6)/(256*2**z); hh=math.pi*(OH/6)/(256*2**z); frames.append((f'K{z-1:02d}',z,(float(cx-hw),float(cy-hh),float(cx+hw),float(cy+hh))))
manifest=[]
for name,z,(xmin,ymin,xmax,ymax) in frames:
 v=np.linspace(0,1,401); ex=np.r_[xmin+(xmax-xmin)*v,np.full_like(v,xmax),xmax-(xmax-xmin)*v,np.full_like(v,xmin)]; ey=np.r_[np.full_like(v,ymin),ymin+(ymax-ymin)*v,np.full_like(v,ymax),ymax-(ymax-ymin)*v]; elo,ela=inverse(ex,np.clip(ey,Y(-90),Y(90))); bounds=(float(elo.min()),float(ela.min()),float(elo.max()),float(ela.max()))
 item={'id':name,'z_reference':z,'projection_extent_rad':[xmin,ymin,xmax,ymax],'geographic_envelope_unwrapped_deg':bounds,'width_px':OW,'height_px':OH,'pixel_to_x_y':[(xmax-xmin)/OW,0,xmin,0,-(ymax-ymin)/OH,ymax],'reference_only':True,'frame_boundary_unwrapped_lonlat':[[float(u),float(w)] for u,w in zip(elo,ela)]}; manifest.append(item)
(DATA/'frames.json').write_text(json.dumps(manifest,indent=1))
for idx,item in enumerate(manifest):
 name=item['id']; z=item['z_reference']; xmin,ymin,xmax,ymax=item['projection_extent_rad']; west,south,east,north=item['geographic_envelope_unwrapped_deg']; print('render',name,(west,south,east,north),flush=True)
 west-=.1; east+=.1; south=max(-89.9,south-.1); north=min(89.9,north+.1)
 if east-west>359.8: east=west+359.8
 res='l' if idx<3 else 'i'; bmap=Basemap(projection='cyl',llcrnrlon=west,llcrnrlat=south,urcrnrlon=east,urcrnrlat=north,resolution=res,area_thresh=0)
 fig=plt.figure(figsize=(OW/160,OH/160),dpi=160,facecolor='#a9c4ce'); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(xmin,xmax); ax.set_ylim(ymin,ymax); ax.set_axis_off()
 def xy(ar):
  ar=np.asarray(ar,dtype=float); xx,yy=forward(ar[:,0],ar[:,1]); return np.column_stack((xx,yy))
 lp=[]; wp=[]; geoms=[]
 for (xs,ys),typ in zip(bmap.coastpolygons,bmap.coastpolygontypes):
  ar=np.column_stack((xs,ys)); (wp if typ in (2,4) else lp).append(xy(ar))
  if len(ar)>=4:
   poly=Polygon(ar); poly=poly if poly.is_valid else poly.buffer(0)
   if not poly.is_empty: geoms.append({'kind':'water_polygon' if typ in (2,4) else 'land_polygon','geometry':mapping(poly)})
 if lp: ax.add_collection(PolyCollection(lp,facecolors='#eee4c9',edgecolors='#8c8872',linewidths=.35))
 elif contains_xy(land,((west+east)/2+180)%360-180,(south+north)/2): fig.patch.set_facecolor('#eee4c9')
 if wp: ax.add_collection(PolyCollection(wp,facecolors='#a9c4ce',edgecolors='#7d9da4',linewidths=.3))
 rivers=bmap.drawrivers(ax=ax,linewidth=.01); segs=rivers.get_segments(); rivers.remove(); ax.add_collection(LineCollection([xy(a) for a in segs if len(a)>1],colors='#6295a7',linewidths=.65 if z and z>=7 else .3,alpha=.92)); geoms.extend({'kind':'river_centerline','geometry':mapping(LineString(a))} for a in segs if len(a)>1)
 if idx<7:
  c=bmap.drawcountries(ax=ax,linewidth=.01); segs=c.get_segments(); c.remove(); ax.add_collection(LineCollection([xy(a) for a in segs if len(a)>1],colors='#92766a',linewidths=.36)); geoms.extend({'kind':'country_boundary','geometry':mapping(LineString(a))} for a in segs if len(a)>1)
 ax.set_xlim(xmin,xmax); ax.set_ylim(ymin,ymax); ax.set_aspect("auto"); ax.set_axis_off()
 ax.plot(cx,cy,marker='+',color='#9b473b',markersize=8,markeredgewidth=.9,zorder=10)
 if idx<len(manifest)-1:
  nx0,ny0,nx1,ny1=manifest[idx+1]['projection_extent_rad']; ax.add_patch(plt.Rectangle((nx0,ny0),nx1-nx0,ny1-ny0,fill=False,edgecolor='#9b473b',linewidth=.9,zorder=11))
 ax.text(.008,.99,f'{name} | REGISTERED COARSE REFERENCE — NOT FINAL ART',transform=ax.transAxes,va='top',fontsize=10,color='#493d31',bbox={'facecolor':'#f3e8ce','edgecolor':'none','alpha':.9,'pad':4}); ax.text(.008,.012,'Bundled Basemap coastline / hydrography / boundaries; vintage unknown. No OSM, DEM or local urban geometry.',transform=ax.transAxes,fontsize=8,color='#493d31',bbox={'facecolor':'#f3e8ce','edgecolor':'none','alpha':.9,'pad':3})
 fig.savefig(REF/f'{name}_registered_reference.png',dpi=160); plt.close(fig)
 (DATA/f'{name}_coarse_geometry.json').write_text(json.dumps({'coordinate_convention':'WGS84 lon/lat degrees; unwrapped if crossing antimeridian','source':'bundled Basemap data, vintage unknown','features':geoms},separators=(',',':')))
 item['feature_counts']={k:sum(g['kind']==k for g in geoms) for k in ['land_polygon','water_polygon','river_centerline','country_boundary']}
(DATA/'frames.json').write_text(json.dumps(manifest,indent=1))
print('complete',report['selected_alpha'],report['roundtrip_max_lon_deg'],flush=True)
