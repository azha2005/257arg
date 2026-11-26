# Handoff: Elecciones Presidenciales por Voto Popular en Argentina (pre-1912, foco 1853–1886)

**Fecha de cierre:** 2026-11-13  
**Conversación de origen:** `e3e6a292-ae50-4431-8450-57e44545ca20`  
**Carpeta real del proyecto:** `E:\dataeleccproyecto` *(nota: `C:\Users\JC\Downloads\dataeleccproyecto` existe vacío con 0 archivos; trabajar siempre sobre `E:\dataeleccproyecto`)*  
**Artefactos/scratch de la sesión anterior:** `C:\Users\JC\.gemini\antigravity\brain\e3e6a292-ae50-4431-8450-57e44545ca20\scratch\`

---

## 1. Estado de agentes y procesos al cierre

- **Subagentes:** Todos terminados (`manage_subagents(Action='kill_all')` ejecutado a las `01:22:04-03:00`; los 9 subagentes quedaron eliminados).
- **Tareas en segundo plano:** 0 activas (`manage_task(Action='list')` confirmó vacío).
- **Sesiones / plugins configurados por el usuario:**
  - El usuario tiene acceso activo a **Wikipedia Library** (NewspaperARCHIVE funcionó vía browser de Antigravity en `https://access-newspaperarchive-com.wikipedialibrary.idm.oclc.org`).
  - Plugin `chrome-devtools-plugin` v1.10.1 instalado en `C:\Users\JC\.gemini\config\plugins\chrome-devtools-plugin\` (solo contiene skills; `C:\Users\JC\.gemini\config\mcp_config.json` está vacío). El usuario habilitó Chrome remote debugging en `127.0.0.1:9222` por si se desea configurar MCP en el futuro.

---

## 2. Prioridades y reglas metodológicas fijadas por el usuario

1. **Prioridad principal: `1868–1886`** (`1868`, `1874`, `1880`, `1886`, serie más competitiva de elecciones de electores de presidente y vice).
2. **Prioridad secundaria: `1853–1862`** (`1853/54`, `1859/60`, `1862`), verificar qué sobrevive en el período `1853–1886` completo.
3. **No buscar solo tablas:** Los resultados, telegramas, partes policiales, juntas escrutadoras y correspondencias provinciales aparecen muy frecuentemente **en prosa** dentro de columnas de noticias/telegramas.
4. **Verificación multimodal obligatoria:** Los PDFs de prensa decimonónica no tienen OCR confiable (y los resúmenes automáticos mezclan Capital con Campaña de Buenos Aires, o elecciones de diputados/municipales con presidenciales). Siempre renderizar/recortar (`150–300 dpi`) e inspeccionar visualmente con `read_file`.
5. **Rate limits estrictos:** 1 hilo por dominio, `sleep >= 1.5s`, respetar `429`/`503`. No re-descargar lo que ya está en disco.

---

## 3. Inventario ya descargado en disco (sin necesidad de volver a bajar)

En `E:\dataeleccproyecto\fuentes\hemeroteca\`:

| Carpeta | Contenido y cantidad verificada en disco | Estado de revisión multimodal |
| :--- | :--- | :--- |
| `la_prensa_newspaperarchive\` | **35 PDFs** de *La Prensa*: `1874-04-19, 21` (3 PDFs, solo avisos), `1880-05-14..16, 18..19` (7 PDFs), `1886-04-13..18, 20..22, 05-13..16, 18, 19` (24 PDFs), `1892-04-11` (1 PDF). | PNGs/recortes en `scratch\pres_na\` (`40` archivos). Verificados `1886-04-13..21`, `05-13..16`, `1880-05-15 p.2`, `1892-04-11 p.3`. **Falta revisar** `Apr-22-1886-p-4`, `May-18-1886-p-4`, `May-19-1886-p-4` y `1880-05-14..19 p.1/3`. |
| `presidenciales_bnmm\` | **355 archivos** en 15 corridas: `1853_ElNacionalArg_1853` (11), `1853_ElNacionalArg_1854` (19), `1853_LaTribuna_1853` (38), `1862_LaConfraternidad_1862` (6), `1868_LaNacionArg_1868` (46), `1880_LaPrensa_1880` (30), `1880_LaReformaSalta_1880` (13), `1880_LaPrensaLibreSDE_1880` (8), `1886_LaNacion_1886` (38), `1886_SouthernCross_1886` (10), `1892_ElArgentino_1892` (3), `1898_ElCivicoSalta_1898` (31), `1904_LaMontanaSalta_1904` (40), `1904_LaPatriaItaliani_1904` (52), `1910_SouthernCross_1910` (10). | Hojas de contacto/zooms renderizadas en `scratch\pres_bnmm\`. El subagente `8efbf8c9` tuvo **0 lecturas** (`read_file`) registradas antes del cierre. Solo se verificaron manualmente `1886_LaNacion_1886` (`Apr 13, 14, 16, May 27, 30`) y 3 páginas de `1880_LaPrensa_1880` (`Apr 18, 19, May 19`). **Casi todo pendiente de lectura visual.** |
| `the_standard_pres\` | **155 archivos** de *The Standard* (UdeSA DSpace): `1862-07` (4), `1862-08` (25), `1862-09` (11), `1868-04` (15), `1868-05` (19), `1880-04` (17), `1880-05` (18), `1892-04` (22), `1892-05` (24). | Hojas + carpeta `crops/` (`1868-04/05`, `1880-04/05`) en `scratch\pres_udesa\`. El subagente `d378aad0` se cayó por timeout con **0 `read_file`**. **Pendiente de inspección completa.** Además falta descargar `1886-04/05` de UdeSA. |
| `la_vanguardia_pres_1898_1910\` | **75 archivos** de *La Vanguardia* (`1898` [11], `1904` [10], `1910` [54]). | Hojas en `scratch\pres_cehti\` con **0 `read_file`** por timeout de `eab893cb` (menor prioridad frente a 1853–1886). |
| `pruebas_presidenciales\` | **94 archivos** (24 PDFs: `18590909..14`, `18680414..21`, `18800413..17`, `18800513..16`, `mosquito_*`, `navajas_tucuman.pdf`, `renovacion1880.pdf`, más `.txt` y `.png`). | Ya leídos puntos clave de `18590914`, `18680417/18`, `18800413/14`. |
| Colección 1874 previa | `la_nacion_1874\` (293), `la_prensa_1874\` (119), `la_plata_monatsschrift_1874\` (55), `the_standard_1874\` (373), `ESCRUTINIO_FINAL_1874.md`, `RELEVAMIENTO_1874.md`, `relevamiento_escrutinios_1874.csv`, `electores_asamblea_6agosto1874.csv`. | Ya consolidada en `ESCRUTINIO_FINAL_1874.md`. |

Catálogos auxiliares ya generados en `scratch\`:
- `scratch\bnmm_pres_catalog.json` y `scratch\bnmm_pres_issues.json` (incluye colecciones 1853–1886 aún NO descargadas).
- `scratch\udesa_pres_issues.json` y `scratch\pres_udesa\udesa_pres_catalog_dates.json`.
- `scratch\SUB3_517971cc_report.md` (estado de Commons `BaANH` Memorias del Interior y `diariodesesiones1862arge`).
- Otros informes de contexto en el repo: `E:\dataeleccproyecto\fuentes\LEADS_DIGITALES.md`, `ARCHIVOS_PROVINCIALES.md`, `VIAJE_AGN.md`.

---

## 4. Hallazgos verificados hasta ahora (1853–1886)

### 1853/1854 y 1859/1860
- **1853/54:** Descargados en BNMM `1853_ElNacionalArg_1853`, `1853_ElNacionalArg_1854`, `1853_LaTribuna_1853` (`68` archivos), aún sin auditar visualmente. Falta revisar también catálogo BNMM `1853_ElNacionalBA_1853` (`134` entradas en `bnmm_pres_issues.json`) y `1853_ElProgreso_1853` (`202`).
- **1859/60:** En `pruebas_presidenciales\18590914.pdf` (`scratch\pres_1859\18590914_p3.png`, col. "Rosario"), *El Nacional Argentino* (Paraná, 14/09/1859) menciona en prosa: *"Se habian principiado el dia 5 [de septiembre] las elecciones para electores, que deben elejir el 2.º Presidente Constitucional."*  
  **Pendiente descargar de BNMM** (ya indexados en `bnmm_pres_issues.json`): `1859_ElNacionalArg_1859` (`195`), `1860_ElNacionalArg_1860` (`218`), `1859_LaOpinionCtes_1859` (`62`), `1860_BolOfParana_1860` (`48`).

### 1862
- Descargados y **pendientes de lectura visual**: BNMM `1862_LaConfraternidad_1862` (`6` archivos, Jujuy) y UdeSA *The Standard* `1862-07..09` (`40` archivos).
- Colegio Electoral: `diariodesesiones1862arge` (`pdf p.530` en Internet Archive) trae tabla del Colegio Electoral (`133` votos Mitre).

### 1868
- *La Nación Argentina* (`1868-04-17`, en `pruebas_presidenciales\`): votos de electores en Ciudad de Buenos Aires (`Juan J. Montes de Oca`, `Alejandro Leloir`, `Juan F. Vivot`, `Eduardo Madero` `1,186` hasta `Eduardo Munilla` `720`, faltando Catedral al Norte y Barracas al Norte; promete campaña "mañana") + despachos en prosa (`San Nicolás`, `Quilmes`, `Chascomús`, `San Antonio de Areco`, `Rosario`, `Santa Fe`, `Paraná`).
- Descargados y **pendientes de lectura visual**: corrida completa `1868_LaNacionArg_1868` (**46 archivos**, esp. números posteriores al 17/04 y hasta junio) + *The Standard* `1868-04/05` (**34 archivos** + `66` recortes en `scratch\pres_udesa\crops\`).
- En NewspaperARCHIVE (*La Prensa*) no hay números de 1868 (la serie continua arranca en `1869-10-18`).

### 1874
- Ya consolidado en `E:\dataeleccproyecto\fuentes\hemeroteca\ESCRUTINIO_FINAL_1874.md`: tablas de BA en *La Prensa*/*La Nación* del 17/05 (`14,971` Mitre vs `12,103` Alsina-Avellaneda, con impugnaciones), telegramas en prosa para 7 provincias del interior, y escrutinio del Congreso del 6/08 (`146` Avellaneda vs `79` Mitre).
- En NewspaperARCHIVE falta `1874-04-11..18` (`Apr-19` y `Apr-21` son solo avisos comerciales).
- Lead BNMM aún sin descargar: `1874_TelLaPampa_1874` (`190` entradas en `bnmm_pres_issues.json`; verificar `40` números abiertos de abril–mayo).

### 1880
- *La Prensa* `1880-04-13`: Ciudad de BA por **14 parroquias** (`Conciliación 5,907` vs `Irigoyenistas 598`) + **Campaña ~54 partidos** (`Part liberal 10,932` vs `Irig'tas 905`, total impreso incompleto `19,937`), más resúmenes en prosa del interior (Corrientes Tejedor; Santa Fe, Entre Ríos, San Juan, San Luis, Catamarca, Santiago Roca sin oposición; Mendoza dividida; Córdoba Totoral).
- Descargados y **pendientes de lectura visual**: `1880_LaPrensa_1880` (`30` archivos BNMM — solo leídas 3 páginas del 18/04, 19/04, 19/05), `1880_LaReformaSalta_1880` (`13`), `1880_LaPrensaLibreSDE_1880` (`8`), NewspaperARCHIVE *La Prensa* `May 14–19 1880` (`7` PDFs), y *The Standard* `1880-04/05` (`35` archivos + `57` recortes). En NewspaperARCHIVE falta `1880-04-07..24`.

### 1886 (principal avance de la sesión)
- **Ciudad de Buenos Aires (Capital Federal) — DOS fuentes complementarias verificadas:**
  - *La Prensa* `1886-04-13 p.4` (`Apr13_1886_p4_col67_top.png`) y *La Nación* `1886-04-13 p.1` (`18860413_p1_capital_table.png`): resultados provisionales por 14 parroquias con 3 cómputos (`Partes de policía`: `5,306` vs `8,605` + `1,730` San Cristóbal; `Según los coaligados`: `3,960` vs `6,904` [Nota: *La Nación* y Cantón dicen `7,004`/`7,014`]; `Según los juaristas`: `9,851` vs `3,717`; mesas dobles `5,398` vs `4,922`).
  - *La Prensa* **`1886-05-14 p.4 col. 3`** (`May14_1886_p4_col34.png`): **Escrutinio oficial de la Junta Electoral de Capital Federal (13 de mayo)** — Juaristas (22 electores proclamados, `10,018` votos c/u) vs Minoría (`6,949` c/u), más desglose de registros dobles (`6,989` vs `3,955` en 7 parroquias).
- **Provincia de Buenos Aires:**
  - *La Prensa* `1886-04-13 p.4 col. 7`: lista en prosa por ~70 partidos (comité rochista, incompleta: `21,070 coaligados` y `3,028 juaristas`), con reclamos competitivos en prosa en días siguientes (ej. Chacabuco `1,103` juaristas el 15/04).
  - *La Prensa* **`1886-05-13 p.4 col. 6`** (`May13_1886_p4_col67_bot.png`): **Escrutinio oficial de la Junta Escrutadora de la Provincia de Buenos Aires** — PAN (`Víctor del Carril 23,612` .. `23,586`, 32 candidatos) vs Partido Nacional (`Norberto Quirno Costa 3,263`, 32 candidatos).
- **Interior:** Despachos en prosa verificados en *La Nación* `1886-04-13/14 p.1` (`Santiago`, `Rosario 458`, `Mendoza`, `Entre Ríos`, `Salta`, `Córdoba`).
- **Pendiente para 1886:**
  1. Inspeccionar en disco `Apr-22-1886-p-4`, `May-18-1886-p-4`, `May-19-1886-p-4` (`pres_na\`), `1886_LaNacion_1886` (zooms `Apr 15–May 31`) y `1886_SouthernCross_1886`.
  2. Bajar/revisar en NewspaperARCHIVE (*La Prensa*) las fechas faltantes **`Apr 23–30`**, **`May 1–12`**, **`May 20–31`** y junio `1886` buscando actas/despachos en prosa de **Juntas Escrutadoras del interior** (y *The Standard* `1886-04/05` en UdeSA).

---

## 5. Lead nuevo: Cantón y Jorrat (1864–1912) en el repositorio y sus fuentes

El dataset de Cantón y Jorrat para Ciudad de Buenos Aires **ya está en el repositorio** en `E:\dataeleccproyecto\datos\canton_ciudad\` (`110` archivos: `cd\(1)` a `(106)`, `cd_elecciones.json`, `cd_largo.csv`, `leer_cd.py`).

### Cobertura presidencial pre-1912 en `cd_elecciones.json`:
- **Ausentes:** `1868` y `1874` presidenciales NO figuran (`1874` solo tiene `DIV` diputados).
- **`(9) CF1880PRV.xls` (11/04/1880, 14 parroquias):** `LIBERALES: 5,907`, `CONTRARIOS: 603`, `VOTANTES: 6,510`. Fuente citada: **`La Prensa, 13 de abril de 1880`** *(ojo: chequear contra nuestra lectura de La Prensa 13/04 donde los irigoyenistas sumaban `598` — posible ajuste de Cantón en alguna parroquia).*
- **`(11) CF1886PRV.xls` (11/04/1886, 14 parroquias):** `INSCRIPTOS: 18,791`, `VOTANTES: 10,964`, `Según P.U.: 7,004` (vs `3,960` Juarismo), `Según la policía: 5,306`. Fuente citada: **`El Diario, 12 de abril de 1886`**, con nota explícita de Cantón: *"Reproducimos estos datos a pesar de sus inconsistencias. Nos hemos valido de parte de ellos en el Tomo I, páginas 104-106."* *(Comparar con el escrutinio oficial de Junta Electoral del 13/05 hallado en `La Prensa 1886-05-14`: `10,018` Juaristas vs `6,949` Minoría).*
- **`(16) CF1892PRV.xls` (10/04/1892, 16 parroquias):** `ACUERDO PAN/UCN: 9,342`. Fuente: **`La Prensa, 11 de Abril de 1892`**.
- **`(22) CF1898PRV.xls` (10/04/1898, 22 parroquias):** `UCN y PAN: 21,166`, `RADICALES: 3,074`, `LISTA POPULAR: 230`. Fuentes: **`La Prensa y La Nación`**.
- **`(25) CF1904PRV.xls` (10/04/1904, 20 secciones):** `PAN Quintana: 12,757`, `P. Republicano o Uriburu: 10,123`, `Avellaneda: 4,945`. Fuentes: **`La Prensa, 11 de abril de 1904, p. 4`**, **`El Pueblo (11 y 12 de abril de 1904, p. 1)`**, **`El País`**.
- **`(29) CF1910PRDIV.xls` (13/03/1910, 20 secciones):** `UNIÓN NACIONAL: 23,789`, `PARTIDO SOCIALISTA: 7,943`. Fuente: **`La Nación, 14 de marzo de 1910`**.

### Otras fuentes primarias citadas por Cantón & Jorrat (1864–1910) para rastrear:
- **`El Diario`** (`1886-02-07..09`, `1886-04-12`) — diario clave no descargado aún.
- **`El Nacional`** (`1864`, `1869`, `1873`, `1874 inscriptos`) y **`La Tribuna`** (`1869`).
- **`Diario de Sesiones de la Cámara de Diputados`** (citado para `1874 DIV`).
- **`Archivo General de la Nación (AGN)` — Expedientes del Ministerio del Interior** (citado para `1904 DIV` Exp. 1046 Letra P Secc. 4 y `1906 DIV` Exp. 1568/1906).
- **Cantón y Jorrat, *Tomo I (1864–1910)*** (referenciado en las notas de `cd_elecciones.json`, pp. 104–106 y p. 411) — buscar si existe copia digital o citas adicionales de fuentes/provincias, y revisar qué contienen los trabajos previos del repo sobre Cantón (`datos\preparados\canton_tomo_II_indice_paginas_OCR.csv`, `transcripciones\busqueda1912\fuentes\capital_cordoba_canton_tomoI.pdf`).

---

## 6. Plan de ataque recomendado para la próxima sesión (en orden)

1. **Auditar visualmente lo YA descargado de `1868–1886` (cero descargas nuevas al arranque):**
   - Terminar `scratch\pres_na\` pendientes (`Apr-22-1886-p-4`, `May-18-1886-p-4`, `May-19-1886-p-4`, `May-14..19-1880-p-1/3`).
   - Revisar `scratch\pres_bnmm\` por prioridad (`1868_LaNacionArg_1868`, `1880_LaPrensa_1880`, `1880_LaReformaSalta_1880`, `1880_LaPrensaLibreSDE_1880`, `1886_LaNacion_1886`, `1886_SouthernCross_1886`, luego `1862_LaConfraternidad_1862` y `1853`), haciendo recortes a 300 dpi donde haya tablas o prosa densa (telegramas, despachos, juntas escrutadoras).
   - Revisar `scratch\pres_udesa\` (`1868-04/05`, `1880-04/05`, `1862-07..09`).
2. **Completar huecos BNMM y UdeSA `1853–1886`:**
   - Descargar de BNMM (`scratch\bnmm_pres_issues.json`): `1859_ElNacionalArg_1859`, `1860_ElNacionalArg_1860`, `1859_LaOpinionCtes_1859`, `1874_TelLaPampa_1874` (y revisar si `1853_ElNacionalBA_1853` / `1853_ElProgreso_1853` tienen mesas).
   - Descargar de UdeSA DSpace *The Standard* `1886-04` y `1886-05`.
3. **Explorar huecos `1886` en NewspaperARCHIVE (*La Prensa*) vía Wikipedia Library:**
   - Revisar `1886-04-23..30`, `1886-05-01..12` y `1886-05-20..31` (en especial p. 3–5 donde publican despachos de Juntas Escrutadoras provinciales).
4. **Explotar lead Cantón y Jorrat + fuentes citadas:**
   - Cotejar `CF1880PRV.xls` (`598` vs `603`) y `CF1886PRV.xls` (`El Diario` vs `La Prensa`).
   - Revisar si hay versión local de Cantón y Jorrat Tomo I en el repo o pistas en `transcripciones\`, e investigar disponibilidad digital de `El Diario (1886)`, `El Nacional (1864–1874)`, `La Tribuna (1869)` y expedientes AGN/Diarios de Sesiones.
5. **Consolidar tabla maestra verificada por año (`1853–1886`)** separando dato oficial de Junta Escrutadora, parte policial, cálculo partidario y despacho en prosa.
