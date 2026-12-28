# Vídeos faceless

- `<video>/guion.json`: texto por escena
- `audio.py`: voz (Supertonic 3) y efectos; genera `audio.wav` y `tiempos.json`
- `<video>/escena.html`: animación en canvas
- `render.js`: render a MP4 vertical 1080x1920

```bash
python audio.py cupula-de-hierro <carpeta_modelo_supertonic> 5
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
