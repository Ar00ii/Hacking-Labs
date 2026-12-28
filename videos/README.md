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

## Submarino nuclear (borrador: falta la narración de Archie)

`python narracion.py submarino-nuclear` sin audio estima los tiempos; con la narración grabada los ajusta a la voz. Las animaciones y los clips van enganchados a las palabras del guion.

Imagen real: *Man and the FBM*, U.S. Navy, 1960 (misil Polaris), https://archive.org/details/330-dvic-24673. En `montaje.json`, `ss` es el segundo de la película y `desde` el segundo en que empieza cada trozo descargado (`g45.mp4`, `g265.mp4`, `g1163.mp4`, `g1312.mp4`).

Cifras: CRS R41129 (clase Columbia, 126.400 millones $ por 12, presupuesto FY2025; 16 tubos), US Navy (Trident II: 30,9 M$ de 1987, unos 88 M$ con inflación; reactor sin recarga), presupuesto FY2025 (Mk 48, 4,2 M$) y NAVAIR (Tomahawk Block V, 3,64 M$).
