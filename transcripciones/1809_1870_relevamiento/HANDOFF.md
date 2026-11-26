# HANDOFF: Relevamiento electoral 1809–1870 (cierre 25-nov-2026)

Guía de traspaso operativo para retomar la extracción de **voto popular primario** en `transcripciones/1809_1870_relevamiento/` sin repetir descargas ni reauditar lo ya verificado.

---

## 1. Inventario cerrado y aprobado (`43` CSVs, `3.360` filas)

Validado por [`verificar_todo.py`](file:///e:/dataeleccproyecto/transcripciones/1809_1870_relevamiento/verificar_todo.py) con **exit code 0** (UTF-8 sin BOM, esquema exacto, 0 ceros silenciosos, 0 duplicados, cierres aritméticos verificados):

| Tramo | CSVs | Filas | Hitos principales de voto popular primario | Archivo índice |
|---|---:|---:|---|---|
| `01_1809_1820/` | 8 | 739 | Cabildo Abierto 22-may-1810 (`224` nominales); 4 secciones BA mar/abr-1812 (`856` boletas); ratificación 8-oct-1812; Cochabamba 18-jun-1813 (`78`); Tucumán 1815–21; Cabildo Abierto 16-feb-1820 (`364` nominales = `182` votantes); San Luis 26-feb-1820 (`281`); Campaña Luján 1-jul-1820 | [LEEME 01](file:///e:/dataeleccproyecto/transcripciones/1809_1870_relevamiento/01_1809_1820/LEEME.md) |
| `02_1821_1828_ba/` | 4 | 970 | Series Galimberti 2020/2021 y Taccone 2023 (`630`); ene-1823 por 8 parroquias (`108`); 28-mar-1824 (`2.247` vs `2.031` y preponderancia por parroquia/partido); 18-abr-1824; 05-sep-1824 (`1.019`); 20-mar-1825 Ciudad + 5 secciones; Diario Junta 1822/23/28 | [LEEME 02](file:///e:/dataeleccproyecto/transcripciones/1809_1870_relevamiento/02_1821_1828_ba/LEEME.md) |
| `03_1829_1852/` | 5 | 132 | Campaña 1830–1844 (Santilli/Garavaglia/Lanteri: Quilmes, Areco, Azul/Tapalqué, Frontera sur 1838 `2.592`, 12ª Sec. 1842 `3.111`/`4.156`); Plebiscito Ciudad 1835 (`9.316`/`4`/`9.320`); Ciudad nov-1842 (`5.265`–`5.253`); Ciudad abr-1852 (`7.360`–`1`); Ciudad may-1852 (`1.426`–`50`) | [LEEME 03](file:///e:/dataeleccproyecto/transcripciones/1809_1870_relevamiento/03_1829_1852/LEEME.md) |
| `04_1852_1861_ba/` | 9 | 435 | Participación BA 1853–60 (Galimberti 2023) y frontera 1855–63 (Cordero-Galimberti 2026); Constituyente 8-ago-1852 (`10.214`/`10.201`); sep-1853 10 secciones campaña + 4 no electos Ciudad; oct-1853 Ciudad (`2.644`+); mar-1856 Ciudad + 12 parroquias; nov-1857 municipales Ciudad; mar-1857, dic-1859 Ciudad (65 cands.), dic-1860 Campaña (3ª/4ª/5ª Secs.) y ene-1861 Ciudad | [LEEME 04](file:///e:/dataeleccproyecto/transcripciones/1809_1870_relevamiento/04_1852_1861_ba/LEEME.md) |
| `05_1852_1860_confed/` | 7 | 235 | Presidenciales 1854 (`106` electores) y 1860 (`125` electores); Entre Ríos primaria Diputados 25-may-1854 (`1.575`/`1.269`...); Córdoba sep-1859 por 19 deptos (`3.804`/`3.584`); Corrientes Capital sep-1859; Mendoza sep-1859 (Luján/San Vicente); BA 9ª Sec. 29-mar-1857 (Lobos/Navarro/Monte `218`/`646`) y San Nicolás feb-1857 (`521`/`69`); Actas de Paraná | [LEEME 05](file:///e:/dataeleccproyecto/transcripciones/1809_1870_relevamiento/05_1852_1860_confed/LEEME.md) |
| `06_1862_1870/` | 10 | 849 | Entre Ríos 1870 por 13 deptos (`4.632` votantes, Schmit); La Rioja 1870 por 9 deptos (`6-D-1870`); 31 expedientes HCDN 1862–70 (incl. Parroquia La Caldera 1862); Convención BA jul-1866 (`20` unidades); Legislativas BA mar-1866; Dip. Nac. 1868 en 12 partidos BA; Presidencial 1868 Ciudad (`28` cand.), Mendoza (`33`) y 8 sec. San Luis; 1870 BA (`9ª Sec. 1.348`, Tandil `528`, Rauch `275`, Ciudad, escrutinio 5-may) y Colegio 1862 (`133`) | [LEEME 06](file:///e:/dataeleccproyecto/transcripciones/1809_1870_relevamiento/06_1862_1870/LEEME.md) |

---

## 2. Ya descargado localmente en `fuentes/digital_1809_1870/` sin transcribir aún

**No volver a descargar** estos archivos; ya están en disco listos para inspección visual directa:

- **`01_1809_1820/`** (`27` PDFs, `293` PNGs):
  - `ravignani_asa61_png/asa6110659.png`..`678.png`: las **856 boletas nominales íntegras** de la elección primaria de BA del 31-mar / 2-3 abr-1812 (solo se tabularon en CSV los 8 electores ganadores de la regulación; las 856 boletas permiten reconstruir todos los candidatos no electos por sección).
  - `bnmm_1821_sheets/`: hojas centrales (`p09-12`) de *El Imparcial* 1821 N° 3–11 sin inspección línea a línea (baja prioridad).
- **`02_1821_1828_ba/`** (`784` PDFs, `782` `.txt`, `385` PNGs):
  - Cobertura de tablas numéricas halladas en el lote ya agotada; quedan los índices de `ravignani/` (`asa2`, `asa3`, 32 PNGs) como referencia de páginas a buscar cuando se desbloquee Ravignani.
- **`03_1829_1852/`** (`1.521` PDFs, `127` PNGs):
  - Lotes completos de ventanas BNMM 1829–1852 (ver listado en `03_1829_1852/LEEME.md`), ya barridos con resultados mayormente cualitativos/negativos en prensa rosista.
- **`04_1852_1861_ba/`** (`405` PDFs, `793` `.txt`, `283` PNGs):
  - `renders/ocr_cache_hi/` (`362` txt OCR): revisar visualmente `progreso/185306*` y `nacional/185306*` (elección jun-1853), `nacional/185612*`, y `reforma_pacifica/` días 5–18 de abril de 1857, 1858, 1859 y 1860 por actas de campaña que no incluyeran la palabra «escrutinio».
  - `reforma_pacifica/` `18610117`–`18610120` (4 PDFs sin pasar por OCR al cierre; posibles actas rurales del 13-ene-1861).
- **`05_1852_1860_confed/`** (`856` PDFs, `4.378` `.txt`, `433` PNGs):
  - `pngs_otros/` (`112` PNGs) y `wayback_parana/` (`115` PNGs): queda pendiente revisar `001196601` (*La Constitución*) dic-1856 / ene-1857 / jul-1857 (no descargados) y verificar los PNGs ya generados de `001176324` / `001196601` que no entraron en `otros_confed_1853_1861.csv`.
- **`06_1862_1870/`** (`142` PDFs, `141` `.txt`, `536+` PNGs) — recortes `crops_1870/`, `crops_lna/` y 15 expedientes HCDN ya agotados el 26-nov-2026:
  - Resto de los números ene–may 1870 en *La Prensa* IA (`ia/laprensa_1870_txt/`), *La Prensa* BNMM (`001197809_prensa/`) y *La Nación* BNMM (`001197445_nacion/`) aún sin recortar.
  - `bnmm/001197468_lna/` hojas no recortadas de oct-1862 y may-1864 (sin tabular).
  - `ia/registro-estadistico-de-buenos-aires-tomo-primero-1867_djvu.txt` y `diariodesesiones1886arge_djvu.txt`: verificar si traen tablas estadísticas de votos y renderizar desde el PDF/IA si hay cifras.

---

## 3. Bloqueos técnicos conocidos

1. **`apym.hcdn.gob.ar` (Archivo Histórico HCDN)**: devuelve desafío anti-bot Cloudflare HTTP 403. **Workaround**: usar Wayback Machine CDX (`hcdn_wayback/*.pdf` y `actas_de_parana_*`), sin sortear el anti-bot.
2. **`ravignanidigital.com.ar`**: devuelve HTTP 403 a `requests`/`urllib` fuera de los índices ya en caché (`asa2`/`asa3` índices, `asa4` pp. 670–724, `asa61` completo). **Workaround**: `bibliotecadigital.gob.ar` (ya usado para bajar `asa4` completo) o HathiTrust/Wikipedia Library para `asa1`/`asa2`/`asa3`.
3. **Imágenes `.jpg` crudas**: nunca pasar `.jpg` directo a `read_file` (error HTTP 400); convertir siempre a PNG RGB con PIL.
4. **OCR local (Tesseract)**: solo tiene instalado `-l eng` (no `spa`), por lo que el OCR sirve únicamente como índice de búsqueda en recortes a `>= 2000 px`, jamás para copiar cifras.

---

## 4. Pendientes para Wikipedia Library / conector de Chrome

1. **Ternavasio (2002)**, *La revolución del voto* (Siglo XXI): apéndices/totales de campaña 1838–1842.
2. **Artículos recientes (JSTOR / Project MUSE / ProQuest / Oxford / Cambridge)**: Galimberti (Buenos Aires 1854–1861 en *Illes i Imperis*, *ALHE*, *PolHis*), Lanteri (2011, frontera sur), Santilli (2008, Quilmes), Garavaglia, Gelman, Cansanello, Salvatore, Zubizarreta, Barcos.
3. **HathiTrust / bibliotecas digitales**: Ravignani *Asambleas* t. I–III (`asa1` pp. 889+, `asa2` 1826, `asa3` jun/ago-1826), *Actas / Diarios de Sesiones* Congreso de Paraná 1854–1861 y Congreso Nacional 1862–1870, y *Memorias del Ministerio del Interior* 1863–1870.
4. **Hemerotecas externas (sin digitalizar en BNMM)**: *La Confederación* (Rosario 1859), *El Iris de San Juan*, *La Unión Argentina* / *La Paz* (Corrientes 1859), *El Eco del Norte* (Tucumán), *La Tribuna* (1855–1864), *El Orden* (1855–1858), *El Centinela* (1822–23), *El Mensagero Argentino* (1825–26).
5. **Repositorios manuscritos físicos (fuera de línea)**: AGN Sala X (actas de campaña 1821–1861, plebiscito 1835, registros de escrutinio), AHPBA (CDPBA cajas `48-5-*`, `48-1-81`, `50-1-81`) y AHSI (cajas 46–47).

---

## 5. Próximos pasos ordenados por rendimiento para VOTO POPULAR PRIMARIO

1. **Completar *La Prensa* IA ene–may 1870 (`06_1862_1870/ia/laprensa_1870_txt/`) y *La Nación* / *La Prensa* BNMM 1870**: buscar tablas departamentales del Interior y partidos bonaerenses faltantes para Diputados Nacionales y provinciales 1870 (los 8 recortes previos ya quedaron en `elecciones_1870_ba_nacion_prensa.csv`).
2. **Revisar `04_1852_1861_ba/reforma_pacifica/` ventanas abril 1857–1860 + `18610117..20`** en `ocr_cache_hi/`: rescatar los cómputos de campaña que completan las mesas urbanas ya transcritas en `04_1852_1861_ba/`.
3. **Tabulación integral de las 856 boletas nominales de marzo–abril de 1812** (`01_1809_1820/ravignani_asa61_png/asa6110659..678.png`): convierte la elección de 1812 en voto primario nominal completo por las 4 secciones porteñas.
4. **Atacar los pendientes de Wikipedia Library / Chrome** (sección 4) para cubrir Interior 1854–1870 y Buenos Aires 1855–1864 fuera de la BNMM.
