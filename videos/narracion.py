"""Ajusta el video a una narracion ya grabada: alinea el guion con el audio y mezcla efectos.
Uso: python narracion.py <carpeta_video> <narracion.wav mono 44100> <reconocedor_nemo_ctc>"""
import sys,json,re,difflib,unicodedata,numpy as np,soundfile as sf,sherpa_onnx
d,wav,rec=sys.argv[1:4]; a,SR=sf.read(wav,dtype='float32'); LEAD=.2; COLA=1.6
def nor(x): return re.sub(r'[^a-z0-9]','',''.join(c for c in unicodedata.normalize('NFD',x.lower()) if not unicodedata.combining(c)))
r=sherpa_onnx.OfflineRecognizer.from_nemo_ctc(model=rec+'/model.onnx',tokens=rec+'/tokens.txt',num_threads=4)
s=r.create_stream(); s.accept_waveform(SR,a); r.decode_stream(s)
W=[]  # caracteres reconocidos con su tiempo
for tk,t in zip(s.result.tokens,s.result.timestamps):
    for c in nor(tk): W.append((c,t+LEAD))
G=json.load(open(d+'/guion.json')); C=[]; words=[]
for gi,g in enumerate(G):
    for w in g['txt'].split(): words.append([gi,w,len(C),None]); C+=nor(w)
hx=[None]*len(C)
m=difflib.SequenceMatcher(None,''.join(C),''.join(c for c,_ in W),autojunk=False)
for i,j,n in m.get_matching_blocks():
    for k in range(n): hx[i+k]=W[j+k][1]
print('coincidencia guion/audio: %.1f%%'%(100*m.ratio()))
ok=[i for i,x in enumerate(hx) if x is not None]
tm=np.interp(range(len(C)),ok,[hx[i] for i in ok])
for w in words: w[3]=float(tm[min(w[2],len(C)-1)])
dur=len(a)/SR; total=LEAD+dur+COLA
env=np.sqrt(np.convolve(a**2,np.ones(int(.02*SR))/int(.02*SR),'same')); alto=env>env.max()*.03
def fin(t0,t1):  # ultimo instante con voz antes de t1
    i,j=int(max(0,t0-LEAD)*SR),int(min(dur,t1-LEAD)*SR); z=np.where(alto[i:j])[0]; return t0+(z[-1]/SR if len(z) else 0)+.08
ch=[]; cur=[]
for i,w in enumerate(words):
    cur.append(w); corta=w[1][-1] in ',:.?!' or i+1==len(words) or words[i+1][0]!=w[0]
    if corta or len(' '.join(x[1] for x in cur))>=15: ch.append(cur); cur=[]
T=[]
for gi,g in enumerate(G):
    K=[k for k in ch if k[0][0]==gi]; T.append(dict(id=g['id'],a=round(max(0,K[0][0][3]-.12),3),caps=[[k[0][3]-.05,None,' '.join(x[1] for x in k)] for k in K]))
T[0]['a']=0
F=[c for x in T for c in x['caps']]
for c,n in zip(F,F[1:]+[[LEAD+dur+.1]]): c[1]=round(min(n[0],fin(c[0],n[0])+.05),3); c[0]=round(c[0],3)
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
S={x['id']:x for x in T}; at=lambda i,p:S[i]['a']+p*(S[i]['b']-S[i]['a'])
for x in T[1:]: add(x['a']-.3,whoosh(.6),.25)
for j in range(3): add(S['radar']['a']+.3+j*1.5,ping(),.06)
add(T[0]['caps'][-1][1],boom(),1.1)  # golpe al soltar la cifra
add(at('campo',.8),boom(),.35); add(at('disparo',.42),whoosh(1.6),.35); add(at('impacto',.68),boom(),.6)
u=np.arange(N)/SR; dr=sum(np.sin(2*np.pi*h*u+p)*(1+.4*np.sin(2*np.pi*.07*u+p)) for h,p in((55,0),(82.5,1),(110.3,2),(164.8,4)))/4
f+=dr*.05*np.minimum(1,u/2)*np.minimum(1,(total-u)/1.2)
e=np.convolve(np.abs(v),np.ones(int(.12*SR))/int(.12*SR),'same'); f*=1-.75*np.clip(e/(e.max()*.25),0,1)
sf.write(d+'/audio.wav',np.tanh((v/np.abs(v).max()*.8+f)*1.05)*.92,SR)
json.dump(dict(total=round(total,3),scenes=T),open(d+'/tiempos.json','w'),ensure_ascii=False,indent=1)
for x in T: print(x['id'],x['a'],x['b'],[(c[0],c[2]) for c in x['caps']])
