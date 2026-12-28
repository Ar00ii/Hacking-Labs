import sherpa_onnx as s,glob,os
def carga(d):
    f=lambda k:next(iter(glob.glob(f'{d}/*{k}*')),'')
    c=s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(supertonic=s.OfflineTtsSupertonicModelConfig(duration_predictor=f('duration_predictor'),text_encoder=f('text_encoder'),vector_estimator=f('vector_estimator'),vocoder=f('vocoder'),tts_json=f('tts.json'),unicode_indexer=f('unicode_indexer'),voice_style=f('voice')),num_threads=4))
    return s.OfflineTts(c)
def habla(t,x,sid,speed=1.0,steps=16):
    g=s.GenerationConfig(); g.sid=sid; g.speed=speed; g.num_steps=steps; g.extra={'lang':'es'}
    return t.generate(x,g)

import numpy as np, parselmouth
from parselmouth.praat import call
def tono(a,sr):
    f=parselmouth.Sound(np.asarray(a,float),sr).to_pitch(pitch_floor=70,pitch_ceiling=400).selected_array['frequency']; f=f[f>0]
    return (np.median(f),np.std(12*np.log2(f/np.median(f)))) if len(f)>5 else (150,0)
def expresiva(t,x,sid,speed=1.05,tomas=3,k=1.3,sube=.5):
    """Mejor de varias tomas (mas variacion de tono, sin salirse) y entonacion amplificada k veces."""
    R=[voz_ for voz_ in (np.array(habla(t,x,sid,speed,16).samples) for _ in range(tomas))]; sr=t.sample_rate
    a=max(R,key=lambda r:min(tono(r,sr)[1],5.5)); m,_=tono(a,sr)
    s=parselmouth.Sound(a.astype(float),sr); M=call(s,'To Manipulation',.01,70,400); p=call(M,'Extract pitch tier')
    call(p,'Formula',f'{m*2**(sube/12)}*(self/{m})^{k}'); call([p,M],'Replace pitch tier')
    return call(M,'Get resynthesis (overlap-add)').values[0]
