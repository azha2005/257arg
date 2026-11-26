# Relevamiento electoral Buenos Aires (1821–1828) — `02_1821_1828_ba`

## 1. Archivos generados (`out_dir`)

Todos los CSV están codificados en **UTF-8 sin BOM**, siguen el esquema estándar de **17 columnas** y fueron verificados visualmente sobre PNGs (sin copiar OCR crudo ni convertir guiones/blancos/`no hubo` en `0`).

| Archivo | Filas de datos | Cobertura principal | Método |
|---|---:|---|---|
| [series_academicas_ba_1815_1862.csv](file:///e:/dataeleccproyecto/transcripciones/1809_1870_relevamiento/02_1821_1828_ba/series_academicas_ba_1815_1862.csv) | 630 | Galimberti 2020 (Cuadro 3 y apéndices 1821–1860), Galimberti 2021 (Sección V abr-1824 y campaña 1820s) y Taccone 2023 (elecciones porteñas 1824) | `visual_png` |
| [elecciones_ba_1824_1825_argos_nacional.csv](file:///e:/dataeleccproyecto/transcripciones/1809_1870_relevamiento/02_1821_1828_ba/elecciones_ba_1824_1825_argos_nacional.csv) | 145 | Escrutinios 1824–1825 en *El Argos* y *El Nacional*: Congreso 28-mar-1824 (preponderancia por parroquia/partido y escrutinio 10-may), Gobernador 01-abr-1824, Representantes 18-abr-1824 (Ciudad + Flores + San Isidro), Presidente de Sala 01-may-1824 y Representantes 20-mar-1825 (Ciudad + 5 secciones de campaña) | `visual_png` |
| [elecciones_ba_1823_1824_argos_parroquias.csv](file:///e:/dataeleccproyecto/transcripciones/1809_1870_relevamiento/02_1821_1828_ba/elecciones_ba_1823_1824_argos_parroquias.csv) | 133 | Representantes 3.ª Legislatura (ene-1823, *El Argos* N.º 7, 12 electos por 8 parroquias + total, 108 filas) y complementaria de Ciudad por M. Escalada (05-sep-1824, *El Argos* N.º 70, 25 candidatos, suma 1.019, 25 filas) | `visual_png` |
| [junta_representantes_ba_1822_1828.csv](file:///e:/dataeleccproyecto/transcripciones/1809_1870_relevamiento/02_1821_1828_ba/junta_representantes_ba_1822_1828.csv) | 62 | Dictámenes y decretos de aprobación de actas del *Diario de Sesiones de la H. Junta de Representantes* (1822, 1823 y 1828; excluye 1827), incl. complementaria Ciudad 13-jul-1828 (Cernadas y Peña, 1.184 y 1.185 sufragios) | `visual_png` |
| **Total** | **970** | | |

**PNGs generados/verificados en `raw_dir` (385 en total):**
- `renders/academic/`: 35 PNGs
- `renders/argos/`: 112 PNGs (incl. recortes a 320 DPI de tablas de 1823-01, 1824-03/04/05/09)
- `renders/nacional/`: 16 PNGs
- `renders/diario_junta/`: 162 PNGs
- `renders/gaceta_mercantil/`: 28 PNGs
- `ravignani/`: 32 PNGs convertidos a RGB desde JPG (índices de tomos II y III)

---

## 2. Cobertura por bloque y controles negativos

1. **Series académicas de base**: completadas y verificadas aritméticamente contra las láminas (`galimberti_2020_iehs_p*.png`, `galimberti_2021_tyc_p*.png`, `taccone_2023_dialnet_p*.png`).
2. **BNMM *El Argos* (`001184878`, 1821–1825) y *El Nacional* (`000038658`, 1824–1825)**: se indexaron 251 PDFs de *El Argos* (220 previos + 31 descargados de ene-feb 1823 y ago-sep 1824) y 26 PDFs de *El Nacional*. Se leyeron visualmente todos los escrutinios numéricos hallados (ene-1823 por parroquia; mar/abr/may/sep 1824; mar 1825). No se hallaron planillas numéricas desagregadas de 1821 ni 1822 en los ejemplares disponibles de *El Argos* en BNMM.
3. **BNMM *Diario de Sesiones de la H. Junta de Representantes* (`000981043`, 1822, 1823, 1828)**: se indexaron 152 PDFs (excluyendo 1827). El Diario no imprime tablas de votos por parroquia ni por candidato (salvo mención oral de 1.184 y 1.185 votos para Cernadas y Peña en la sesión del 16-jul-1828 y ">2.000" votantes frente a 539 peticionantes en el debate del 03-jun-1828), pero sí consigna todos los dictámenes, electos aprobados por ciudad y sección de campaña, anulaciones/devoluciones (Arrecifes, Salto, Areco, Pergamino, Rojas en jun-1828) y observaciones de irregularidades (Quilmes/Ensenada/Magdalena y San Vicente en 1823; Monte en 1822).
4. **BNMM *La Gaceta Mercantil* (`001196977`)**:
   - **1823**: la colección de BNMM comienza el **01-oct-1823** (`BNA_S001196977_18231001N0001.pdf`); por lo tanto, las ventanas feb–may y sep de 1823 no existen en el fondo digitalizado.
   - **1825, 1826 y 1828 (feb–may y sep)**: se indexaron y buscaron 352 PDFs (21–25 ejemplares por mes). Control negativo: no aparecieron escrutinios primarios por parroquia ni listas de votación de Buenos Aires en dichas ventanas (se verificaron visualmente debates congresales sobre diputaciones de Santiago del Estero/Tucumán y leyes 167/168 de mayo 1826, notas sobre Bolivia/Córdoba/Salta del 03-may-1826 y la carta de reforma electoral del 02-sep-1828; los listados parroquiales de sep-1826 corresponden a la sección *Estadística* de bautismos/muertos).
5. **Ravignani Digital *Asambleas Constituyentes Argentinas* (`asa1`, `asa2`, `asa3`)**:
   - Los 32 PNGs ya convertidos en `raw_dir/ravignani/` (`asa2_p0200..0203`, `0384..0387`, `0621..0624`, `0877..0880`, `1154..1157`, `1425..1428` y `asa3_p1417..1424`) son índices de materias de los tomos II y III.
   - Al intentar descargar páginas de sesiones/diplomas (`asa1` pp. 889+, `asa2` t. VI feb-1826, `asa3` jun/ago-1826) durante este relevamiento, `ravignanidigital.com.ar` devolvió **HTTP 403 Forbidden** tanto a `urllib` como a `curl.exe`, y Wayback Machine CDX no devolvió capturas de esas imágenes. Queda documentado como bloqueo de acceso.

---

## 3. Discrepancias y notas críticas observadas

- **Congreso 28-mar-1824**: *El Argos* N.º 34 (12-may-1824) imprime **D. Julian S. Agüero = 2.247** (no 2.241 como figuraba en el dossier previo) y **D. Manuel Moreno = 2.031**, confirmando la anulación de Pilar, Capilla del Señor y Fortín de Areco.
- **Representantes 18-abr-1824 (San Isidro)**: *El Argos* N.º 27 (21-abr-1824) registra **Echevarría = 112 votos**, mientras Galimberti 2021 y Taccone 2023 consignan **118** (en los CSV se conserva el literal de cada fuente).
- **3.ª Legislatura (ene-1823, *El Argos* N.º 7)**: en 7 de los 12 electos la suma de las 8 parroquias coincide exactamente con la columna `Votos.`; en los 5 restantes el impreso presenta diferencias respecto de la suma horizontal de sus columnas: Arroyo (1.937 impreso vs 1.938 suma), Alagon (2.059 vs 2.045), Lezica (1.984 vs 1.974), Marcelino Rodriguez (1.913 vs 1.883) y Juan Pedro Aguirre (1.884 vs 1.934). Se conservan todos los literales impresos con la observación correspondiente.
- **Numeración de la Legislatura de 1828**: el *Diario de Sesiones* N.º 105 (03-jun-1828) la denomina "séptima Legislatura", mientras la portada de *Leyes y Decretos* del Tomo 6 la titula "8.ª Legislatura".

---

## 4. Exclusiones respetadas

No se duplicaron datos de `transcripciones/1815/` (BA 1815), `transcripciones/1827/` (BA 1827) ni los números ya descartados/revisados de *La Gaceta Mercantil* 1824 (n.º 126, 144, 145, 154, 183, 191, 192, 200 y 267 en `VERIFICACION_DOSSIER.md`).

---

## 5. Leads cerrados para Wikipedia Library / Etapa 2

1. **Asambleas Constituyentes Argentinas (Ravignani, t. I pp. 889+, t. II–III)**: obtener edición impresa o digital alternativa (HathiTrust / JSTOR / bibliotecas universitarias) ante el HTTP 403 de `ravignanidigital.com.ar`, priorizando la elección presidencial del 7–8 de febrero de 1826, las actas/diplomas de Capital del 13 de junio de 1826 (`asa3` pp. 4–15) y los debates de Córdoba/Salta del 21 de agosto de 1826 (`asa3` pp. 437–445).
2. **Prensa porteña ausente o parcial en BNMM (1821–1828)**:
   - *El Centinela* (1822–1823), *El Correo de las Provincias* (1822–1823), *El Republicano* / *El Mensagero Argentino* (1825–1826) y *El Tiempo* / *El Porteño* (1828) para buscar planillas por parroquia y sección de campaña de **may/jul 1821**, **ene 1823 (candidatos derrotados y campaña)**, **jul–ago 1826** (diputados al Congreso por la Capital tras los decretos 167/168 de mayo 1826) y **may–jul 1828** (escrutinio por parroquia de la 7.ª/8.ª Legislatura y complementaria de julio).
   - *La Gaceta Mercantil* fuera de las ventanas revisadas en BNMM: junio–agosto de 1826 y junio–agosto de 1828 (para eventuales escrutinios de las renovaciones de mitad de año).
3. **AGN Sala X (actas manuscritas primarias 1821–1828)**: cotejo de las actas parroquiales y de campaña citadas por Galimberti (2020, 2021) para desagregar las elecciones rurales de la década de 1820 donde la prensa solo publicó ganadores o totales globales.
