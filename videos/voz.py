"""Voz de Espana (Piper, es_ES-sharvard) con entonacion amplificada y pronunciacion verificada por un reconocedor literal."""
import re,glob,unicodedata,numpy as np,parselmouth,sherpa_onnx
from parselmouth.praat import call
from piper import PiperVoice,SynthesisConfig
def _nor(x):
    x=unicodedata.normalize('NFD',x.lower().replace('ñ','\0'))
    return ' '.join(re.sub(r'[^a-z0-9ñ ]','',''.join(c for c in x if not unicodedata.combining(c)).replace('\0','ñ')).split())
def cer(a,b):
    a,b=_nor(a),_nor(b); d=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        p,d[0]=d[0],i
        for j,y in enumerate(b,1): p,d[j]=d[j],min(d[j]+1,d[j-1]+1,p+(x!=y))
    return d[-1]/max(1,len(a))
def tono(a,sr):
    f=parselmouth.Sound(np.asarray(a,float),sr).to_pitch(pitch_floor=70,pitch_ceiling=350).selected_array['frequency']; f=f[f>0]
    return (np.median(f),np.std(12*np.log2(f/np.median(f)))) if len(f)>5 else (130,0)
class Voz:
    def __init__(s,modelo,reconocedor):
        s.v=PiperVoice.load(glob.glob(modelo+'/*.onnx')[0]); s.sr=int(s.v.config.sample_rate)
        s.r=sherpa_onnx.OfflineRecognizer.from_nemo_ctc(model=reconocedor+'/model.onnx',tokens=reconocedor+'/tokens.txt',num_threads=4)
    def oye(s,a):
        t=s.r.create_stream(); t.accept_waveform(s.sr,np.concatenate([np.zeros(s.sr//4),a,np.zeros(s.sr//4)]).astype('float32')); s.r.decode_stream(t); return t.result.text
    def realza(s,a,meta=5.0):
        m,v=tono(a,s.sr); k=float(np.clip(meta/max(v,.1),1,1.75)); M=call(parselmouth.Sound(a.astype(float),s.sr),'To Manipulation',.01,70,350); p=call(M,'Extract pitch tier')
        call(p,'Formula',f'max(75,min(330,{m*1.05}*(self/{m})^{k}))'); call([p,M],'Replace pitch tier')
        return call(M,'Get resynthesis (overlap-add)').values[0]
    def di(s,x,tomas=8,ritmo=.92):
        """Entre las tomas mejor pronunciadas (medidas ya con la entonacion realzada), la mas expresiva."""
        R=[]
        for i in range(tomas*3):
            if i>=tomas and min(r[0] for r in R)==0: break
            a=np.concatenate([c.audio_float_array for c in s.v.synthesize(x,SynthesisConfig(speaker_id=0,length_scale=ritmo,noise_scale=.7,noise_w_scale=.8))])
            a=s.realza(a); h=s.oye(a); R.append((round(cer(x,h),3),-min(tono(a,s.sr)[1],6),h,a))
        e,v,h,a=min(R,key=lambda r:r[:2]); print(f'{e:.3f} {-v:.1f}st {x}'+('' if e==0 else f'   <- {h}'),flush=True); return a
