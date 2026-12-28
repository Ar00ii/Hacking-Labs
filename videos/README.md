# Vídeos faceless

- `<video>/guion.json`: texto por escena
- `audio.py`: voz de España (Piper, `es_ES-sharvard-medium`), verificada por un reconocedor, y efectos; genera `audio.wav` y `tiempos.json`
- `<video>/escena.html`: animación en canvas
- `render.js`: render a MP4 vertical 1080x1920

```bash
python audio.py cupula-de-hierro <modelo_piper> <reconocedor_nemo_ctc>
```

```bash
node render.js cupula-de-hierro
```

Imagen real: `montaje.json` indica qué plano va en cada frase. Se extrae después de generar el audio y antes del render:

```bash
python clips.py cupula-de-hierro <video_fuente.mp4>
```

Imagen real: U.S. Army AMCOM (misil Patriot), https://archive.org/details/patriot-air-defense-missile-system-development-and-deploymen

Fuentes de las cifras: CSIS Missile Threat (Iron Dome) y CRS IN10158.

Voz: corpus Sharvard en español, Universidad de Edimburgo, CC BY 3.0, https://datashare.ed.ac.uk/handle/10283/574
