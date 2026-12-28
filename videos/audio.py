"""Voz (Supertonic 3) + efectos sintetizados. Uso: python audio.py <carpeta_video> <carpeta_modelo> [voz 0-9]"""
import sys,json,re,numpy as np,soundfile as sf
import voz
d,m=sys.argv[1:3]; sid=int(sys.argv[3]) if len(sys.argv)>3 else 5; k=voz.carga(m); SR=k.sample_rate
G=json.load(open(d+'/guion.json')); t=.25; parts=[]; T=[]
for g in G:
    start=t; caps=[]
    for s in re.findall(r'[^.?!]+[.?!]+',g['txt']):
        a=voz.expresiva(k,s.strip().replace('Tamir','Tamír'),sid)
        nz=np.where(np.abs(a)>.012)[0]; a=a[max(0,nz[0]-int(.02*SR)):nz[-1]+int(.08*SR)]; a=a*(.09/np.sqrt(np.mean(a**2)))
        L=len(a)/SR; parts.append((t,a)); ch=[]; cur=[]
        for w in s.split():
            cur.append(w)
            if len(' '.join(cur))>=15 or w[-1] in ',:.?!': ch.append(' '.join(cur)); cur=[]
        if cur: ch.append(' '.join(cur))
        n=sum(len(c)+3 for c in ch); x=t
        for c in ch:
            q=L*(len(c)+3)/n; caps.append([round(x,3),round(x+q,3),c]); x+=q
        t+=L+.07
    t+=.22; T.append(dict(id=g['id'],a=round(start,3),b=round(t,3),caps=caps))
total=t+1.2; T[-1]['b']=round(total,3)
N=int(total*SR); v=np.zeros(N); f=np.zeros(N); rng=np.random.default_rng(4)
for s,a in parts: i=int(s*SR); a=a[:N-i]; v[i:i+len(a)]+=a
def add(s,x,g):
    i=int(s*SR); x=x[:max(0,N-i)]; f[i:i+len(x)]+=x*g
def lp(x,a):
    X=np.fft.rfft(x); q=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X/(1+(q/a)**2),len(x))
def boom():
    u=np.arange(int(1.8*SR))/SR; return lp(rng.normal(size=len(u)),260)*np.exp(-u*3)*3+np.sin(2*np.pi*(38*u+9*(1-np.exp(-u*9))))*np.exp(-u*3.2)
def whoosh(l=.9):
    u=np.arange(int(l*SR))/SR; return lp(rng.normal(size=len(u)),1100)*np.sin(np.pi*u/l)**2
def ping():
    u=np.arange(int(.7*SR))/SR; return np.sin(2*np.pi*1180*u)*np.exp(-u*8)
S={x['id']:x for x in T}; at=lambda i,p:S[i]['a']+p*(S[i]['b']-S[i]['a'])
for x in T[1:]: add(x['a']-.3,whoosh(.6),.25)
for j in range(5): add(S['radar']['a']+.3+j*1.5,ping(),.06)
add(at('campo',.8),boom(),.35); add(at('disparo',.42),whoosh(1.8),1.0); add(at('impacto',.68),boom(),.6)
u=np.arange(N)/SR; dr=sum(np.sin(2*np.pi*h*u+p)*(1+.4*np.sin(2*np.pi*.07*u+p)) for h,p in((55,0),(82.5,1),(110.3,2),(164.8,4)))/4
f+=dr*.05*np.minimum(1,u/2)*np.minimum(1,(total-u)/1.2)
mix=np.tanh((v/np.abs(v).max()*.8+f)*1.05); sf.write(d+'/audio.wav',mix*.92,SR)
json.dump(dict(total=total,scenes=T),open(d+'/tiempos.json','w'),ensure_ascii=False,indent=1); print(total,[(x['id'],x['a']) for x in T])
