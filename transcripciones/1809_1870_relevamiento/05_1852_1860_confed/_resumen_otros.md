# Relevamiento complementario 1852–1861 (`05_1852_1860_confed/`)

Cobertura ejecutada por `@confed-otros` sobre:
1. **`bnmm_001317119`** (*El Comercio*, Corrientes, Imprenta del Estado, 89 PDFs: may–sep 1854 y ene–jun 1856).
2. **`bnmm_otros/`** (periódicos BNMM de `_bnmm_other_urls.json`):
   - `001318044` (*El Federal Argentino*, San José de Flores, feb–may 1853, 21/21 PDFs).
   - `001185290` (*El Constitucional*, Buenos Aires, ago–nov 1856, 63/63 PDFs).
   - `001196601` (*La Constitución*, Buenos Aires, ago–nov 1856 y feb–jun 1857, 138/201 PDFs descargados en ventanas electorales).
   - `001176324` (*Boletín Oficial*, Paraná, oct 1860–may 1861, 142 PDFs descargados).
3. **Wayback *Actas de Paraná*** (`wayback_parana/`, 95 PNGs RGB descargados de sesiones preparatorias/diplomas 1854, 1856, 1860 y 1861; solo `18600518_04.JPG` dio HTTP 404).

---

## Hallazgos principales de voto popular primario y cifras numéricas

### 1. *La Constitución* (`001196601`, Buenos Aires) — `otros_confed_1853_1861.csv`
- **Elección provincial de Representante por la 9.ª Sección de Campaña (29-mar-1857)** — `N° 223` (03-abr-1857), p. 2 (*Correspondencia de Lobos*, 31-mar-1857):
  - **Lobos**: Cascallares `77` votos, Lanús `309` votos (en el OCR aparecía como `509`; verificado aritméticamente con el total impreso `646 = 309 + 154 + 183`).
  - **Navarro**: Cascallares `94`, Lanús `154`.
  - **Monte**: Cascallares `47`, Lanús `183`.
  - **Subtotal impreso**: Cascallares `218` (`77+94+47`), Lanús `646` (`309+154+183`), *Mayoría á favor de Lanús* `428`.
  - **25 de Mayo y Bragado**: explícito que *«no se han practicado elecciones»* a causa de la invasión de Calfucurá del 25-mar-1857. **Saladillo**: mención polémica cualitativa (*«trescientos votos, la mayor parte imaginarios, porque ese Partido no ha dado nunca mas de doscientos votos»*).
  - **Ciudad (29-mar-1857)** (`N° 224`, 04-abr-1857, pp. 2–3): solo menciones cualitativas aproximadas en editorial (*San Miguel* ~400, *Colegio/Merced* <600, *Concepción* ~500, *Balvanera* >1.000); sin cuadro oficial por mesa ni por parroquia en los ejemplares revisados (en BNMM faltan los números 219–222 entre el 27-mar y el 03-abr-1857).
- **Elección municipal de la Parroquia de San Nicolás (01-feb-1857)** — `N° 176` (03-feb-1857), p. 2:
  - `Calvo y Chiclana` **521 votos** contra **69** que obtuvo `D. Gavino Salas` (cómputo asentado por Presidente y Escrutadores tras incidentes en la mesa).
- **Asamblea interna del Club Independencia (18-mar-1857)** — `N° 212` (19-mar-1857), p. 2:
  - Asistencia estimada `500–600` individuos; Senadores: Escalada, Pacheco y Carreras por unanimidad, **Casto Cáceres 598 votos**; Representantes: 15 por unanimidad (11 impresos + 3 renunciantes nombrados).
- **Polémica sobre San Telmo (comicios del 31-may-1857)** — `N° 360` (03-jun-1857), p. 2:
  - Rebate a *La Tribuna* atribuyendo `375` votos a la lista de Obligado en San Telmo frente a `75` según *La Constitución* (dato polémico, no escrutinio oficial).

### 2. *El Comercio* (`001317119`, Corrientes) — `comercio_corrientes_1854_1856.csv`
- **Re-triaje OCR L/R (>=2200 px)**: se corrigió la falla del triaje previo (cuyos `.txt` de 1856 tenían ~726 bytes vacíos) volviendo a correr Tesseract `-l eng` L/R sobre los 89 PDFs.
- **Sin tablas de voto popular primario en Corrientes**: para las elecciones provinciales al H.C.J. de marzo–mayo de 1856 (*Capital* 16-mar, *San Luis*, *San Roque*, *Empedrado*, *Yaguareté-Corá*, *Goya*, *Las Ensenadas*, *San Cosme*) *El Comercio* solo informa los electos sin cifras de sufragios. En 1854 (`N° 95`, 25-may-1854, p. 3) publica la resolución que agrupa los departamentos en 4 mesas electorales para Diputados Nacionales.
- **Cifra numérica electoral hallada (Mendoza)**: `N° 297` (08-jun-1856, p. 2) transcribe la nota oficial de Mendoza sobre la elección de **Gobernador Propietario Constitucional (20-abr-1856)** en H. Cámara Legislativa + electores: **D. Juan C. Moyano 40 votos** (`cuarenta votos`), **D. José C. Palma 2** (`dos`), **D. Pedro José Ortiz 2 votos** (`dos votos`) = 44 sufragios.
- **Falso positivo descartado visualmente**: el hit OCR `"por 22 votos fu[e] elejido el Sr. D. Juan F. Aguiar"` (`N° 290`, 15-may-1856, p. 1) corresponde a *Correspondencia de Montevideo* (Asamblea General del Uruguay, 25-abr-1856), no a Corrientes.

### 3. Wayback *Actas de Paraná* y *Boletín Oficial* (`001176324`) — `otros_confed_1853_1861.csv`
- Las actas manuscritas de la Cámara de Diputados (1854, 1856, 1860, 1861) registran **calificación de diplomas, anulaciones y votaciones nominales/numéricas de la Cámara**, sin cifras de voto popular primario por mesa/departamento:
  - `1856-05-13`: aprobación de **Santa Fe** (Lucas Funes y Gregorio I. de la Puente) **16 contra 3** (f. 24r).
  - `1856-05-16`: rechazo de protesta de ciudadanos de Rosario **18 contra 4** (f. 28r).
  - `1856-05-30`: **anulación** de la elección del 01-ene-1856 en **Capital y Territorio Federalizado** **13 contra 12** (ff. 57r–58v).
  - `1860-05-18`: aprobación de **Pedro Ávila** (Córdoba) **19 contra 4** (f. 189r).
  - `1860-09-07` (*Boletín Oficial* `N° 38`, 17-dic-1860, p. 2): Senado anula **unánimemente** diplomas del Sr. Leiva como Senador electo por **Santa Fe** (18-ago-1860).
  - `1861-04-07`: **votación nominal** que rechaza las elecciones de **Buenos Aires** (23-dic-1860 / 06-ene-1861) por **22 contra 4** (f. 125r, con los 26 apellidos registrados; también publicado en *Boletín Oficial* `N° 144` y aclaración de fecha en `N° 146`).
- Además, `001176324` trae textos completos de leyes electorales provinciales (Buenos Aires nov-1860 en `N° 13`, Entre Ríos 16/19-feb-1861 en `N° 100`). El hit de escrutinios parroquiales en `N° 73` (`1861-01-29`, p. 3) corresponde a Río de Janeiro (Brasil), descartado visualmente.

### 4. Fuentes revisadas sin cifras numéricas de voto
- **`001318044` (*El Federal Argentino*, San José de Flores, feb–may 1853, 21/21 PDFs)**: contiene únicamente actas de revocación de poderes de la Legislatura de 1852 firmadas por vecinos/electores de las 12 secciones de campaña (síntesis de secciones y ex-representantes en `N° 13`, 09-abr-1853, p. 3); sin cifras de votos primarios.
- **`001185290` (*El Constitucional*, Buenos Aires, ago–nov 1856, 63/63 PDFs)**: debates legislativos y texto de la ley electoral (`N° 47`, 12-oct-1856, p. 2); sin escrutinios ni tablas numéricas electorales.

### Brechas y leads pendientes
- En `001196601` (*La Constitución*) no se descargaron `1856-12` (17 PDFs), `1857-01` (25 PDFs) ni `1857-07` (22 PDFs), y BNMM carece de los números `219–222` (28-mar a 02-abr-1857), justo inmediatos al comicio del 29-mar-1857; conviene buscar esos días en *La Tribuna* o *El Nacional* en el tramo BA (`04_1852_1861_ba/`).
- `18600518_04.JPG` de Wayback Paraná devolvió HTTP 404 (folio previo a `18600518_05`, donde consta la votación `19 vs 4` sobre Ávila).
