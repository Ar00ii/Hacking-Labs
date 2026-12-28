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

`clips.json` (opcional) intercala imagen real: lista de `{dir, t0, t1, n, fx, credito}` con fotogramas en `clips/<dir>/0001.jpg`.

Fuentes de las cifras: CSIS Missile Threat (Iron Dome) y CRS IN10158.
