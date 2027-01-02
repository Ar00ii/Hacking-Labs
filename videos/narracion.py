"""Ajusta el video a una narracion ya grabada: alinea el guion con el audio y mezcla efectos (efectos.json).
Uso: python narracion.py <carpeta_video> <narracion.wav mono 44100> <reconocedor_nemo_ctc>
Sin audio (python narracion.py <carpeta_video>) estima los tiempos: borrador sin voz."""
import sys,json,re,difflib,unicodedata,numpy as np,soundfile as sf
d=sys.argv[1]; VOZ=len(sys.argv)>3; LEAD=.2; COLA=1.6; G=json.load(open(d+'/guion.json'))
def nor(x): return re.sub(r'[^a-z0-9]','',''.join(c for c in unicodedata.normalize('NFD',x.lower()) if not unicodedata.combining(c)))
C=[]; words=[]
for gi,g in enumerate(G):
    for w in g['txt'].split(): words.append([gi,w,len(C),None]); C+=nor(w)
hx=[None]*len(C)
if VOZ:
    import sherpa_onnx; rec=sys.argv[3]; a,SR=sf.read(sys.argv[2],dtype='float32')
    r=sherpa_onnx.OfflineRecognizer.from_nemo_ctc(model=rec+'/model.onnx',tokens=rec+'/tokens.txt',num_threads=4)
    s=r.create_stream(); s.accept_waveform(SR,a); r.decode_stream(s)
    W=[]  # caracteres reconocidos con su tiempo
    for tk,t in zip(s.result.tokens,s.result.timestamps):
        for c in nor(tk): W.append((c,t+LEAD))
    m=difflib.SequenceMatcher(None,''.join(C),''.join(c for c,_ in W),autojunk=False)
    for i,j,n in m.get_matching_blocks():
        for k in range(n): hx[i+k]=W[j+k][1]
    print('coincidencia guion/audio: %.1f%%'%(100*m.ratio()))
else:
    SR=44100; t=LEAD  # ritmo medio de la voz: letras + pausas de puntuacion
    for w in words:
        n=len(nor(w[1]))
        for q in range(n): hx[w[2]+q]=t+q*.078
        t+=n*.078+.04+{',':.16,':':.25,'.':.3,'?':.3,'!':.3}.get(w[1][-1],0)
    a=np.zeros(int((t-LEAD)*SR),'float32')
ok=[i for i,x in enumerate(hx) if x is not None]
tm=np.interp(range(len(C)),ok,[hx[i] for i in ok])
for w in words: w[3]=float(tm[min(w[2],len(C)-1)])
dur=len(a)/SR; total=LEAD+dur+COLA
env=np.ones(len(a)) if not VOZ else np.sqrt(np.convolve(a**2,np.ones(int(.02*SR))/int(.02*SR),'same')); alto=env>env.max()*.03
def fin(t0,t1):  # ultimo instante con voz antes de t1
    i,j=int(max(0,t0-LEAD)*SR),int(min(dur,t1-LEAD)*SR); z=np.where(alto[i:j])[0]; return t0+(z[-1]/SR if len(z) else 0)+.08
# pausas entre escenas ("pausa" en guion.json): silencio insertado tras la ultima palabra
pz=[]; suma=0
for gi,g in enumerate(G):
    for w in words:
        if w[0]==gi: w[3]+=suma
    q=g.get('pausa',0)
    if q and gi+1<len(G): c=min(w[3] for w in words if w[0]==gi+1); pz.append((max(0,c-.06-LEAD),q)); suma+=q
tr=[]; i0=0
for c,q in pz: j=int(c*SR); tr+=[a[i0:j],np.zeros(int(q*SR),a.dtype)]; i0=j
a=np.concatenate(tr+[a[i0:]]); dur=len(a)/SR; total=LEAD+dur+COLA
env=np.ones(len(a)) if not VOZ else np.sqrt(np.convolve(a**2,np.ones(int(.02*SR))/int(.02*SR),'same')); alto=env>env.max()*.03
ch=[]; cur=[]
for i,w in enumerate(words):
    cur.append(w); corta=w[1][-1] in ',:.?!' or i+1==len(words) or words[i+1][0]!=w[0]
    if corta or len(' '.join(x[1] for x in cur))>=15: ch.append(cur); cur=[]
T=[]
for gi,g in enumerate(G):
    K=[k for k in ch if k[0][0]==gi]; T.append(dict(id=g['id'],a=round(max(0,K[0][0][3]-.12),3),caps=[[k[0][3]-.05,None,' '.join(x[1] for x in k)] for k in K]))
T[0]['a']=0
F=[c for x in T for c in x['caps']]
for c,n in zip(F,F[1:]+[[LEAD+dur+.1]]): c[1]=round(min(n[0],fin(c[0],n[0])+.05,c[0]+3.2),3); c[0]=round(c[0],3)
for x,g in zip(T,G):
    if 'caps' in g: x['caps']=g['caps']  # tiempos fijados a mano
for x,n in zip(T,T[1:]): x['b']=n['a']
T[-1]['b']=round(total,3)
N=int(total*SR); v=np.zeros(N); i=int(LEAD*SR); v[i:i+len(a)]=a[:N-i]; f=np.zeros(N); rng=np.random.default_rng(4)
def add(s,x,g):
    i=int(max(0,s)*SR); x=x[:max(0,N-i)]; f[i:i+len(x)]+=x*g
def lp(x,k):
    X=np.fft.rfft(x); q=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X/(1+(q/k)**2),len(x))
def boom():
    u=np.arange(int(1.8*SR))/SR; return lp(rng.normal(size=len(u)),260)*np.exp(-u*3)*3+np.sin(2*np.pi*(38*u+9*(1-np.exp(-u*9))))*np.exp(-u*3.2)
def whoosh(l):
    u=np.arange(int(l*SR))/SR; return lp(rng.normal(size=len(u)),1100)*np.sin(np.pi*u/l)**2
def ping():
    u=np.arange(int(.7*SR))/SR; return np.sin(2*np.pi*1180*u)*np.exp(-u*8)
S={x['id']:x for x in T}; at=lambda i,p:next(c[0] for c in S[i]['caps'] if p in c[2]) if isinstance(p,str) else S[i]['a']+p*(S[i]['b']-S[i]['a'])
for x in T[1:]: add(x['a']-.3,whoosh(.6),.25)
def carga(l=2.6):  # energia que se acumula: tono que sube
    u=np.arange(int(l*SR))/SR; k=u/l; w=2*np.pi*np.cumsum(70+620*k**2.2)/SR; return (np.sin(w)*.5+np.sin(w*1.507)*.3+np.sin(w*2.01)*.2*k)*k**1.4*(.8+.2*np.sin(2*np.pi*(6+22*k)*u))*np.minimum(1,(l-u)/.03)
def rayo(l=2.4):  # disparo: golpe grave + rugido
    u=np.arange(int(l*SR))/SR; n=rng.normal(size=len(u)); return (lp(n,520)*2.4+np.sin(2*np.pi*(52*u+30*(1-np.exp(-u*6))))*.9+np.sin(2*np.pi*(880*np.exp(-u*3.2)+140)*u)*.25)*np.minimum(1,u/.015)*np.exp(-u*.9)*np.minimum(1,(l-u)/.5)
FX=dict(boom=boom,ping=ping,whoosh=lambda:whoosh(1.6),carga=carga,rayo=rayo)
for e in json.load(open(d+'/efectos.json')):  # [escena, proporcion|"golpe"|"texto de la frase", tipo, volumen, retardo]
    add((S[e[0]]['caps'][-1][1] if e[1]=='golpe' else at(e[0],e[1]))+(e[4] if len(e)>4 else 0),FX[e[2]](),e[3])
u=np.arange(N)/SR; dr=sum(np.sin(2*np.pi*h*u+p)*(1+.4*np.sin(2*np.pi*.07*u+p)) for h,p in((55,0),(82.5,1),(110.3,2),(164.8,4)))/4
f+=dr*.05*np.minimum(1,u/2)*np.minimum(1,(total-u)/1.2)
e=np.convolve(np.abs(v),np.ones(int(.12*SR))/int(.12*SR),'same'); f*=1-.75*np.clip(e/(e.max()*.25+1e-9),0,1)
sf.write(d+'/audio.wav',np.tanh((v/(np.abs(v).max()+1e-9)*.8+f)*1.05)*.92,SR)
json.dump(dict(total=round(total,3),scenes=T),open(d+'/tiempos.json','w'),ensure_ascii=False,indent=1)
for x in T: print(x['id'],x['a'],x['b'],[(c[0],c[2]) for c in x['caps']])
