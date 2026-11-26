# Relevamiento Electoral: Confederación Argentina (1852–1860)

Directorio de salida: `transcripciones/1809_1870_relevamiento/05_1852_1860_confed/`  
Repositorio documental de crudos y PNGs: `fuentes/digital_1809_1870/05_1852_1860_confed/`  
Responsable: `w-1852-1860-confed` (con subtramo complementario de `@confed-otros` integrado y aprobado en #50 y #55)

---

## 1. Resumen de entregables (7 CSVs UTF-8 sin BOM, 17 columnas, `visual_png`)

Se relevaron **7 archivos CSV** con un total de **235 filas de datos** (todos verificados sin BOM, 17 columnas exactas, sin ceros inventados y sin duplicados de clave):

1. **`eleccion_presidencial_18540220.csv`** (**60 filas**)
   - **Elección**: Presidente y Vicepresidente de la Confederación Argentina (escrutinio del Congreso General Constituyente, Santa Fe, 20-feb-1854, sobre Juntas Electorales de nov-1853) + desempate congresal de Vicepresidente por art. 80 CN.
   - **Cobertura**: 11 provincias sufragantes (106 electores: Urquiza 94, Fragueiro 7, Zuviría 1, Virasoro 1, V. López 1, J. M. Paz 1, P. Ferré 1; Vicepresidencia: Carril 35, Zuviría 22, Fragueiro 20, Alvarado 13, Virasoro 8, Alberdi 7, Ferré 1; desempate Congreso: Carril 17 vs. Zuviría 1 = 18 diputados) + 2 filas `sin_dato` explícitas para **Tucumán** y **Santiago del Estero** (no remitieron actas a tiempo por guerra civil).
   - **Cierre aritmético**: Exacto (`106 = 106` por suma provincial y por total nacional impreso; `18 = 18`).
   - **Fuentes visuales**: *El Nacional Argentino* N° 84 (02-mar-1854, pp. 1–2) y Ravignani *Asambleas Constituyentes Argentinas* t. IV (`asa4`), pp. 670, 674–680.

2. **`eleccion_presidencial_18600206.csv`** (**46 filas**)
   - **Elección**: Presidente y Vicepresidente de la Confederación Argentina (escrutinio del Congreso Federal Legislativo, Paraná, 06-feb-1860, sobre Juntas Electorales de oct/nov-1859) + desempate congresal de Vicepresidente por art. 80 CN.
   - **Cobertura**: Las 13 provincias confederadas (125 electores: Derqui 72, Fragueiro 46, Carril 4, Alberdi 2, Guido 1; Vicepresidencia: Marcos Paz 49, Pedernera 45, Virasoro 17, Pujol 12, Alberdi 1, Derqui 1; desempate Congreso: Pedernera 32 vs. Paz 22 = 54 legisladores nominales).
   - **Nota de cotejo**: El N° 1151 (11-feb-1860) duplicó por error de imprenta a Posse en ambas columnas; el acta oficial rectificada en N° 1153 (14-feb-1860, p. 2) consigna 32 a Pedernera y 22 a Paz (el parte preliminar N° 1147 p. 3 daba 21 y 31). También se cotejó el parte periodístico preliminar N° 1095 (04-dic-1859, p. 2).
   - **Cierre aritmético**: Exacto (`125 = 125` por provincia y por total nacional impreso; `54 = 54`).

3. **`entre_rios_1854_diputados_senadores.csv`** (**35 filas**)
   - **Elección primaria de Diputados Nacionales (Capital Provisoria y Territorio Federalizado / Entre Ríos)**: elección del 25-may-1854 (decreto 03-may-1854, N° 99 p. 1), escrutinio de la mesa central en Paraná el 13-jun-1854 (*El Nacional Argentino* N° 111, 15-jun-1854, p. 1). Incluye registros de Capital/Paraná (+ Diamante), Nogoyá, Victoria, Concepción del Uruguay (+ Villaguay) y Gualeguaychú (enviados cerrados por indisposición de Bernardo R. Goyrí); faltó Concordia.
   - **Cifras**: 32 filas nominales (3.818 votos sumados en 30 candidatos legibles: Diógenes Urquiza 1.575, Juan José Alvarez 1.269, Angel Elías 743, José L. Acevedo 50, Benjamín Victorica 50, etc.). **Sobreimpresión crítica**: las líneas 4 y 5 (`Nicanor Molinas` y `Bernardo R. Goiri`) están impresas una encima de la otra en el ejemplar BNMM; en recorte de 900 DPI (`18540615N00111_p1_zoom_molinas_goiri.png`) no son legibles con certeza (`votos_num` vacío con `[sobreimpreso ilegible]`, sin inventar dígitos). Voto múltiple por 2 diputados.
   - **Senadores Nacionales (Junta Electoral, 11-jun-1854)**: 3 filas (`José M. Galán = 6`, `José L. Acevedo = 6`, `Antonio Crespo = 2`; 7 electores de 8 presentes — faltó Concordia — votando por 2 senadores cada uno = 14 votos nominales; no sumar).

4. **`voto_primario_cordoba_corrientes_mendoza_1859.csv`** (**37 filas**)
   - **Córdoba (sep-1859, elección primaria de electores presidenciales)**: *El Nacional Argentino* N° 1036 (24-sep-1859, p. 3, reproduciendo *La Confederación* del 20-sep-1859). Cuadro por 19 departamentos: *Los Constitucionales* en 10 departamentos (`3.804` votos; suma exacta `3.804`) y *Los Contrarios* en 9 departamentos (suma aritmética de los 9 renglones = `3.358`, aunque el total impreso literal dice **`3584`**, diferencia de 226 votos preservada y documentada). Cada departamento lista únicamente los votos de la fracción vencedora/atribuida allí.
   - **Corrientes Capital (6, 7 y 8-sep-1859, elección primaria de 12 electores presidenciales)**: *El Nacional Argentino* N° 1036 (24-sep-1859, p. 3). 12 candidatos individuales entre `416` (José L. Garrido) y `381` (Henrique Blanco / José Navarro); voto múltiple por 12 electores (no sumar).
   - **Mendoza (04-sep-1859, primer día en departamentos)**: *El Nacional Argentino* N° 1043 (03/04-oct-1859, p. 3): mesas escrutadoras en **Luján** (`Causa Nacional = 270`, `Oposición = 100`) y **San Vicente** (`Causa Nacional = 60`, `Contraria = 30`). Ciudad suspendida hasta el 11-sep-1859.

5. **`provinciales_y_diplomas_confed_1854_1860.csv`** (**4 filas**)
   - **Gobernador de Tucumán (16-mar-1860)**: Sala de Representantes / cuerpo electoral (*El Nacional Argentino* N° 1206, 18-abr-1860, p. 3): `Salustiano Zavalía = 21`, `Rodríguez = 20` (`41` votantes, `votos_colegio_legislativo`).
   - **Buenos Aires Legislatura Provincial (25-mar-1860)**: parte reproducido en Paraná (*El Nacional Argentino* N° 1195, 02/03-abr-1860, p. 3, c. *El Comercio del Plata*): lista `Club Libertad` Ciudad (`3.366` Senadores, `3.365` Representantes) + detalle cualitativo de secciones de campaña (1ª anulada; triunfos en 2ª, 3ª, 6ª, 7ª, 9ª y 11ª sin cifras numéricas).

6. **`comercio_corrientes_1854_1856.csv`** (**12 filas**, subtramo `@confed-otros`)
   - **Fuente**: *El Comercio* (Corrientes, `bnmm_001317119`, 89 PDFs con re-triaje OCR L/R ≥2200 px `-l eng`).
   - **Contenido**: Gobernador de Mendoza (20-abr-1856, N° 297 p. 2: Juan C. Moyano `40`, José C. Palma `2`, Pedro José Ortiz `2` = `44` votos en Cámara Legislativa + electores), Diputados Nacionales de Mendoza por Sala (mar-1856, N° 275 p. 3) y electos al H.C.J. de Corrientes 1856 por Capital y 7 departamentos (sin cifras de votos). Falso positivo de Montevideo (N° 290 p. 1) descartado visualmente.

7. **`otros_confed_1853_1861.csv`** (**41 filas**, subtramo `@confed-otros`; detalle adicional en `_resumen_otros.md`)
   - **Voto popular primario (Buenos Aires en *La Constitución*, `001196601`)**: 9.ª Sección de Campaña 29-mar-1857 (N° 223 p. 2: Lobos `77`/`309`, Navarro `94`/`154`, Monte `47`/`183`, subtotales `218`/`646`, mayoría Lanús `428`; 25 de Mayo y Bragado sin elección por invasión de Calfucurá); municipal San Nicolás 01-feb-1857 (N° 176 p. 2: Calvo y Chiclana `521` vs. Gavino Salas `69`); asamblea Club Independencia 18-mar-1857 (N° 212 p. 2: Casto Cáceres `598`); polémica San Telmo 31-may-1857 (N° 360 p. 2: `375` vs. `75`).
   - **Actas de Paraná (Wayback) y *Boletín Oficial* (`001176324`)**: votaciones de Cámara de Diputados/Senado sobre diplomas y anulaciones (`16-3` Santa Fe 13-may-1856, `18-4` Rosario 16-may-1856, `13-12` nulidad Territorio Federalizado 30-may-1856, `19-4` Ávila 18-may-1860, anulación Leiva 07-sep-1860, `22-4` nominal rechazo BA 07-abr-1861) y aprobaciones unánimes 1854–1861 (sin voto popular primario).

---

## 2. Cobertura documental, bloqueos y hallazgos negativos verificados

- **Ravignani Digital Tomo IV (`asa4`)**: descargado e inspeccionado en índices (`pp. 1415–1430`, `1447–1456`) y sesiones `pp. 403–410`, `440`, `447`, `461–462`, `624`, `642`, `669–680` (1852–1854) y `pp. 1061–1108` (debates de abril de 1861 sobre los diplomas porteños del 06-ene-1861 en 8 distritos). **Conclusión**: solo el escrutinio presidencial de `pp. 670–680` contiene cifras electorales numéricas; las actas preparatorias de 1852–53 y el debate de 1861 carecen de cómputos de voto popular.
- **BNMM *El Nacional Argentino* (`000038659`, 1852–1860)**:
  - Revisados los PDFs locales (`1853_ElNacionalArg_1853/`, `1853_ElNacionalArg_1854/`, `pruebas_presidenciales/18590909..14.pdf`) + **403 PDFs** en `bnmm_000038659/` (incluyendo `1859-12` completo) mediante OCR a 2 columnas a ≥2000 px (`-l eng`, único idioma español/latín disponible en Tesseract local) en las ventanas `1853-10..1854-06`, `1854-09..10`, `1856-01..06`, `1858-01..05`, `1859-09..12`, `1860-01..05`.
  - **Patrón institucional**: hasta las leyes electorales nacionales de 1857/1859, las Legislaturas provinciales practicaban el escrutinio localmente (art. 41 CN) y remitían diplomas sin publicar cuadros de voto popular por mesa/departamento en Paraná, salvo las excepciones recuperadas (Entre Ríos 1854; Córdoba, Corrientes Capital y Mendoza 1859).
- **Otros periódicos BNMM (`bnmm_001317119` y `bnmm_otros/`)**:
  - `001318044` (*El Federal Argentino*, San José de Flores, feb–may 1853, 21/21 PDFs): solo actas de revocación de poderes de 1852 sin cifras de voto popular.
  - `001185290` (*El Constitucional*, Buenos Aires, ago–nov 1856, 63/63 PDFs): debates y ley electoral (N° 47 p. 2) sin tablas de votos.
  - `001196601` (*La Constitución*, Buenos Aires): revisados 138/201 PDFs (ago–nov 1856 y feb–jun 1857); sin bajar `1856-12` (17 PDFs), `1857-01` (25 PDFs) ni `1857-07` (22 PDFs); BNMM carece de los N° 219–222 (28-mar a 02-abr-1857).
  - `001176324` (*Boletín Oficial*, Paraná, oct 1860–may 1861, 142 PDFs): leyes electorales y resoluciones de diplomas; falso positivo parroquial de Río de Janeiro en N° 73 descartado visualmente.
- **Actas de Paraná (`apym.hcdn.gob.ar`) y Wayback Machine / Internet Archive**:
  - **Bloqueo confirmado**: `apym.hcdn.gob.ar` devuelve desafío anti-bot Cloudflare HTTP 403; no se reintentó ni sorteó.
  - **Internet Archive (`advancedsearch.php`)**: 0 resultados de sesiones legislativas argentinas de Paraná 1854–1860.
  - **Wayback Machine CDX**: conserva copias archivadas de `apym.hcdn.gob.ar/sesiones/actas/actas-de-parana-*` (1854–1861) y escaneos JPG en `/uploads/sesiones/libros/actas_de_parana_de_*` (`_wayback_parana_index.json`; 115 PNGs en `wayback_parana/`; solo `18600518_04.JPG` dio HTTP 404). Contienen calificación de diplomas y votaciones de Cámara, sin tablas de voto popular primario.

---

## 3. Leads cerrados para Wikipedia Library / archivos externos

1. **Actas electorales originales de las Legislaturas provinciales (1854, 1856, 1858, 1860) y Archivo de la HCDN (Congreso de Paraná)**: bloqueado el acceso directo a `apym.hcdn.gob.ar` por Cloudflare 403; aunque Wayback conserva tomos de *Actas de Paraná*, las actas de escrutinio primario por departamento/sección no solían transcribirse allí y requieren consulta directa en Archivo Histórico de la HCDN o archivos provinciales (Entre Ríos, Corrientes, Santa Fe, Córdoba, Tucumán, Salta, Mendoza y San Juan).
2. **Prensa provincial de la Confederación ausente o incompleta en BNMM**:
   - *La Confederación* (Rosario, sep-1859): citado por *El Nacional Argentino* N° 1036 para Córdoba (20-sep-1859); completar colección para Santa Fe/Rosario 1854–1860.
   - *El Iris de San Juan* / prensa de La Rioja / *El Eco del Norte* (Tucumán) / *La Unión Argentina* y *La Paz* (Corrientes, oct–dic 1859): citados en *El Nacional Argentino* N° 1095 y N° 1123; necesarios para recuperar actas primarias completas de 1859 (particularmente los 21 departamentos de Corrientes y la 2ª jornada de Mendoza del 11-sep-1859).
   - *La Tribuna* / *El Nacional* (28-mar a 02-abr-1857, tramo BA `04_1852_1861_ba/`) para cubrir el hueco de `001196601` N° 219–222 tras el comicio del 29-mar-1857.
3. **Diarios de Sesiones / Actas completas del Congreso de Paraná (JSTOR / HathiTrust / Wikipedia Library / Biblioteca del Congreso)**: verificación de expedientes de elecciones disputadas (p. ej. Córdoba mayo-1860: Guzmán, Ávila, Luque; Salta/Corrientes 1856 y 1858).

---

## 4. Inventario de PNGs generados en `fuentes/digital_1809_1870/05_1852_1860_confed/`

- `pngs_local/`: **35** PNGs (*El Nacional Argentino* nov-1853 a mar-1854)
- `pngs_1860/`: **18** PNGs (escrutinio presidencial feb-mar 1860)
- `pngs_hits/`: **90** PNGs (incluyendo recortes de 600–900 DPI de Entre Ríos 1854 y Córdoba/Corrientes 1859)
- `ravignani_asa4_png/`: **61** PNGs (Tomo IV *Asambleas Constituyentes Argentinas*)
- `wayback_parana/`: **115** PNGs (tomas Wayback de *Actas de Paraná* 1854–1861)
- `pngs_otros/`: **112** PNGs (otros periódicos BNMM de la Confederación)
- **Total**: **431 PNGs** generados en `raw_dir`.
