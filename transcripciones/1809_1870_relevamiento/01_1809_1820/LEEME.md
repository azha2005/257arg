# Relevamiento 01_1809_1820 (1809–1820)

Carpeta de trabajo del tramo **1809–1820** (`transcripciones/1809_1870_relevamiento/01_1809_1820/`).  
Repositorio de descargas y PNGs: `fuentes/digital_1809_1870/01_1809_1820/`.  
Todas las cifras numéricas de PDFs, JPGs y periódicos fueron leídas visualmente sobre PNGs renderizados (`visual_png`); nunca se copió OCR crudo ni se convirtieron guiones, blancos o `no consta` en `0`. Todos los CSV están codificados en **UTF-8 sin BOM**.

---

## 1. Inventario de archivos CSV generados (8 archivos, 739 filas)

| Archivo | Filas | Elección / Período | Unidad y granularidad | Tipo de cifra |
| --- | ---: | --- | --- | --- |
| `cabildo_abierto_18100522.csv` | 224 | Cabildo Abierto del 22-may-1810 (Buenos Aires) | Nominal (`orden` 1–224, esquema de 8 cols) | Voto nominal literal |
| `apoderados_18110919.csv` | 3 | Elección de Triunvirato / apoderados porteños (19-sep-1811) | Ciudad de Buenos Aires | `electo_sin_cifra` |
| `asamblea_18120331_secciones_ba.csv` | 19 | Asamblea Provisional (31-mar a 3-abr-1812) | 4 secciones primarias de BA + 11 provincias (apoderados) | `votos_candidato` (ganadores y votantes por sección), `electo_sin_cifra` |
| `asamblea_oct1812_triunvirato_ba.csv` | 37 | Asamblea Extraordinaria (3-oct-1812) y ratificación del 2.º Triunvirato (8-oct-1812) | Colegio electoral (12 electores + Cabildo) y Plaza de la Victoria (BA) | `votos_candidato`, `rayas_voto_particular` (rayas/ceros y votación secreta) |
| `cochabamba_18130618_gobernador.csv` | 7 | Cabildo Abierto Gobernador Intendente (18-jun-1813, Cochabamba) | Ciudad de Oropesa del Valle de Cochabamba | `votos_candidato` (78 votos secretos) |
| `tucuman_1815_1821_tiovallejo.csv` | 6 | La Ciudadela (1815), electores (1816), municipales (1818) y asonada (1821) en Tucumán | Provincia, ciudad y 2 cuarteles | `participacion_asistentes`, `votantes_por_modalidad`, `participacion_votantes`, `participacion_firmantes` |
| `cabildo_abierto_18200216_nominal_ba.csv` | 364 | Cabildo Abierto del 16-feb-1820 (12 Representantes, BA) | Nominal: 182 ciudadanos × 2 votos | `voto_nominal` |
| `junta_1820_gaceta_bnmm.csv` | 79 | Buenos Aires (16-feb, 1-jul Campaña en Luján, 22-dic concejiles), San Luis (26-feb-1820) y Tucumán/Catamarca (17-may-1820) | Ciudad, partido de campaña y provincia | `derivado_de_nominal`, `participacion_votantes`, `electo_sin_cifra` |

*(Nota: `cabildo_abierto_18100522.csv` fue verificado contra Wikisource `Actas_capitulares_desde_el_21_hasta_el_25_de_mayo_de_1810_en_Buenos_Aires` [`wikisource_1810_subpages/08.txt`] y aprobado previamente en el tablero de verificación #18).*

---

## 2. Fuentes descargadas, PNGs renderizados (293 PNGs) y cobertura visual

Carpetas dentro de `fuentes/digital_1809_1870/01_1809_1820/`:

- `wikisource_1810_subpages/` (HTML/TXT de Wikisource para Cabildo Abierto 22-may-1810).
- `gaceta_t2_png/`: **52 PNGs** (`p338, p536, p575, p740, p760-761, p765-795, p810, p820-821, p848-856`) de `gaceta_t02_1811.pdf` (CSJN `1402`). Inspeccionados visualmente sep-oct 1811 (`p740, p760-761, p772-776, p789-790, p810, p820-821, p848-856`). El Bando del 23-sep-1811 en *Gazeta Extraordinaria* del 25-sep-1811 (`p772-773`, impr. `665-666`) reporta la elección de Chiclana, Sarratea y Passo *"por unánime votacion"*, sin desglose numérico.
- `gaceta_t3_png/`: **22 PNGs** de `gaceta_t03_1811_1813.pdf` (CSJN `1405`). Inspeccionados visualmente `p401, p421, p481-482, p487, p513, p523-525`; se halló y transcribió la elección secreta de Gobernador Intendente de Cochabamba del 18-jun-1813 (*Gazeta Ministerial* n.º 68, 18-ago-1813, `p524-525` / impr. `431-432`).
- `gaceta_t6_png/`: **34 PNGs** de `gaceta_t06_1820_1821.pdf` (CSJN `1403`), concentrados en feb-jul 1820 y Tucumán (`p024-025, p028, p033-034, p066-073, p108-109, p138-139, p149-151, p168-169, p188, p206, p218-220, p267`).
- `tiovallejo_png/`: **14 PNGs** de `tiovallejo_dt.pdf` (`p04-p10, p12-p13, p18-p23`), más lectura de texto de las páginas sin tablas (`1-3, 11, 14-17, 24-25`).
- `ravignani_idx_png/`: **24 PNGs** RGB convertidos desde JPGs de índice (`asa1` pp. `1405-1412, 1453-1454`; `asa61` pp. `789-796`).
- `ravignani_asa61_png/`: **63 PNGs** RGB (`asa6110658-686, 718-737, 749-759, 773-775.png`), leídos visualmente `658-686, 718, 721-734, 749-752, 759, 773-775`. Incluye las **21 páginas completas de boletas nominales** (`659-678`) de la elección primaria porteña del 31-mar / 2-3 abr-1812 y su regulación (`678-679`), más el acuerdo electoral del 3-oct-1812 (`723-724`) y la ratificación popular del 8-oct-1812 (`734`).
- `ravignani_asa1_png/`: **10 PNGs** de muestra (`asa1110001, 0003, 0013, 0049, 0078, 0105, 0135, 0155, 0175, 0181.png`); verificados visualmente `0049, 0078, 0105, 0135, 0155, 0175`, confirmando que `asa1` contiene la Junta Electoral de 1815–1820 (elecciones indirectas del Congreso/Cabildo ya cubiertas o excluidas en `transcripciones/1815/` y `1816_congreso/`).
- `bnmm_1820_sheets/`: **29 hojas de contacto PNG** que cubren todos los ejemplares 1820 de *El Imparcial* (`000037503`, N° 1–2) y *Legión del Orden* (`000072413`, N° 1–8). Solo *El Imparcial* N° 2 (`p. 32`, 26-dic-1820) trajo la nómina de 14 cargos concejiles sin cifras.
- `bnmm_1821_sheets/`: **45 hojas de contacto PNG** que cubren *Legión del Orden* (`000072413`, N° 9–10, ene-1821) y *El Imparcial* (`000037503`, N° 3–11, ene-mar 1821, cerrando en p. 199 donde consta *"Este periódico terminó en este núm.º"*). Sin actas ni escrutinios electorales en los ejemplares de 1821 (en las hojas revisadas: `000072413` completo, y `p01-04`, `p05-08` de N07-N11 y `p13+` de N03-N11 de `000037503`).

---

## 3. Controles aritméticos y reservas documentales

- **Cabildo Abierto 22-may-1810 (`cabildo_abierto_18100522.csv`)**: 224/224 `texto_literal` coinciden con `08.txt` de Wikisource; se corrigieron 5 desfasajes menores entre `votante` y `cargo_o_tratamiento` (órdenes 49, 67, 125, 127 y 194).
- **Elección primaria BA 31-mar / 2-3 abr-1812 (`asamblea_18120331_secciones_ba.csv`)**:
  - Total de boletas numeradas en las 4 secciones de Buenos Aires = `263 + 236 + 231 + 126 = 856` cédulas.
  - **Reserva en Sección 3.ª**: la cédula n.º 58 (`José Lorenzo del Castillo`) figura impresa dos veces seguidas en `asa61` p. 672, conservando numeración hasta 231.ª.
  - La regulación oficial (`pp. 678-679` y *Gazeta Ministerial* 3-abr-1812 p. 683) solo consigna totales numéricos para los 8 electores vencedores (`46, 41, 57, 33, 42, 29, 39, 33`). Las 856 boletas nominales íntegras quedan respaldadas en PNGs (`asa6110659`–`678`) por si luego se desea tabular cada candidato no electo.
- **Octubre de 1812 (`asamblea_oct1812_triunvirato_ba.csv`)**:
  - 3-oct-1812 (12 electores + Cabildo = 24 votantes × 4 votos): los 14 candidatos a diputados por Buenos Aires suman exacto `16+15+13+11+10+8+7+5+5+2+1+1+1+1 = 96` votos. Suplentes por provincia: Tucumán `20+2+2 = 24`, La Rioja `13+7+2+1+1 = 24`, Mendoza `20+2+2 = 24`, Córdoba `17+16+8+7 = 48` (2 cargos), Corrientes `24`.
  - 8-oct-1812 (ratificación popular por rayas y ceros, `asa61` p. 734): Passo `96+87 = 183`; Peña `172+12 = 184`; Álvarez Jonte `147+35 = 182` (**reserva textual**: en el manuscrito se testó `"setenta y dos"` y se corrigió a `"quarenta y siete"`, transcribiéndose literal `ciento ([setenta y dos]) quarenta y siete`); Julián Álvarez recibió voto particular (`73` rayas).
- **Cochabamba 18-jun-1813 (`cochabamba_18130618_gobernador.csv`)**: votación secreta en papel separado ante escribanos (`46+23+3+3+1+1+1 = 78` votos exactos; el clero se retiró antes de votar).
- **Tucumán 1815–1821 (`tucuman_1815_1821_tiovallejo.csv`)**: en 26-abr-1816 `34 + 180 = 214` votantes (+27 descalificados). **Reserva 1818 (p. 12)**: la autora indica `37` votantes sobre `~1700` habitantes y anota `"el 0,45% de la población total"`; se conserva el dato literal en observaciones (`37 / 1700 = 2,18 %`).
- **Cabildo Abierto 16-feb-1820 (`cabildo_abierto_18200216_nominal_ba.csv` y `junta_1820_gaceta_bnmm.csv`)**:
  - 182 ciudadanos votantes × 2 candidatos = **364** menciones nominales (`182` pares exactos).
  - **Reserva nominal**: 20 boletas dicen `"Dr. Anchorena"` sin nombre de pila (`junta_1820_gaceta_bnmm.csv` fila 7), sin distinguir entre Tomás Manuel y Juan José Cristóbal de Anchorena (ambos resultaron electos). Los 12 primeros candidatos normalizados coinciden 100 % con la proclama del Bando del 17-feb-1820 (`p. 60` / PDF `p. 71`).
- **Campaña 1-jul-1820 (`junta_1820_gaceta_bnmm.csv` filas 53–62)**: **reserva de atribución**: en el acta de Luján (`p. 218`) firman 10 diputados pero Quiroga figura sin partido en el primer párrafo, y el oficio de Santos Lugares (`p. 219`) asigna San Pedro a Villalta, Salto a Villar y Fortín de Areco a Quiroga; se conserva la atribución textual del oficio y se documenta la discrepancia.
- **Concejiles 22-dic-1820 (`El Imparcial` N° 2)**: nómina sin cifras; difiere parcialmente de `transcripciones/1815/listas_ciudad_1815_1821.csv` (15-dic-1820).

---

## 4. Pistas cerradas / vacíos para Wikipedia Library o archivo físico

1. **Acuerdos del Extinguido Cabildo de Buenos Aires, Serie IV, Tomo IV (años 1810–1811)**: **no está digitalizado en Internet Archive**. El ítem `acuerdosdelextin06buen` corresponde a la *Serie II, Tomo VI (1727–1733)*, y `AcuerdosDelExtinguidoCabildoDeLaCiudadDeBuenosAires` corresponde a la *Serie IV, Tomo III (1808–1809)*. Se necesita consultar Serie IV t. IV en repositorio físico o catálogo externo para verificar si las actas capitulares conservan cómputos del 19-sep-1811 (apoderados / Triunvirato).
2. **Elección de la Junta de Representantes de fines de abril de 1820 (Buenos Aires)**: *Gaceta de Buenos Aires* t. VI (`p168`, 24-abr-1820) exhorta a votar y desde el 10-may-1820 (`p176+`) publica las sesiones de la Junta ya instalada, **sin imprimir escrutinio numérico** de esa votación. Buscar en prensa porteña paralela no incluida aquí (*El Año Veinte*, *Despertador Teofilantrópico* u hojas sueltas en AGN / Hemeroteca BNMM) o Archivo de la Sala de Representantes (AHPBA).
3. **Escrutinio completo de no ganadores de marzo–abril de 1812 (`asa61` pp. 659–678)**: fuente primaria ya descargada en `ravignani_asa61_png/asa6110659.png`..`678.png`. Queda disponible para eventual transcripción integral de las 856 boletas nominales si se requieren votos de segundas minorías por sección.
4. **Hojas centrales (`p09-12`) de *El Imparcial* 1821 N03–N11**: las portadas (`p01-04`) y finales (`p13+`) inspeccionadas mostraron que los números de 1821 versan sobre política europea, educación y polémica con el P. Castañeda; queda verificable en `bnmm_1821_sheets/` si se desease lectura íntegra línea por línea.
