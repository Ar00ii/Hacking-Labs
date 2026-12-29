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

## Submarino nuclear (borrador: falta la narración)

`python narracion.py submarino-nuclear` sin audio estima los tiempos; con la narración grabada los ajusta a la voz. Las animaciones y los clips van enganchados a las palabras del guion.

Imagen real: *Man and the FBM*, U.S. Navy, 1960 (misil Polaris), https://archive.org/details/330-dvic-24673. En `montaje.json`, `ss` es el segundo de la película y `desde` el segundo en que empieza cada trozo descargado (`g45.mp4`, `g265.mp4`, `g1163.mp4`, `g1312.mp4`).

Cifras: CRS R41129 (clase Columbia, 126.400 millones $ por 12, presupuesto FY2025; 16 tubos), US Navy (Trident II: 30,9 M$ de 1987, unos 88 M$ con inflación; reactor sin recarga), presupuesto FY2025 (Mk 48, 4,2 M$) y NAVAIR (Tomahawk Block V, 3,64 M$).

## MOAB (narración: voz «Mark - Warm, Calm Narrator» de ElevenLabs)

Imagen real, dominio público: *C-130 Hercules Progress Report*, 1955 (National Archives 342-USAF-23442, gov.archives.arc.66768; `ra.mp4` empieza hacia el segundo 732) y Operation Dugout, 1960 (CEP00094 y CEP00095). Ningún plano es de la MOAB y así se rotula.

Datos: Fuerza Aérea de EE. UU. (170.000 $ por unidad, cifra histórica; desmiente los 314 millones), GlobalSecurity (9.800 kg, 9,1 m, 11 t de TNT, único uso el 13-4-2017 en Achin), CBS (enviada a Irak en 2003, no usada), Pentágono (14 GBU-57 MOP en Irán, junio de 2025), wiki de Call of Duty (MW3: 25 bajas sin morir). Uso único comprobado con noticias hasta octubre de 2026: volver a comprobar antes de publicar.

## Typhoon (borrador: falta la narración)

Imagen real actual, dominio público (DVIDS, Departamento de Defensa de EE. UU.; `arch` es el número de `dvidshub.net/video/<número>`): USS Hartford 2018 (589398), USS Pasadena 2022 (834520), Trident II 2016 (1009260), USS Pennsylvania 2021 (780040), USS Toledo 2020 (742094). Ninguno es un Typhoon y así se rotula. `alto` en `montaje.json` trabaja los clips en HD.

Datos (fuentes secundarias, consultadas en diciembre de 2026): 48.000 t, 175 m, 20 misiles, 160 tripulantes, 120 días, sauna y piscina (Wikipedia, The National Interest, GlobalSecurity, 19FortyFive); dos cascos de presión; hielo de unos 2,5 m (TheCollector); R-39: 84 t, 16,1 m, 10 cabezas, 8.300 km (Wikipedia, GlobalSecurity); último retirado en febrero de 2023 (Wikipedia, TWZ); modernizar uno costaba como dos Borei (Marina rusa, 2012, citada por Wikipedia); ocho Borei en servicio (Army Recognition, Jamestown, 2026); primer Columbia, unos 15.000 M$ con diseño (Naval News, noviembre de 2026).

## Status-6 / Poseidón (borrador: falta la narración)

- Tamaño (20 m x 2 m, ~30 torpedos en volumen, ~1.000 m): H. I. Sutton. Alcance 10.000 km y 2 Mt: estimaciones; los datos reales son secretos.
- Lanzamiento (motor de arranque y luego reactor): palabras de Putin, 29-10-2025 (TWZ, Bloomberg). Nadie independiente lo ha confirmado.
- Ola de 500 m: Dmitri Kiseliov, Rusia-1, mayo de 2022; los expertos no la creen (Euronews, Fortune). La escena es una recreación de esa afirmación.
- Precio: el del torpedo no se ha publicado; ~1.000 M$ por submarino es estimación de prensa.
- Clips reales: DVIDS (dominio público) y foto oficial de la prueba Baker, 1946.

## Guiones preparados (sin animar)

| Carpeta | Fuentes |
|---|---|
| `icbm` | Ficha de la USAF (Mach 23, 1.120 km, 400 misiles); Sentinel hasta 185.000 M$: Breaking Defense, dic. 2026 |
| `dron-vs-tanque` | Abrams SEPv3 ~24 M$ (exportación, paquete); pérdidas en Ucrania: Asia Times, 2026, estimación. 24 M / 500 = 48.000 |
| `bomba-ciudad` | SIPRI 2026 (12.187 cabezas); radio de 5 psi con 100 kt ~3 km = ~30 km2; Bomba del Zar 50 Mt |
| `blindados-minas` | CRS RS22707 (bajas: MRAP 6 %, Humvee blindado 22 %); JLTV ~400.000 $ |
| `tanques-precio` | Medias de contrato: K2 Polonia ~18,7 M$, Abrams ~24 M$, Leopard 2A8 Noruega 1.900 M$ / 54 |

## Escenas 3D

`lib/tres.js` (sobre three.js, licencia MIT en `lib/three.LICENSE`) trae modelos y efectos reutilizables: bombas, avión, relieve, cielo, humo, explosión y billetes.
`lib/mar.js` añade lo naval: mar con olas, vista submarina, submarino, torpedo, Tomahawk, Trident, barco que se parte, columna de agua, Tierra, Typhoon (`typhoon()`, a escala 1:12,5 m), misil R-39 y submarino moderno.
Un video las usa con un `escenas.js` que define `R3(id, t, datos)`; ver `moab/` y `submarino-nuclear/`. El render va por software: unos 8 minutos por video; `TROZO=a,b` rehace solo esos segundos.
`"pausa"` en `guion.json` añade segundos de silencio tras la escena, para un ritmo más lento.
En `efectos.json` la posición puede ser un trozo de frase: el sonido sigue a esa palabra.
