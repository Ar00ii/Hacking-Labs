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

## Norma para todos los guiones

1. Un vídeo = un solo modelo. No se salta a otro a mitad (solo comparaciones de una frase).
2. Lo principal es el funcionamiento: qué hace cada parte, en orden de causa y efecto (qué entra, qué pasa, qué sale).
3. Cada idea tiene tiempo para entenderse: una pieza por escena, señalada en la animación. Nada de listas de datos.
4. Los números solo entran si ayudan a entender algo, siempre comprobados.
5. Lenguaje sencillo; el término técnico se dice y se explica.

## Submarino nuclear (borrador: falta la narración)

`python narracion.py submarino-nuclear` sin audio estima los tiempos; con la narración grabada los ajusta a la voz. Las animaciones y los clips van enganchados a las palabras del guion.

Imagen real: *Man and the FBM*, U.S. Navy, 1960 (misil Polaris), https://archive.org/details/330-dvic-24673. En `montaje.json`, `ss` es el segundo de la película y `desde` el segundo en que empieza cada trozo descargado (`g45.mp4`, `g265.mp4`, `g1163.mp4`, `g1312.mp4`).

Cifras: CRS R41129 (clase Columbia, 126.400 millones $ por 12, presupuesto FY2025; 16 tubos), US Navy (Trident II: 30,9 M$ de 1987, unos 88 M$ con inflación; reactor sin recarga), presupuesto FY2025 (Mk 48, 4,2 M$) y NAVAIR (Tomahawk Block V, 3,64 M$).

## MOAB (narración: voz «Mark - Warm, Calm Narrator» de ElevenLabs)

Imagen real, dominio público: *C-130 Hercules Progress Report*, 1955 (National Archives 342-USAF-23442, gov.archives.arc.66768; `ra.mp4` empieza hacia el segundo 732) y Operation Dugout, 1960 (CEP00094 y CEP00095). Ningún plano es de la MOAB y así se rotula.

Datos: Fuerza Aérea de EE. UU. (170.000 $ por unidad, cifra histórica; desmiente los 314 millones), GlobalSecurity (9.800 kg, 9,1 m, 11 t de TNT, único uso el 13-4-2017 en Achin), CBS (enviada a Irak en 2003, no usada), Pentágono (14 GBU-57 MOP en Irán, junio de 2025), wiki de Call of Duty (MW3: 25 bajas sin morir). OJO: desde el 1-1-2027 ya no es su único uso (ver `moab-iran/`).

## Typhoon

Versión centrada solo en el Typhoon y en cómo funciona: doble casco, lastre, reactor, generador de vapor, turbina, oxígeno, sonar, torpedos, misiles, disparo, hielo y escape.

- 20 misiles R-39 (84 t, 16 m, 10 cabezas), 6 tubos y 22 armas, dos OK-650, 160 tripulantes: Wikipedia, GlobalSecurity, NTI.
- Autonomía: 120 días (Wikipedia); fuentes rusas citan 180. Dos cámaras de rescate junto a la torre para toda la tripulación, hielo de 2,5 m: fuentes rusas.
- Goma antisonar, unas 800 t: GlobalSecurity. Hélices en anillo, protección contra el hielo: USNI.
- Reactor de agua a presión y circuito secundario: US Navy (NNPO). Oxígeno por electrólisis: HowStuffWorks, Marine Insight.
- Lanzamiento con gas y motor encendido fuera: conocimiento general del R-39, sin fuente primaria consultada.
- La planta 3D es un esquema simplificado, no un plano.
- Clips reales (DVIDS, dominio público; ninguno es un Typhoon y así se rotula): 589398, 627423, 780040, 834520.

## Status-6 / Poseidón

- Escena de película: tráiler de *When Worlds Collide* (1951), archive.org/details/when-worlds-collide-1951-movie-trailer. No se ve aviso de copyright en el tráiler; en EE. UU. eso apunta a dominio público, pero no está confirmado legalmente. Va rotulada como película.

- Tamaño (20 m x 2 m, ~30 torpedos en volumen, ~1.000 m): H. I. Sutton. Alcance 10.000 km y 2 Mt: estimaciones; los datos reales son secretos.
- Lanzamiento (motor de arranque y luego reactor): palabras de Putin, 29-10-2025 (TWZ, Bloomberg). Nadie independiente lo ha confirmado.
- Ola de 500 m: Dmitri Kiseliov, Rusia-1, mayo de 2022; los expertos no la creen (Euronews, Fortune). La escena es una recreación de esa afirmación.
- Precio: el del torpedo no se ha publicado; ~1.000 M$ por submarino es estimación de prensa.
- Interior, planta de vapor y giroscopio: esquemas generales de cómo funcionan estos sistemas; el interior real es secreto (hay expertos que suponen un reactor de metal líquido).
- Torpedo normal "50 km": orden de magnitud. Submarino militar "unos 500 m": orden de magnitud; las cotas reales son secretas.
- Clips reales: DVIDS (dominio público) y foto oficial de la prueba Baker, 1946.

## Bombas para una ciudad (animado; falta la voz)

- Ejemplo de 100 kt (Hiroshima: 15 kt, 64 kg de uranio, menos de 1 kg fisionado: Little Boy, OSTI/Wikipedia). 100.000 t / 25 t = 4.000 camiones.
- Yakarta: 41,9 M hab. (ONU, World Urbanization Prospects 2025) y 3.546 km2 de zona urbana (Demographia 2025, citado por Wikipedia; PDF original no consultado). España: ~49 M.
- 5 psi con 100 kt: ~3,2 km de radio = ~32 km2 (ley de escala, Glasstone); 3.546 / 30 = 118. El mapa es una forma aproximada, sin posiciones reales. Quemaduras a ~4 km, hongo de ~13 km y ~13 s a 5 km: estimaciones.
- Polvo: regla 7-10 (DHS/FEMA). Medicos: 270 de 298 (ciudad de Hiroshima, CICR). 12.187 cabezas, ~86 % de Rusia y EE. UU.: SIPRI Yearbook 2026.
- Clips (archive.org): 0707AtomBombEffects (Ejercito de EE. UU.), TaleofTw1946 (Departamento de Guerra), 202270_Operation_Doorstep (lleva aviso de copyright de Byron Inc., 1953; Public Domain Review lo da como dominio publico; no comprobada la renovacion).
- La ciudad es ficticia y la animacion no esta a escala.

## Guiones preparados (sin animar)

| Carpeta | Fuentes |
|---|---|
| `icbm` | Ficha de la USAF (Mach 23, 1.120 km, 400 misiles); Sentinel hasta 185.000 M$: Breaking Defense, dic. 2026 |
| `dron-fpv` | Abrams SEPv3 ~24 M$ (exportación, paquete); pérdidas en Ucrania: Asia Times, 2026, estimación. 24 M / 500 = 48.000 |
| `blindado-uve` | CRS RS22707 (bajas: MRAP 6 %, Humvee blindado 22 %); JLTV ~400.000 $ |
| `leopard-2a8` | Contrato de Noruega: 1.900 M$ / 54 tanques. Trophy de serie (Janes, Shephard). Motor: 1.500 CV, alguna fuente dice 1.600 |

## Escenas 3D

`lib/tres.js` (sobre three.js, licencia MIT en `lib/three.LICENSE`) trae modelos y efectos reutilizables: bombas, avión, relieve, cielo, humo, explosión y billetes.
`lib/mar.js` añade lo naval: mar con olas, vista submarina, submarino, torpedo, Tomahawk, Trident, barco que se parte, columna de agua, Tierra, Typhoon (`typhoon()`, a escala 1:12,5 m), misil R-39 y submarino moderno.

`lib/tsunami.js`: ola rompiente gigante (shader propio) y ciudad costera detallada. `lib/tierra.jpg`: Blue Marble de la NASA (dominio público), con el océano aclarado. `window.R3W` fija el ancho del render 3D (720 por defecto; 1080 en Status-6).
Un video las usa con un `escenas.js` que define `R3(id, t, datos)`; ver `moab/` y `submarino-nuclear/`. El render va por software: unos 8 minutos por video; `TROZO=a,b` rehace solo esos segundos.
`"pausa"` en `guion.json` añade segundos de silencio tras la escena, para un ritmo más lento.
En `efectos.json` la posición puede ser un trozo de frase: el sonido sigue a esa palabra.

## Bomba del Zar en la fosa de las Marianas (terminado, 1:33)

Carpeta `marianas`. Datos:
- Profundidad: 10.935 m (+-6 m, 2021, NOAA repository 33477). Everest 8.849 m: quedarian ~2,1 km de agua encima.
- Presion a esa profundidad: ~1.100 kg por cm2 (calculo propio: densidad x g x altura).
- Bomba del Zar (AN602): 50 Mt, 30-10-1961, ~27 t y 8 m; 50.000 / 15 kt = 3.333 veces Hiroshima.
- Estimaciones propias, no medidas: burbuja de ~1,2 km de ancho (mitad de la energia / presion del agua) y golpe a los ~7 s (11 km a 1,5 km/s).
- Tsunami: un terremoto grande mueve cientos de km de fondo; USGS: Cannikin (5 Mt, 1971) no provoco terremotos en la zona.
- Video real (archive.org): `1946-underwater-nuclear-test-1080p` (prueba Baker, coloreada) y `0707AtomBombEffects`.

## Portaaviones USS Gerald R. Ford (terminado, 1:35)

Carpeta `portaaviones`; modelos 3D del barco y del F/A-18 en `lib/porta.js`. Datos:
- 326 dias desplegado, vuelta a Norfolk el 16-05-2026 (navy.mil, articulo 4494278; pbs.org). No decir "record absoluto": el Nimitz hizo 341 en 2020-21.
- Buque de guerra mas grande: ~333-337 m y ~100.000 t (Wikipedia, CVN-78).
- Catapulta electromagnetica EMALS: ~100 m de carrera, 2-3 s, ~265 km/h (Wikipedia, EMALS).
- 2 reactores A1B; una sola recarga a mitad de sus 50 anos de vida, unos 25 anos (world-nuclear.org).
- Aterrizaje: 3 cables, ~100 m (344 ft es la cifra del sistema Mk 7; la del AAG del Ford no esta publicada), motor a tope al tocar cubierta.
- 11 ascensores de armas, ~4.500 personas, 400.000 galones de agua al dia (~1,5 millones de litros), ~13.000 millones de dolares.
- Ilustrativo: la forma de los imanes, la planta nuclear, el interior y el numero y posicion de los escoltas.
- Video real (DVIDS, dominio publico): 1007230 (vuelta a Norfolk, mayo de 2026), 865184 (Ford con aliados de la OTAN, 2022), 876281 (operaciones de vuelo, 2023) y 978417 (Neptune Strike, 2025). En `montaje.json`, `modo` "lleno" recorta a pantalla completa y "mar" prolonga cielo y mar.
- Miniatura: foto real de la Marina de EE. UU. (8-04-2017, Wikimedia Commons, "Bow view of USS Gerald R. Ford"), con cielo y mar prolongados.
- Voz: ElevenLabs, Mark - Warm, Calm Narrator.

## `estrella/` · Un cañón con la energía del Sol que destruye un planeta de un disparo

- Cuenta propia: energía para dispersar un planeta = 3GM²/5R, dividida entre la luminosidad del Sol (3,828·10²⁶ W). Tierra: 6,8 días de Sol entero (7,5 con su densidad real), de ahí "una semana". Supone un 100 % de eficiencia.
- Un segundo de Sol (3,83·10²⁶ J) equivale a unos 600.000 años de consumo mundial (6,2·10²⁰ J al año). El video redondea a medio millón.
- Espejos: a la distancia de Mercurio llegan 9.090 W/m². Si reflejan el 90 % y radian por las dos caras (emisividad sumada 1,05), quedan a unos 78 °C. Mercurio es un 70 % metal.
- Escudo de la nave Parker: unos 1.400 °C por delante y 30 °C detrás, 11 cm de grosor (NASA, "Why won't Parker Solar Probe melt?", 2018). El soplete del video es una muestra del escudo, no llega a esa temperatura en toda la cara.
- Antimateria: siete días de Sol son 2,2·10³² J, o sea 1,25·10¹⁵ kg de antimateria más otro tanto de materia. Bola de 7 a 30 km según la densidad. BASE (CERN) guardó antiprotones 405 días (New J. Phys. 19, 083023, 2017); suele tener entre 50 y 100.
- El 1 % de esa energía evaporaría unas 4 lunas de hierro (7,6 MJ/kg). Fabricar tanta antimateria y dirigir el rayo no se sabe hacer.
- La luz del Sol tarda 499 s (8 min 19 s) en llegar a la Tierra.
- El cañón, los espejos y la explosión son una recreación. El tamaño del anillo es una licencia del diseño.
- Imagen real: NASA/SDO (Sol y erupciones), NASA/JSC (Tierra), NASA/GSFC (nave Parker, montaje y prueba del escudo) y prueba nuclear de Nevada (Gobierno de EE. UU., dominio público). Texturas: ver `lib/planetas/CREDITOS.md`.
- El 3D está en `lib/espacio.js` (Sol con foto real, `torrente` = rayo, `fuego` = bola de fuego, planetas que se rompen) y en `estrella/escenas.js` (`canon`, `rebote`, `toque`, `trampa`, `kame`, `cielo`). La ciudad de `estrella/ciudad.js` viene de `bomba-ciudad`.

## `hidrogeno/` · Cómo funciona una bomba de hidrógeno (2:58)

- Misma fórmula que el Typhoon: máquina que se abre en 3D, una pregunta por parte y el dato de España prometido al principio y contado al final. Todo es esquema de enciclopedia, sin detalles de diseño.
- Ivy Mike (1952): 10,4 megatones, 82 toneladas, borró la isla Elugelab y dejó un cráter de 1,9 km. 
- Castle Bravo (1954): se esperaban 6 Mt y salieron 15. La ceniza cayó sobre los 23 pescadores del Dragón Afortunado 5, a unos 130 km.
- "Hoy una": la B83, 3,7 m y 1,2 Mt (unas 80 Hiroshimas).
- Fusión a unos 100 millones de grados; el centro del Sol ronda los 15.
- Palomares (17-1-1966): cuatro bombas, tres en tierra y una en el mar, recuperada tras unos 80 días. No hubo explosión nuclear, pero en dos estalló el explosivo convencional y repartieron plutonio.
- La bola de fuego con la silueta de Nueva York es un montaje a escala de la propia película oficial de 1952. El avión que reposta es de esa misma película, no del accidente.
- Imagen real: archive.org `OperationIVY1952`, `gov.doe.0800013` (Operation Castle) y `428-npc-36760` (Palomares, Archivos Nacionales de EE. UU.); NASA/SDO.
- El 3D está en `hidrogeno/escenas.js`: `bomba` (se abre), `primaria` (`un:1` = solo estalla un lado), `fusion`, `tamano`, `cuenta`, `pesca`, `paraca`, `adn`, `palmera` y los mapas de satélite con `mapa()` y `mancha()`: `crater`, `bravo`, `isla`, `manh`, `ny`, `costa`.
- Efectos en los pescadores: quemaduras, náuseas y encías sangrantes (Wikipedia, Daigo Fukuryū Maru); el radiotelegrafista Kuboyama murió en septiembre de 1954.
- Bikini: algunos vecinos volvieron hacia 1970 y los evacuaron otra vez en 1978 porque el cesio-137 pasaba de la tierra a los cocos (WHOI, "Back to Bikini"). Hoy solo quedan unos pocos cuidadores.
- Nueva York, cálculo propio: B83 (1.200 kt) a ras de suelo, 50 % de fisión, viento de 24 km/h. Contornos de la tabla 9.93 de Glasstone y Dolan (1977), con radios de 1,61 km por milla y elipse de área π/4·largo·ancho.
  - "Unos 4.000 km²": contorno de 250 rad/h a la hora sin corregir, 196 × 25 km. Con fisión y terreno queda en torno al nivel que un año después aún deja unos 20 mSv al año.
  - "Unos 400 km²": contorno donde el cesio-137 supera 555 kBq/m² (control estricto en Chernóbil), 58 × 9,7 km. Manhattan tiene 59 km².
  - Son órdenes de magnitud: cambian mucho con el viento, la lluvia y la altura. En el aire, la contaminación local sería mucho menor.
- Mapas: Copernicus Sentinel-2 (2021-2023, datos modificados, `sentinel-cogs` en AWS) montados con `herramientas/mosaico.py`; relieve de Terrain Tiles (AWS). La posición de las bombas de Palomares y la mancha de Bikini son orientativas.

## `moab-iran/`: por qué usaron la MOAB en Irán (1:57)

Voz «Mark - Warm, Calm Narrator» (eleven_v4). Datos consultados el 2-1-2027; las páginas de prensa no se pudieron abrir enteras, se contrastaron por los resúmenes del buscador. Revisar si cambian.

- Hecho: CENTCOM soltó una GBU-43 en la primera hora de la reanudación de la operación Epic Fury, sobre una isla usada por la Guardia Revolucionaria (texto de DVIDS 1034786). CENTCOM no nombra la isla; un cargo de EE. UU. (Fox News, WSJ) dice Farsi, y Reuters cuadró el lugar por imágenes.
- Isla: 0,25 km2, base de la Guardia Revolucionaria, 10 marineros de EE. UU. retenidos en enero de 2016 (en.wikipedia.org/wiki/Farsi_Island y 2016_U.S.–Iran_naval_incident). 0,25 km2 / 7.140 m2 = 35 campos de 105 x 68 m.
- Motivo: no hay explicación oficial. Encaje con un objetivo plano y pequeño, pocas defensas y efecto de mensaje: lectura de analistas (Grieco, del Stimson, en Axios; Grajewski; Fortune). También twz.com, jpost.com, airandspaceforces.com, iranintl.com.
- Resultado: sin balance oficial de daños ni de víctimas; en el video siguen en pie estructuras y una torre. Segundo uso en combate (el primero, Achin, 13-4-2017).
- Video real, DVIDS, dominio público: 1034786 (ataque), 519122 (prueba de 2003), 519242 (Afganistán), 847800 (lanchas iraníes, 2022), 442419 (lancha de EE. UU., 2015).
- Mapa: Copernicus Sentinel-2 (datos modificados, `sentinel-cogs` en AWS), bandas 4-3-2 sin procesar. Edificios, punto de impacto y daños del 3D son recreación.


## `moab-uso/`: qué destruye la MOAB y el ataque al líder de Irán (1:58)

Voz «Mark - Warm, Calm Narrator» (eleven_v4). Noticias consultadas el 2-1-2027 por resúmenes del buscador; cambian por horas, revisar antes de publicar.

- Líder: ataque a un búnker en Mashhad atribuido a aviones israelíes (Fox News, Axios, NYT). Israel cree que Mojtaba Jamenei murió (Times of Israel, Haaretz); Irán dice que vive (The Guardian). Sin confirmar. No se ha dicho qué bombas se usaron.
- Ninguna fuente une la MOAB con ese ataque: cayó en la isla (CENTCOM; la prensa dice Farsi), a unos 1.300 km en línea recta (36,3 N 59,6 E y 28,0 N 50,2 E).
- Usos: zonas amplias, túneles y cuevas (Air & Space Forces, GlobalSecurity); Achin, 13-4-2017. Campo de minas y BLU-82, 6-2-1991: texto de DVIDS 584006. Su eficacia contra minas no está demostrada (Wikipedia, BLU-82) y así se rotula.
- «Por qué no sobre el búnker»: deducción propia a partir de cómo funciona la bomba, sin explicación oficial. La profundidad del búnker no se conoce.
- Video real, DVIDS, dominio público: 1034786, 519122, 519242, 584006 y 758450 (BLU-82, 1999).
- Mapas: Copernicus Sentinel-2 (datos modificados), Farsi y Mashhad (40SGE/40SGF, 12-7-2023). El punto marcado en Mashhad no es el lugar del ataque, que no se ha publicado. Búnkeres, túneles y minas son recreación.
