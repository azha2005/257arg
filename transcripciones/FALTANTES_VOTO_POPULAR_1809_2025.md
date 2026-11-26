# Qué falta para el voto popular, 1809-2025 (22-nov-2026)

Pedido del usuario: una lista de todo lo que nos falta, elección por elección, para el voto popular. Reemplaza como índice general a `datos/fuentes_agn/TODAS_LAS_ELECCIONES.md` (5-nov-2026), que queda para el detalle de dónde buscar en el AGN. Sale de los `LEEME` de cada atlas, de los `faltantes_*.json` y de las búsquedas ya hechas (`transcripciones/1815/BUSQUEDA_VOTOS_POPULARES.md`, `transcripciones/1931/`, `transcripciones/canton5865/busqueda_1957_1963/`).

Claves: **sin atlas** = no hay nada mapeado; **parcial** = hay atlas pero con provincias en color sólido (solo total provincial), beige (sin dato) o estimadas. «Capital en el CD» = la Capital ya está por parroquia o circunscripción en el CD de Cantón y Jorrat (`datos/canton_ciudad/`, visor `mapas/capital_canton/`), así que un atlas nacional de ese año puede arrancar con la Capital.

## 1. 1809-1820: antes del voto directo

| Elección | Estado | Qué falta | Dónde |
|---|---|---|---|
| 1809, diputado a la Junta Central | no es voto popular (cabildos, terna y sorteo) | nada que mapear como voto popular; a lo sumo la red de cabildos que votaron | Actas capitulares |
| 22-may-1810, Cabildo Abierto | sin transcribir | los 224 votos nominales (no territoriales) | *Actas del Cabildo* / Biblioteca de Mayo (en línea) |
| 19-sep-1811, diputados y apoderados porteños (Chiclana 783, Paso 743…) | sin dato propio | toda la elección; la *Gaceta* t. II-III no está en Internet Archive | *Acuerdos del Extinguido Cabildo* serie IV, *Gaceta* 1811 en BNMM o Google Books |
| Oct-1812 a 1813, Asamblea del Año XIII | sin dato | votos por cuartel de la ciudad y actas del Interior | AGN Sala IX (`IX-19-6-4/5`), Ravignani t. I |
| 19-abr-1815, electores de la ciudad | votantes por departamento (Rodríguez 1913) | votos por candidato por departamento; el registro original de Carranza | Museo Histórico Nacional o AGN |
| Jul-ago-1815, Congreso (Buenos Aires) | **atlas** `mapa1815` | 5 de las 23 mesas de campaña sin acta; la ciudad sin votos por departamento (el t. VIII dice que las listas de agosto no se conservan) | AGN `IX-19-6-8`, `X-7-2-4`, `X-8-10-4` |
| 1815-1816, Congreso (Interior) | **atlas** `mapa1816` (diputados, sin voto popular) | voto primario de Tucumán (La Ciudadela), Córdoba, Salta y Jujuy; procedimientos de Cuyo; Santa Fe | AHT, AHPC, Archivo Histórico de Salta, AHPJ, archivos de Cuyo; Ravignani t. I |
| Nov-1815, dic-1816, dic-1817, dic-1820 y ago-1821, electores del Cabildo | totales de la ciudad transcriptos (`listas_ciudad_1815_1821.csv`) | sin desglose por cuartel; sin mapa | AGN Sala IX |
| 1816-1819, reemplazos de diputados al Congreso | sin dato | votos de Buenos Aires y del Interior | DHA t. VIII (diciembre de 1816 ya leído), AGN Sala VII |
| Feb y abr-1820, Junta de Representantes | sin dato | toda la elección (la de febrero fue en cabildo abierto; la de abril sumó la campaña) | *Gaceta* 1820, AGN Sala X `X-3-10-1` |

## 2. 1821-1852: Buenos Aires con la ley del 14-ago-1821

Elecciones anuales de la Sala de Representantes (renovación por mitades) y, en 1824 y 1826, de diputados al Congreso General.

| Elección | Estado | Qué falta |
|---|---|---|
| 1821, 1822, 1823 | sin atlas | todo; la geometría de 1827 sirve casi igual (mismas secciones) |
| 1824, Congreso (marzo) y Sala (mayo) | sin atlas | todo; las cifras del dossier (2.031 contra 2.241) no están en los números de la *Gaceta Mercantil* que cita (ver `transcripciones/1815/VERIFICACION_DOSSIER.md`); buscar en *El Argos* |
| 1825, 1826 (incluida la ampliación del Congreso) | sin atlas | todo |
| 22-jul-1827 | **atlas** `mapa1827` | votos por parroquia (no se publicaron); votos de los perdedores en campaña; una banca de Chascomús sin nombre; tomo 1 del *Diario de Sesiones* (en papel en el AGN) |
| 1828 | sin atlas | todo |
| 26-jul-1829 | **atlas** `mapa1829` (ciudad por parroquia) | la campaña |
| 1830-1852 (rosismo, lista única) | sin atlas | todo; poco interés competitivo, pero hay votantes por parroquia en algunas actas | 
| Otras provincias 1821-1852 | sin atlas | cada provincia tuvo su régimen; no relevado |

Fuentes: AGN Sala X `X-30-7-7` (1821-1838), `X-43-10-3` (1825-1838), `X-13-6-4` (1824); catálogo de la Sala de Representantes 1821-1852 (AHPBA, sin leer); *El Argos* y *La Gaceta Mercantil* (Commons, 287 números de 1824).

## 3. 1852-1861: Confederación y Estado de Buenos Aires

| Elección | Estado | Qué falta |
|---|---|---|
| 1852, Congreso Constituyente (Santa Fe) | sin dato | cómo eligió cada provincia; votos donde hubo voto popular |
| 10-sep-1853, Buenos Aires | transcripción, ciudad entera (`transcripciones/1853/`) | parroquias y campaña |
| 1854-1861, Estado de Buenos Aires (legislatura anual, convención de 1860) | sin atlas | todo |
| 1853-1860, Confederación (electores de 1853 y 1859-60, diputados 1854, 1856, 1858, 1860) | sin atlas | todo |
| «1854» de los recortes de Fede, cuatro distritos de la ciudad | transcripción (`transcripciones/186x_cuatro_distritos/`), mapa en `mapa1829` | fecha (es de los años 1860), votos de los perdedores, Concepción |

## 4. 1862-1902: elecciones nacionales con voto cantado

Diputados cada dos años (1862, 1864, … 1902) y electores de presidente en 1862, 1868, 1874, 1880, 1886, 1892 y 1898; convenciones de 1866 y 1898.

| Elección | Estado | Qué falta |
|---|---|---|
| Electores 1868 | **atlas** `mapa1868` | voto popular fuera de Buenos Aires; ciudad sin parroquias; Mercedes por cotejar; Tucumán sin actas |
| Electores 1874 | **atlas** `mapa1874` | provincias del Interior sin cifras (salvo San Juan, La Rioja, San Luis capital y cinco departamentos con ganador); siete partidos bonaerenses sin fila; diario del cuadro sin identificar |
| Electores 1880 | **atlas** `mapa1880` | Interior sin votos (partes de triunfo; Tucumán y La Rioja sin cifras departamentales); Brandsen sin polígono |
| Electores 1886 | **atlas** `mapa1886` | Interior; provincia de Buenos Aires de un recorte de baja resolución (las filas no cierran con el total impreso) |
| Diputados 1862-1902 (21 elecciones) | sin atlas, salvo Jujuy 1886 | todo. Capital en el CD para 1864, 1873, 1874, 1886, 1890, 1892, 1894, 1895 y 1896 |
| Electores 1862, 1892, 1898 | sin atlas | todo. Capital en el CD para 1892 y 1898 |
| Senadores por la Capital (electores, 1879-1898) | solo en el visor de Capital | nada más que la Capital votaba así |
| Convenciones 1866 y 1898 | sin atlas | todo |
| Gobernador de Buenos Aires 1869, 1872 (ciudad) | en el CD | solo ciudad |

Fuentes: ***La Prensa* en Internet Archive desde 1869** (el diario que usa Cantón desde 1912), Memorias del Interior (Commons/Wikisource, 1870-1894 aparecen), AGN Ministerio del Interior Eg1 (inventarios de 1867 y 1868) y Oficina de Padrón 1870-1935, expedientes de diplomas de la HCDN, prensa (*La Nación*, *La Prensa*, *Nación Argentina*). Geometría: censo de 1869 hasta 1890 y de 1895 desde 1892.

## 5. 1904-1942: circunscripciones, Sáenz Peña y década infame

| Elección | Estado | Qué falta |
|---|---|---|
| Diputados 1904 (uninominal) | **atlas** `mapa1904` | Catamarca 2 sin votos; padrón y participación |
| Electores 1904 | sin atlas | todo. Capital en el CD |
| Diputados 1906 y 1908 | sin atlas | todo. Capital en el CD; lote AGN 1908-1925 (1908: Buenos Aires, Córdoba, Entre Ríos, Salta) |
| Diputados y electores 1910 | sin atlas | todo. Capital en el CD; lote AGN (Córdoba, Salta, Tucumán, Buenos Aires, La Rioja) |
| Diputados 1912 | **parcial** `mapa1912` | 11 provincias en color sólido; Santa Fe 14 de 19 beige; Córdoba 5 subsumidas |
| Complementarias 1913 | sin atlas | todo (Capital en el CD) |
| Diputados 1914 | **parcial** `mapa1914` | 6 provincias en color sólido; Santa Fe 5 beige (9 de Julio, Garay, San Javier, San Cristóbal, San Justo); Esteban Echeverría y Roque Pérez |
| Diputados 1916 | **parcial** `mapa1916dip` | San Juan (salvo Capital) y Santiago del Estero en color sólido; La Rioja con cuadro incompleto |
| **Electores 1916 (Yrigoyen)** | sin atlas real (la ucronía `mapa1916fic` usa los votos de diputados) | atlas real. Ya hay: borrador de Buenos Aires por partido (*La Vanguardia*, 110 filas, `mapas/mapa1916dip/ba16presi/`, cotejado en `COTEJO_presidencial_BA.md`) y Capital en el CD. Cantón t. II no publica la presidencial de 1916: el resto, Memoria del Interior, HCDN o prensa |
| Diputados 1918 | **parcial** `mapa1918` | ocho distritos con datos; el resto beige; inscriptos de Vélez Sarsfield |
| Senador por la Capital 1919, 1923 | solo en el visor de Capital | — |
| Diputados 1920 | **parcial** `mapa1920` | diez distritos; Jujuy beige por identidad de listas |
| Electores 1922 | **parcial** `mapa1922` | Mendoza y Santiago del Estero sin departamentos; La Rioja con 4 unidades |
| **Diputados 1922** | sin atlas (`mapa1922` es la presidencial) | todo (el CD no tiene 1922) |
| **Diputados 1924** | sin atlas | todo; Memoria del Interior 1924-25 (Wikisource) y Capital en el CD |
| Diputados 1926 | `mapa1926` | Alberdi (Santiago del Estero) sin polígono |
| Electores 1928 | `mapa1928` | Balvanera Norte, votantes |
| **Diputados 1928** | sin atlas (`mapa1928` es la presidencial) | todo |
| Diputados 1930 | `mapa1930` | San Carlos Norte, PSI |
| **Electores y diputados 1931** | sin atlas | todo; Cantón no lo publica. Mendoza (113-D) y La Rioja (67-D, por mesa) tienen electores por departamento en la HCDN; Jujuy diputados (65-D); Capital en el CD |
| Complementarias 1932 | sin atlas | todo |
| **Diputados 1934** | sin atlas | todo |
| Diputados 1936 | **parcial** `mapa1936` | ocho provincias en color sólido; solo Tucumán, Santa Fe y Capital por unidad |
| Electores 1937 | **parcial** `mapa1937` | solo Capital, Córdoba, La Rioja y Tucumán |
| **Diputados 1938** | sin atlas | todo; Capital en el CD; AGN DNE 46_091_23a102; HCDN 24-D-1938 (Buenos Aires) |
| Diputados 1940 | **parcial** `mapa1940` | solo Capital, Córdoba, Entre Ríos, Santa Fe y Tucumán; AGN DNE 46_091_144a218 |
| **Diputados 1942** | sin atlas | todo; Capital en el CD; AGN Eg1 1942-1946 y DNE 47_092 |

## 6. 1946-1976

| Elección | Estado | Qué falta |
|---|---|---|
| Electores 1946 | `mapa1946` | 4 unidades (Córdoba, Jujuy, Salta, San Juan); cotejo con el AGN |
| **Diputados 1946** | sin atlas | Cantón t. II solo trae la presidencial; AGN DNE (17 carpetas); Capital en el CD |
| Diputados 1948 | **parcial** `mapa1948` | «otros» estimados (Lupu y Stokes no los separa); 23 partidos de Buenos Aires, 4 de Entre Ríos y 3 más beige |
| Constituyentes 1948 | **parcial** `mapa1948c` | ídem, y Córdoba, Corrientes y Mendoza en color sólido (99 unidades) |
| Diputados 1951 | `mapa1951` por circunscripción | atlas por departamento (AGN, 27 carpetas) |
| **Presidente 1951** | sin atlas | todo; AGN DNE (27 carpetas); Capital en el CD |
| Complementarias 1953 | sin atlas | todo |
| Diputados 1954 | `mapa1954` | 9 unidades; cotejo |
| **Vicepresidente 1954** | sin atlas | todo; AGN DNE (29 carpetas) |
| **Constituyentes 1957** | sin atlas | todo; AGN DNE (30 carpetas), Zalduendo; Santa Fe por departamento en *El Litoral* (8-ago-1957); Capital en el CD |
| Presidente 1958 | **parcial** `mapa1958` | Corrientes y Río Negro en color sólido |
| **Diputados 1958** | sin atlas | Cantón t. II solo trae la presidencial (salvo Corrientes, que trae diputados); AGN DNE |
| **Diputados 1960** | sin atlas | todo; AGN DNE (21 carpetas); Capital en el CD; General Obligado en *El Litoral* |
| Complementarias 1961 (senador Capital, Palacios) | solo en el visor de Capital | resto de las complementarias |
| Diputados 1962 | `mapa1962` | completo para los que votaron |
| Presidente 1963 | **parcial** `mapa1963` | 18 provincias en color sólido; solo Capital, Buenos Aires (8 secciones), Mendoza, San Juan y Rosario por unidad |
| **Diputados 1963** | sin atlas | todo; AGN DNE (28 carpetas); Capital en el CD; Rowe 1963 (cinco unidades) |
| Diputados 1965 | `mapa1965` | completo para los que votaron |
| Presidente marzo 1973 | **parcial** `mapa1973` | «otros» estimados (ARF y APF ganan por estimación); 8 de Buenos Aires, 4 de Entre Ríos, Tierra del Fuego y Chaco |
| **Diputados y senadores marzo 1973** | sin atlas | todo; AGN DNE (48 carpetas); Capital en el CD (diputados y senadores) |
| Presidente septiembre 1973 | **parcial** `mapa1973s` | ídem, 24 unidades |

## 7. 1983-2025

Todas las presidenciales, legislativas, constituyentes de 1994 y PASO tienen atlas. Lo que queda:

| Elección | Qué falta |
|---|---|
| **Diputados 2013** | Ramón Lista (Formosa) y Valle Grande (Jujuy) beige: 0 mesas en el provisorio; `mapa2013` tiene build propio y no recibió el arreglo de la CNE que sí tuvieron 2017-2021 |
| PASO 2013 | Valle Grande (Jujuy) beige: ni CNE ni Wayback |
| PASO 2015 (presidente y diputados) | Antofagasta de la Sierra y Gastre beige |
| Diputados 2003 | La Pampa en color sólido (la DINE no recibió el detalle) |
| Diputados 2001 | la base (planillas por departamento) trae 2,3 % menos votos que la tabla de la Wikipedia |
| Diputados 1999 | San Luis y Santa Cruz en color sólido (la base de Ernesto no los trae; la del INAP tiene Santa Cruz por departamento, solo en %) |
| Diputados 1997 | San Luis en color sólido («Faltan Datos DN» en la base); ver si el definitivo 1995-97 de la base INAP (`datos/base8399/inap/`) lo trae |
| Diputados 1995 | Deseado extrapolado y Partido Federal de Córdoba imputado por residuo (definitivo real en la base INAP, sin usar) |
| Presidente 1995 | Deseado imputado (la base trae 221 positivos) |
| Presidente 1999 | Cavallo y otros de San Luis y Santa Cruz repartidos con los porcentajes del INAP (estimación) |
| Diputados 1993 | La Pampa: falta alguna columna (2.999 votos sin partido) |
| Diputados 1987 | 12 celdas imputadas por residuo; sin participación en Buenos Aires y Córdoba (falta el padrón) |
| Diputados 1985 | Formosa: faltan 896 votos (PSP y PS) |
| Presidente 1989, diputados 1983 y 1989 | imputaciones por residuo donde la base trae 0 (anotadas en cada LEEME) |
| **Senadores nacionales 2001-2025** (directos desde 2001, un tercio cada dos años) | sin atlas; los provisorios por mesa de la DINE (2011-2025) y PolAr (2005-2009) ya los traen |
| Capital Federal 1983-1999 | por circunscripción (28 del SVG, aproximadas), no por mesa |

## 8. Otras líneas que no están empezadas

- **Elecciones provinciales** (gobernador y legislaturas): no hay atlas antes de 2023 salvo la PBA de septiembre de 2025. El fondo DNE del AGN tiene unas 400 carpetas de provinciales de 1932 a 1987.
- **Electores de senador y senadores por la Capital** (1879-1973): solo en el visor de Capital.

## Fuentes de Cantón: usarlas primero

Pedido del usuario (22-nov-2026): para lo que falta, preferir las mismas fuentes que usa Cantón. Lo que citan sus cuadros (pies de
tabla del t. II y notas del t. I, ver `transcripciones/canton1920/NOTAS_FUENTES.md` y `transcripciones/canton5865/LEEME.md`):

| Período | Fuentes de Cantón | Disponibilidad |
|---|---|---|
| 1912-1930 | *La Prensa* y *La Nación* de los días siguientes al comicio; Memorias del Ministerio del Interior (1918-19, 1919-20, 1920-21…); anuarios estadísticos provinciales (Córdoba 1923); Diario de Sesiones de Diputados | ***La Prensa* en Internet Archive casi a diario de 1869 a 1923** (`LaPrensa_BuenosAires_AAAAMMDD`, 14.781 números; fechas en `transcripciones/laprensa_ia_fechas.txt`). Tiene completas las semanas poselectorales de 1904, 1906, 1908, 1910, 1913, 1916 y 1922; de 1924 y 1928 solo enero. *La Nación*: BNMM y hemerotecas, sin relevar |
| 1931-1942 | Memoria del Ministerio del Interior presentada al Congreso (la de 1940 para 1937 y 1940) | Memorias en Commons/Wikisource para algunos años (1870-1894 y 1924-1928 aparecen); 1931-1943 por buscar |
| 1946-1965 | Ministerio del Interior, *Resultados electorales* (1958, 1962, 1965), *Elecciones Nacionales 1954, 1957 y 1958. Resultados electorales comparativos*, *Resultados electorales comparativos 1960-1962 y 1963*; Zalduendo (1958) para 1957 | sin copia digital encontrada; el AGN (fondo DNE) tiene las planillas originales |

Aplicado a lo que falta:

- **Diputados y electores 1870-1902, electores 1904 y 1910, diputados 1906, 1908, 1910 y complementarias 1913**: *La Prensa* en Internet Archive: Cantón arranca en 1912, pero es el mismo diario que usa él (y Cantón y Jorrat para la Capital del siglo XIX).
- **Electores 1916 y diputados 1922**: *La Prensa* de abril de 1916 y de 1922 (completas en Internet Archive, salvo el 9, 10 y 11 de abril de 1922) y la Memoria del Interior 1921-22, que ya da el cuadro por distrito de la presidencial de 1922.
- **Diputados 1924**: el propio Cantón cita «*La Prensa*, 24 de marzo de 1924» (el día siguiente al comicio) en su cuadro de la Capital de 1920; ese número no está en Internet Archive. Memoria del Interior 1924-25.
- **Diputados 1928, 1931-1942**: Memorias del Interior; *La Prensa* no está en línea para esos años.
- **1946-1965**: publicaciones del Ministerio del Interior; si no aparecen, el AGN.

## Prioridades sugeridas (más voto con menos esfuerzo)

1. **Electores 1916**: Buenos Aires (borrador de *La Vanguardia*) y Capital (CD) ya están; el resto, de *La Prensa* de abril de 1916 en Internet Archive.
2. **Diputados 2013 y 1997**: Ramón Lista y Valle Grande por la consulta de la CNE (a mano, como 2017-2021) y San Luis 1997 desde la base INAP.
3. **Diputados 1924**: Memoria del Interior 1924-25 en Wikisource y Capital en el CD.
4. **1931 parcial**: Mendoza y La Rioja por departamento desde la HCDN más Capital del CD.
5. **Senadores 2001-2025**: los zips por mesa de la DINE (2011-2025) y PolAr (2005-2009) ya bajados traen la categoría; falta agregarla y armar el atlas.
6. **Todo lo que depende del AGN** (1934, 1938, 1942, diputados 1946 y 1958, presidente 1951, 1957, 1960, diputados 1963 y 1973, completar 1936/1937/1940/1963): una sola visita con el disco para el fondo DNE.
7. **1821-1826 en Buenos Aires**: la geometría de 1827 ya está; falta encontrar escrutinios por sección (AGN Sala X, Diario de Sesiones de la Sala).

## Relevamiento digitalizado 1809-1870 (25/26-nov-2026)

Se cerró la etapa de relevamiento y transcripción visual de fuentes digitales (`transcripciones/1809_1870_relevamiento/`, **`43` CSVs / `3.360` filas** validadas con [`verificar_todo.py`](file:///e:/dataeleccproyecto/transcripciones/1809_1870_relevamiento/verificar_todo.py), exit code 0; ver [`LEEME.md`](file:///e:/dataeleccproyecto/transcripciones/1809_1870_relevamiento/LEEME.md) y [`HANDOFF.md`](file:///e:/dataeleccproyecto/transcripciones/1809_1870_relevamiento/HANDOFF.md)). Novedades principales que desbloquean faltantes de las secciones 1–4:

- **1809–1820 (`01_1809_1820/`, 8 CSVs, 739 filas)**:
  - **22-may-1810 Cabildo Abierto**: `224` votos nominales cotejados contra Wikisource (`cabildo_abierto_18100522.csv`).
  - **Mar–abr 1812 (Asamblea)** y **oct-1812 (2.º Triunvirato)**: 4 secciones primarias BA (`856` boletas respaldadas en PNG, regulación de los 8 electores) y votación por rayas/ceros del 8-oct-1812 (`asa61`).
  - **Cochabamba 18-jun-1813** (`78` votos en Cabildo abierto), **Tucumán 1815–1821** (La Ciudadela, abr-1816 `214`, municipales 1818/21) y **Cabildo Abierto 16-feb-1820** (`182` votantes / `364` votos nominales + San Luis 26-feb `281` y Campaña Luján 1-jul).
- **1821–1828 (`02_1821_1828_ba/`, 4 CSVs, 970 filas)**:
  - **Series académicas** (Galimberti 2020/2021, Taccone 2023) verificadas en PNG (`630` filas).
  - **Ene-1823 por 8 parroquias** (*El Argos* N.º 7, 12 electos × 8 parroquias), **mar–may y sep 1824** (*El Argos* N.º 21/22/27/34/70: resuelto `2.247` vs `2.031` con preponderancia por parroquia/partido, `1.019` en sep-1824) y **20-mar-1825** (Ciudad + 5 secciones de campaña, *El Argos* N.º 133 / *El Nacional* N.º 14), más dictámenes de la Junta 1822/23/28.
- **1829–1852 (`03_1829_1852/`, 5 CSVs, 132 filas)**:
  - **Campaña rosista 1830–1844** (Santilli, Garavaglia, Lanteri: Quilmes, Areco, Azul/Tapalqué, Frontera sur 1838 `2.592`, 12.ª Sección 1842 `3.111`/`4.156`).
  - **Plebiscito Ciudad mar-1835** (`9.316`/`4`/`9.320`), **Ciudad nov-1842** (`5.265`–`5.253`), **Ciudad 11-abr-1852** (`73` candidatos, *El Progreso*) y **complementaria 16-may-1852** (`7` candidatos).
- **1852–1861 Estado de Buenos Aires (`04_1852_1861_ba/`, 9 CSVs, 435 filas)**:
  - **Congreso Constituyente 8-ago-1852** (Ciudad + 10 secciones, `10.214`/`10.201`), **8-sep-1853 Campaña** (10 secciones con actas numéricas + 4 no electos Ciudad), **30-oct-1853 Ciudad**, **30-mar-1856 Ciudad por 12 parroquias** (*El Nacional*, Blancos vs. Amarillas), **nov-1857 Municipales Ciudad** (*La Prensa* IA), **29-mar-1857 Ciudad**, **25-dic-1859 Convención Ciudad** (65 candidatos completos, *La Reforma Pacífica*), **23-dic-1860 Campaña** (3.ª/4.ª/5.ª secciones por partido) y **13-ene-1861 Ciudad**, más series de participación 1853–1863 (Galimberti 2023; Cordero y Galimberti 2026).
- **1852–1860 Confederación (`05_1852_1860_confed/`, 7 CSVs, 235 filas)**:
  - **Presidenciales 1854 (`106` electores) y 1860 (`125` electores)** + desempates congresales; **Entre Ríos primaria Diputados 25-may-1854** (`3.818` votos en 30 candidatos legibles); **Córdoba sep-1859 por 19 departamentos** (`3.804` Constitucionales / `3.584` impreso Contrarios), **Corrientes Capital sep-1859**, **Mendoza sep-1859** (Luján y San Vicente), **BA 9.ª Sección 29-mar-1857** (Lobos, Navarro, Monte = `218`/`646` en *La Constitución*) y *Actas de Paraná* (Wayback).
- **1862–1870 (`06_1862_1870/`, 10 CSVs, 849 filas)**:
  - **Entre Ríos Diputados 1870 por 13 departamentos** (`4.632` votantes, Schmit), **La Rioja Diputados 1870 por 9 departamentos** (exp. HCDN `6-D-1870`), **31 expedientes HCDN 1862–1870** (incl. Parroquia de La Caldera 1862 y votos dispersos Tucumán 1868), **Convención BA jul-1866** (`20` unidades Ciudad y Campaña), **BA provinciales mar-1866 por 10 parroquias** + Chivilcoy/Lobos, **Diputados Nacionales 1868 en 12 partidos BA**, **Presidencial 1868** Ciudad (`28` candidatos + `no escruto` Catedral al Norte y Barracas al Norte), Mendoza Capital (`33`) y 8 secciones de San Luis, **BA y Córdoba 1870** (Tandil `528`, Rauch `275`, 9.ª Sección/Lobos `1.348`, Ciudad, escrutinio Diputados Nacionales 5-may-1870) y **Colegio Presidencial 1862** (`133`, Senado 1862).
