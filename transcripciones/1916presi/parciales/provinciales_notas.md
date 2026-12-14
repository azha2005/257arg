# Búsqueda en hemerotecas provinciales, archivos y repositorios — Electores de presidente (2 de abril de 1916)

Relevamiento realizado por `@provinciales` sobre las cinco vetas asignadas para recuperar cifras departamentales de **electores de presidente** en los 127 polígonos faltantes.

## 1. Hallazgo principal: *La Reacción* (Rosario, 1916)

A través del *Mapa de la Prensa Argentina Digitalizada* (CONICET/UNSAM, v. agosto 2026) se localizó el diario rosarino ***La Reacción*** en la Colección Histórica Digital de la Biblioteca Argentina "Dr. Juan Álvarez" (`https://www.biblioargentina.gob.ar/prensa-historica/LaReaccion/LaReaccion1916.htm`), en acceso abierto completo (PDFs diarios con texto OCR y escaneo de alta nitidez).

- Se descargaron los números del **3 al 25 de abril de 1916** (excepto 22-abr, inexistente en índice) en `_local/provinciales1916/lareaccion/`.
- Se indexaron todas las páginas con cobertura electoral (principalmente p. 5, y p. 9 del 9-abr) usando el OCR solo para localizar despachos, y se renderizaron recortes por cuadrantes/franjas a 2.2x en `_local/provinciales1916/img/` para leer **cada dígito a ojo** con `read_file`.
- Resultado: **24 filas departamentales** cargadas en [`provinciales.csv`](file:///e:/dataeleccproyecto/transcripciones/1916presi/parciales/provinciales.csv), todas cotejadas contra `departamentos_1914`, `wiki_provincias_1916.json` y los votos a diputados de Cantón (`transcripciones/1916dip/canton_diputados_1916/celdas_1916.csv`).

### Desglose de las 24 filas (11 inéditas frente a `prensa_resto.csv` y 13 en común / cotejo)

| Provincia | Nuevas exclusivas (11) | También presentes en `prensa_resto.csv` (13) | Notas clave |
|---|---|---|---|
| **Santa Fe** (3 de 4 faltantes) | **Constitución**, **Vera** | **Las Colonias** | **Vera** (`676` UCR) suma exacto con el acumulado previo (`23.414 + 676 = 24.090`) de la tabla provincial de Wikipedia. En **Las Colonias**, *La Reacción* imprime `2.797` DIS frente a `2.707` de *La Época*. **General Obligado** no figura por separado, pero entre Constitución y Vera el acumulado UCR salta `+2.851` (compatible con Cantón diputados `2.835`). |
| **San Juan** (1 de 15 faltantes) | **Concepcion** | — | 10 mesas completas (`608` UCR, `758` CON, `38` PS, `50` en blanco), separa explícitamente electores de diputados (`lr_19160405_p5_br.png`). |
| **Catamarca** (8 de 12 faltantes) | **Capital**, **Ambato**, **Valle Viejo**, **Piedra Blanca** | **Capayan**, **Paclin**, **Poman**, **Tinogasta** | **Capital** (`18` mesas) cierra con `1.362 / 833 / 39`. La suma UCR de Capital+Ambato+Valle Viejo+Piedra Blanca (`1.619`) cierra exacta con el acumulado del despacho. En **Capayán** (7 mesas, mesa 3 protestada; `480` PDP vs `450` en *La Época*) la Junta anuló el 7-abr las mesas observadas sin llamar a complementarias. **Tinogasta** lleva reserva por 2 mesas observadas escrutadas el 7-abr (*La Prensa* aporta esas 2 mesas). |
| **Corrientes** (11 de 17 faltantes) | **Empedrado**, **Itati**, **San Luís del Palmar** | **Capital**, **Curuzu Cuatia**, **General Paz**, **Esquina**, **San Miguel**, **Mburucuya**, **Monte Caseros**, **Lavalle** | En **General Paz** se suman el despacho del 12-abr y la mesa suspendida del 13-abr (`422/547/1220`). En **Lavalle**, el resumen del 12-abr (`993/229/664`) corrige la probable errata telegráfica `395` del 11-abr y concuerda con Cantón diputados (`1.008` UCR). Diferencias menores en Capital, Esquina (`331` vs `231` CON) y Monte Caseros quedan documentadas en `reserva`. |
| **Entre Ríos** (1 de 14 faltantes) | **Paraná** | — | El despacho del 7-abr (`lr_19160408_p5_br.png`) declara «Terminó el escrutinio del departamento Paraná» (`4.626` UCR, `3.887` PDP, `147` PS; diputados `4.621 / 3.968 / 158`), pero suma `8.660` frente a `10.922` votantes en Cantón diputados (`6.205 / 4.455`); queda con `reserva` explícita por posible recorte urbano o mesas anuladas (3 mesas de María Grande y Hernandarias van a complementarias). |

### Despachos parciales o dudosos descartados en *La Reacción* (no incluidos en el CSV)
- **Corrientes, Concepción** (`lr_19160412_p5_bl.png`, desp. 11-abr): el texto imprime `Conservadores: electores 272, diputados 278; radicales: electores 576, diputados 229`, omitiendo el rótulo de demócratas antes de `229` (que Cantón da a Liberales `234`). Resuelto en `prensa_resto.csv` vía *La Prensa* / *La Época*.
- **Catamarca, Santa Rosa** (`236` PDP en 3 mesas, sin UCR) y **La Paz** (`190/196` en 3 mesas; Cantón tiene `551/673`): parciales iniciales incompletos (`lr_19160405_p5_bl.png`).
- **San Luis, Capital** (`lr_19160407_p5_tr.png`): «20 mesas de la ciudad» (`919` pop., `910` dem., `446` rad.) cubre solo el casco urbano (`2.275` votos frente a `3.252` votantes en Cantón).
- **Jujuy, Capital** (`lr_19160406_p5_br.png`): `489 / 332` es parcial inicial (Cantón da `1.016 / 843`). El despacho de **San Antonio** del 7-abr (`970 / 1.193`, `lr_19160407_p5_br.png`) es acumulado provincial, no departamental.
- **Salta, Capital** (`lr_19160405_p5_tr.png`): solo mesas 1–19 parciales.

---

## 2. Estado de las demás vetas exploradas (sin más hallazgos aprovechables)

### Veta 1: San Juan — Archivo Digital Biblioteca Popular Sociedad Franklin (`bibliotecafranklin.org.ar`)
- Se inspeccionaron todos los títulos digitalizados en `https://bibliotecafranklin.org.ar/archivo-digital`: el único periódico con volumen de **1916** es ***Debates*** (el resto —*El Porvenir*, *La Provincia*, *El Orden*, *La Ley*, *El Heraldo*, *La Libertad*, *El Ciudadano*, *El Zonda*— corresponde a otros años).
- En `https://bibliotecafranklin.org.ar/archivo-digital/debates/1916` figuran los meses `01, 02, 03, 05, 07, 08, 09, 10, 11`: **abril de 1916 (`1916/04`) y junio (`1916/06`) no están digitalizados** (`m1-e0065` del 31-mar salta a `m1-e0066` del 2-may).
- Se buscaron términos (`electores`, `escrutinio`, `colegio`, `elecciones`, `presidente`, `yrigoyen`, `rojas`, `vidart`, `jáchal`, `concentración`) con filtro `anio=1916` y se bajaron e inspeccionaron a ojo páginas de mayo (`m1-e0066`, 2-may) y fines de julio (`m2-e0021` y `m2-e0022`, 28 y 29-jul, en `_local/provinciales1916/debates/`): traen crónica política local y balances municipales, sin cuadros de escrutinio del 2 de abril.

### Veta 2: Hemeroteca Digital BNMM (`hemerotecadigital.bn.gob.ar` / Trapalanda)
- `trapalanda.bn.gov.ar` ya no resuelve DNS (fondo migrado a `hemerotecadigital.bn.gob.ar`).
- Se listaron los 168 periódicos argentinos del portal y se verificaron los títulos de 1916:
  - ***La Nación*** (`collection/001197445/nacion`): marcado **`ACCESO RESTRINGIDO`** («Este título está sujeto a derechos de propiedad intelectual», consulta solo presencial en sala; el índice remoto salta de `1910` a `1927`).
  - ***El Hogar*** (`001186006`): acceso solo *in situ*.
  - ***The Southern Cross*** (`001220104`) y ***La Unión*** de Río Gallegos (`001198515`): años digitales saltan `1915 -> 1917` (sin 1916 online).
  - ***El Diario Español*** (`001185613`) y ***El Progreso*** (`001186805`): devuelven página no encontrada en `/collection/<id>`.
  - ***Crítica***, ***La Vanguardia***, ***La Protesta*** y ***PBT*** (también en IA/CeDInCI) quedaron cubiertos por `@critica` y `@prensa-resto`.

### Veta 3: Mapa de la Prensa Argentina Digitalizada (CONICET/UNSAM) y archivos provinciales
- Se descargó el dataset completo desde CONICET Digital (`https://ri.conicet.gov.ar/handle/11336/298512`, `Mapa_de_la_Prensa_Argentina_Digitalizada_v_1__2_.xlsx`, actualización agosto 2026, 765 filas) en `_local/provinciales1916/Mapa_Prensa_Argentina_Digitalizada.xlsx`.
- Solo **34 registros** cubren el año 1916 en todo el país. Además de *La Reacción* (Rosario) y *Debates* (San Juan), figuran:
  - ***La Nación*** y ***La Prensa*** en **Center for Research Libraries (`digitalcollections.crl.edu`)**: bloqueados por desafío JS/captcha de AWS WAF (`HTTP 202`, `x-amzn-waf-action: challenge`), respetado sin eludir.
  - ***Caras y Caretas*** (BNE), ***Fray Mocho***, ***La Nota*** y ***Mundo Argentino*** (IAI Berlín): semanarios ilustrados sin actas ni desgloses departamentales de escrutinio.
  - **Hemeroteca Municipal de Catamarca** (`hemerotecamunicipal.apps.cc.gob.ar`): digitalizados solo 1857–1859, 1870–1871 y 1931 en adelante (sin 1916).
  - **Archivo Histórico de Tucumán**: acceso *in situ* (y sin 1916).
  - **Entre Ríos, Salta, Corrientes, San Luis, Santiago del Estero, Jujuy y Córdoba**: sin diarios provinciales de 1916 digitalizados en acceso remoto en el inventario.

### Veta 4: Hemeroteca Digital de Santa Fe
- `https://www.santafe.gov.ar/hemerotecadigital/` continúa devolviendo **HTTP 503 Service Unavailable** (`hemerotecadigital.santafe.gov.ar` no resuelve).
- Las consultas CDX a Wayback Machine (`santafe.gov.ar/hemerotecadigital*`) vencieron por timeout.
- En Internet Archive (`archive.org/advancedsearch.php`) no aparecen ejemplares de *Nueva Época* (Santa Fe) de 1916 ni de *El Diario* (Paraná) o *La Provincia* (Salta) de 1916.

### Veta 5: Repositorios universitarios, CONICET, SciELO, Redalyc, Wikimedia Commons
- Consultas directas a la API de CONICET Digital (`ri.conicet.gov.ar/server/api/discover/search/objects`), SEDICI-UNLP, RDU-UNC, Memoria Académica-FaHCE, SciELO Argentina, Redalyc, Internet Archive y Wikimedia Commons:
  - Los trabajos académicos hallados (ej. Macor, Tcach, Tato, Alonso, investigaciones sobre intervenciones en Corrientes y Salta o radicalismo santafesino/mendocino) discuten procesos políticos o totales de Colegio Electoral/provinciales, sin reproducir cuadros departamentales de votos de **electores** de 1916 para las provincias faltantes.
  - En Internet Archive solo figuran los dos tomos de Darío Cantón (*Materiales para el estudio de la sociología política*, 1968), que para 1916 traen diputados nacionales (ya transcriptos en `transcripciones/1916dip/`), no electores presidenciales.

---

## 3. Inventario de archivos locales (`_local/provinciales1916/`)
- `lareaccion/LaReaccion19160403.pdf` .. `LaReaccion19160425.pdf` (22 PDFs diarios).
- `img/lr_19160404_p5_*.png`, `lr_19160405_p5_*.png`, `lr_19160406_p5_*.png`, `lr_19160407_p5_*.png`, `lr_19160408_p5_*.png`, `lr_19160408_p8_top.png`, `lr_19160409_p9_*.png`, `lr_19160410_p5_*.png`, `lr_19160411_p5_*.png`, `lr_19160412_p5_*.png`, `lr_19160413_p5_*.png`, `lr_19160414_p5_*.png`, `lr_19160415_p5_*.png`, `lr_19160418_p5_*.png`, `lr_19160419_p5_*.png`, `lr_19160420_p5_*.png`, `lr_19160423_p5_*.png`, `lr_19160425_p5_*.png`.
- `debates/`: páginas de *Debates* (San Juan, Biblioteca Franklin, 2-may y 28/29-jul-1916).
- `Mapa_Prensa_Argentina_Digitalizada.xlsx`: inventario CONICET/UNSAM (ago-2026).
- `lareaccion_electoral.txt`, `lareaccion_hits.txt`, `lareaccion_index.txt`, `lareaccion_p5_clean.txt`, `lareaccion_dept_hits.txt`: índices de trabajo locales.
