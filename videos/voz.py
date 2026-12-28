import sherpa_onnx as s,glob,os
def carga(d):
    f=lambda k:next(iter(glob.glob(f'{d}/*{k}*')),'')
    c=s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(supertonic=s.OfflineTtsSupertonicModelConfig(duration_predictor=f('duration_predictor'),text_encoder=f('text_encoder'),vector_estimator=f('vector_estimator'),vocoder=f('vocoder'),tts_json=f('tts.json'),unicode_indexer=f('unicode_indexer'),voice_style=f('voice')),num_threads=4))
    return s.OfflineTts(c)
def habla(t,x,sid,speed=1.0,steps=16):
    g=s.GenerationConfig(); g.sid=sid; g.speed=speed; g.num_steps=steps; g.extra={'lang':'es'}
    return t.generate(x,g)
