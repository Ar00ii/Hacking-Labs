# mosaico.py nombre W,S,E,N(lonlat) epsg res(m) meses tiles...  -> nombre.jpg (mediana de escenas despejadas)
import sys,json,numpy as np,rasterio,concurrent.futures as cf
from rasterio.vrt import WarpedVRT
from rasterio.warp import transform_bounds
from rasterio.transform import from_origin
from rasterio.enums import Resampling
from PIL import Image
nom,bb,ep,res,me,nd,k=sys.argv[1:8];T=sys.argv[8:];W,S,E,N=map(float,bb.split(','));res=float(res);me=set(map(int,me.split(',')));nd=float(nd);k=int(k)
x0,y0,x1,y1=transform_bounds('EPSG:4326','EPSG:'+ep,W,S,E,N);w=int((x1-x0)/res);h=int((y1-y0)/res);tr=from_origin(x0,y1,res,res)
def lee(p):
    try:
        with rasterio.Env(GDAL_DISABLE_READDIR_ON_OPEN='EMPTY_DIR',GDAL_HTTP_TIMEOUT='25',GDAL_HTTP_MAX_RETRY='2'):
            with rasterio.open('/vsicurl/https://sentinel-cogs.s3.us-west-2.amazonaws.com/'+p+'TCI.tif') as s:
                with WarpedVRT(s,crs='EPSG:'+ep,transform=tr,width=w,height=h,resampling=Resampling.bilinear,nodata=0) as v: return v.read()
    except Exception as e: print(p[-30:],str(e)[:90]);return None
P=[]
for t in T:
    q=[r for r in json.load(open(t+'.json')) if r[1]<nd and int(r[2].split('/')[5])in me];P+=[r[2] for r in q[:k]]
with cf.ThreadPoolExecutor(8) as e: A=[a for a in e.map(lee,P) if a is not None]
A=np.stack(A).astype('float32');A[np.repeat((A.max(1)<2)[:,None],3,1)]=np.nan
m=np.nan_to_num(np.nanmedian(A,0)) if len(A)>1 else np.nan_to_num(A[0]);Image.fromarray(m.clip(0,255).astype('uint8').transpose(1,2,0)).save(nom+'.png');print(nom,w,h,len(A),'vacio %.3f'%(m.max(0)<2).mean(),(x0,y0,x1,y1))
