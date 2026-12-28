# Vídeos faceless

Cada vídeo es una carpeta con:

- `guion.json`: texto por escena, igual al de la narración
- `voz/narracion.mp3`: narración (voz Archie, ElevenLabs v4 Turbo vía Higgsfield)
- `escena.html`: animación en canvas
- `montaje.json`: qué plano real va en cada frase

Pasos:

```bash
ffmpeg -i cupula-de-hierro/voz/narracion.mp3 -ac 1 -ar 44100 narracion.wav
```

```bash
python narracion.py cupula-de-hierro narracion.wav <reconocedor_nemo_ctc>
```

```bash
python clips.py cupula-de-hierro <video_fuente.mp4>
```

```bash
node render.js cupula-de-hierro
```

Reconocedor: `sherpa-onnx-nemo-fast-conformer-ctc-en-de-es-fr-14288` (releases de k2-fsa/sherpa-onnx).

Imagen real: U.S. Army AMCOM (misil Patriot), https://archive.org/details/patriot-air-defense-missile-system-development-and-deploymen

Cifras: CSIS Missile Threat (Iron Dome) (estimación, no hay precio oficial) y CRS RL33222 (más de 6.000 millones $ de EE. UU.).
