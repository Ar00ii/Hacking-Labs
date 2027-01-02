"""Extrae fotogramas de imagen real segun montaje.json. Uso: python clips.py <carpeta_video> <video_fuente>
Si el clip trae "arch", la fuente es una carpeta y el archivo empieza en el segundo "desde" de la pelicula."""
import sys,json,subprocess,os,glob
d,src=sys.argv[1:3]; P=json.load(open(d+'/montaje.json')); T={s['id']:s for s in json.load(open(d+'/tiempos.json'))['scenes']}; R=[]; J=[]
for i,k in enumerate(P['clips']):
    s=T[k['escena']]; t=next((c[0] for c in s['caps'] if c[2].startswith(k['texto'])),None)
    assert t is not None,(k['texto'],[c[2] for c in s['caps']])
    t-=k.get('antes',0); o=f'{d}/clips/{i}'; os.makedirs(o,exist_ok=True); [os.remove(f) for f in glob.glob(o+'/*.jpg')]
    H=k.get('alto',P.get('alto',330)); N=lambda n:round(H*n/660)*2  # altura de trabajo: 330 en material antiguo, 1006 en HD
    f=(f"setpts=(PTS-STARTPTS)/{k.get('vel',1)},fps=30,{k.get('pre',P.get('pre',''))}crop={k.get('recorte',P.get('recorte','444:330:18:14'))},scale=-2:{H},hqdn3d=3:2:4:3,eq=contrast=1.12:saturation=1.1,split[a][b];[a]crop={N(186)}:{H},scale=108:192,boxblur=8:3,scale=1080:1920:flags=bicubic,eq=brightness=-.16[bg];"
       f"[b]crop={N(354)}:{H}:(iw-{N(354)})*{k['x']}:0,scale=1080:1006:flags=lanczos,unsharp=5:5:.6,noise=alls=7:allf=t[fg];[bg][fg]overlay=0:320")
    pre=f"setpts=(PTS-STARTPTS)/{k.get('vel',1)},fps=30,{k.get('pre',P.get('pre',''))}hqdn3d=3:2:4:3,eq=contrast=1.08:saturation=1.1"
    if k.get('modo')=='lleno': # vertical a pantalla completa
        f=pre+f",crop=ih*9/16:ih:(iw-ih*9/16)*{k['x']}:0,scale=1080:1920:flags=lanczos,unsharp=5:5:.7,noise=alls=6:allf=t"
    if k.get('modo')=='mar': # el cielo y el mar del propio plano se prolongan hasta llenar la pantalla
        a=k.get('ancho',.6); y=k.get('y',430); m=f"iw*{a}"; h=f"trunc(1080*ih/(iw*{a})/2)*2"; HF=k['hf']
        f=(pre+f",crop={m}:ih:(iw-{m})*{k['x']}:0,scale=1080:{HF}:flags=lanczos,unsharp=5:5:.6,split=3[a][b][c];"
           f"[a]crop=1080:50:0:0,vflip,scale=1080:{y+80},boxblur=40:4[u];[b]crop=1080:110:0:ih-110,vflip,scale=1080:{1920-y-HF+80},boxblur=10:3[d];"
           f"color=black:1080x1920:r=30[z];[z][u]overlay=0:0:shortest=1[z1];[z1][d]overlay=0:{y+HF-80}[z2];"
           f"[c]format=yuva420p,geq=lum='p(X,Y)':cb='p(X,Y)':cr='p(X,Y)':a='255*min(1,min(Y/80,({HF}-1-Y)/80))'[e];[z2][e]overlay=0:{y},noise=alls=6:allf=t,trim=start_frame=1,setpts=PTS-STARTPTS")
    J.append((o,subprocess.Popen(['ffmpeg','-y','-v','error','-ss',str(k['ss']-k.get('desde',0)),'-t',str(k['dur']*k.get('vel',1)+1),'-i',src+'/'+k['arch'] if 'arch' in k else src,'-an','-filter_complex',f,'-q:v','3',o+'/%04d.jpg'])))
    R.append(dict(dir=str(i),t0=round(t,3),t1=round(t+k['dur'],3),credito=k.get('credito',P.get('credito')),**({'modo':k['modo']} if 'modo' in k else {})))
for (o,p),r in zip(J,R): assert p.wait()==0; r['n']=len(glob.glob(o+'/*.jpg'))
json.dump(R,open(d+'/clips.json','w'),ensure_ascii=False,indent=1); print(R)
