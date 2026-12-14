# Búsqueda en fuentes oficiales del Congreso y del Estado nacional (1916)

Relevamiento de fuentes oficiales abiertas online para recuperar votos departamentales (o por mesa/colegio) de **electores de presidente y vicepresidente** del 2 de abril de 1916 en las 10 provincias con huecos (127 polígonos).

**Resultado:** **0 filas nuevas recuperadas** en fuentes abiertas accesibles sin CAPTCHA ni verificación institucional. Todas las cifras útiles halladas en expedientes siguen siendo únicamente las ya incorporadas (`9-D` La Rioja y `31-P` Mendoza).

---

## 1. Expedientes HCDN en Wayback Machine (`apym.hcdn.gob.ar/uploads/expedientes/pdf/`)

El sitio directo `apym.hcdn.gob.ar` devuelve `403 Forbidden`. Se consultó la API CDX de Wayback Machine sobre el prefijo `apym.hcdn.gob.ar/uploads/expedientes/pdf/` con `filter=original:.*1916.*&filter=statuscode:200&collapse=original`.

Existen exactamente **14 PDFs de 1916** archivados en Wayback Machine:

| Expediente | Timestamp Wayback | Estado / Contenido |
|---|---|---|
| `9-d-1916.pdf` | `20220502022911` | **Ya usado** (La Rioja, 18 deptos., mesa por mesa en `larioja_9D_mesas.csv`) |
| `31-p-1916.pdf` | `20220502023034` | **Ya usado** (Mendoza, 16 deptos., resumen pp. 91–95) |
| `4-d-1916.pdf` | `20220502022936` | Capital Federal (jurisdicción ya completa 20/20) |
| `7-d`, `11-d`, `27-d`, `36-d`, `43-d`, `49-d`, `53-d`, `55-d`, `247-d` | `20220424`–`20220502` | **Ya descartados** en `transcripciones/1916presi/LEEME.md` (solo totales provinciales/diplomas, o complementaria de sept. 1916 en `247-d`) |
| `58-d-1916.pdf` (Salta, 55 pp., 78,9 MB) | `20220502022839` | **Revisado completo hoy (`_local/congreso1916/58-d-1916.pdf`, renders en `58d/`):** p. 6 trae solo planilla por 38 colegios de **diputados nacionales** (*«Han votado para Diputados Nacionales...»*); pp. 7–10 y 16–22 traen votos observados/impugnados puntuales por mesa y protestas (sin tabla departamental ni por colegio); pp. 11–14 y 23–30 traen el acta definitiva del 1 de mayo con únicamente totales **provinciales** de los 30 candidatos a elector (ya transcriptos en `transcripciones/1916dip/electores_proclamacion_1mayo.csv`); pp. 31–54 resoluciones de incidencias; p. 55 recorte del decreto del 8-mar-1916. **Sin planilla territorial de electores.** |
| `875-p-1916.pdf` (10 pp., 11,6 MB) | `20240907140708` | **Revisado hoy (`_local/congreso1916/875-p-1916.pdf`, renders `875p/p_001.png`–`p_005.png`):** expediente *Particulares* N.º 875 (30 de septiembre de 1916), petición del «Centro Católico de Empleados» sobre ley orgánica de jubilaciones ferroviarias. **No electoral.** |

- Consultas CDX por otros sufijos (`*-ov-1916.pdf`, `*-pe-1916.pdf`, `*-s-1916.pdf`) no existen bajo `apym.hcdn.gob.ar/uploads/expedientes/pdf/`. Tampoco aparecieron PDFs `1917` en CDX (`0` resultados).
- En `mapas/mapa1916dip/` y `transcripciones/1916dip/`, los archivos de Salta confirman que solo se dispone del total provincial de electores (`electores_proclamacion_1mayo.csv`), y `COTEJO_presidencial_BA.md` corresponde solo a Buenos Aires (ya completa 108/108).

---

## 2. Asamblea Legislativa de julio de 1916 y Diario de Sesiones 1916

- Se verificó en literatura secundaria (`santafe_piazzesi.pdf`, nota 37) que el escrutinio presidencial de los Colegios Electorales por la Asamblea Legislativa tuvo lugar el **20 de julio de 1916** y está impreso en *Diario de Sesiones de la Cámara de Senadores de la Nación — Año 1916 — Tomo I*, pp. 88–111.
- **Sitios oficiales del Congreso:**
  - `www.hcdn.gob.ar` (`secparl/...`, `datos.hcdn.gob.ar`) y `apym.hcdn.gob.ar`: responden `403 Forbidden`; consultas CDX en Wayback Machine sobre `www.hcdn.gob.ar/secparl/...` y `apym.hcdn.gob.ar/uploads/` dieron *timeout* o sin resultados de Diarios de Sesiones 1916.
  - `www.senado.gob.ar/parlamentario/sesiones/`: activo (`200 OK`), pero publica únicamente sesiones recientes (2026); no aloja Diarios de Sesiones de 1916.
  - `bcn.gob.ar` y `consulta.bcn.gob.ar`: catálogo bibliográfico de consulta presencial; no enlaza PDFs digitalizados del Diario de Sesiones 1916 ni de las Memorias del Interior.
- **Internet Archive:** búsquedas por título/creador/metadatos (`"Diario de sesiones"`, `"Cámara de Diputados"`, `"Cámara de Senadores"`, `"Asamblea Legislativa"`) para 1916 no devuelven volúmenes argentinos digitalizados (solo tomos decimonónicos y hasta ca. 1905).
- **Wikimedia Commons:** búsquedas por API (`allimages`, `search` en namespace `File`) para `Diario de sesiones`, `Camara de Diputados`, `Camara de Senadores`, `Asamblea Legislativa` y `BaANH` no contienen Diarios de Sesiones argentinos de 1916.
  - Sí se descargó `File:BaANH50598 Mensaje del Presidente de la Nación - Victorino de la Plaza (1916).pdf` (`_local/congreso1916/BaANH50598_Mensaje_1916.pdf`, 179 pp.): en su sección *Interior* (pp. 21–26) solo informa el total nacional de sufragantes (745.825 de 1.189.282 inscriptos = 62,71 %), sin desglose provincial ni departamental.
- **Google Books y HathiTrust:**
  - *Diario de sesiones de la Cámara de Diputados — Año 1916* (`Ft4kAQAAIAAJ`): disponible únicamente en **Vista de fragmentos** (`Vista de fragmentos`).
  - *Diario de sesiones de la Cámara de Senadores* (`catalog.hathitrust.org/Record/006059942`, `012100280`): devuelve `403 Forbidden` / detrás de verificación institucional en HathiTrust.

---

## 3. Boletín Oficial de la República Argentina (IA) y Memorias del Ministerio del Interior

- **Boletín Oficial (Internet Archive, `Boletin_Oficial_Republica_Argentina_1ra_seccion_1916-*`):**
  - Se escanearon automáticamente los archivos `_djvu.txt` de **153 números** de abril a octubre de 1916 (107 de abril–agosto en `bo1916_electoral_scan.txt`, reintento exitoso de `1916-06-06` y 45 de septiembre–octubre). No existe 2.ª sección ni *Registro Nacional* de 1916 en Internet Archive.
  - Solo publica decretos del Poder Ejecutivo: cambios de ubicación de mesas (`1916-04-01`, `1916-08-12`), decretos de convocatoria (`1916-04-01`, `1916-04-03`), cesantía del personal de las Juntas Escrutadoras (`1916-07-04`, decreto del 28-junio), reconocimiento de secretarios de la Junta de Capital (`1916-08-01`) y gastos electorales (`1916-06-23`). **No publica resultados electorales** (ni departamentales ni provinciales).
- **Memoria del Ministerio del Interior (1915–1916 y 1916–1917):**
  - **Wikimedia Commons (`BaANH`):** la serie de Memorias del Interior tiene `BaANH51120` (1911–1912) y `BaANH51125` (1913), y salta a `BaANH51081` (1923–1924). No están 1915–1916 ni 1916–1917.
  - **Internet Archive:** no figuran digitalizadas las Memorias del Interior argentinas de 1915–1916 ni 1916–1917.
  - **Biblioteca Digital del Ministerio de Justicia (`bibliotecadigital.gob.ar`):** solo contiene anexos de la *Memoria de la Policía de la Capital 1915–1916* (Anexo G, ítem 1940), sin cifras electorales.
  - **Archivo General de la Nación (`atom.agn.gob.ar`):** sin objetos digitales de comicios 1916 accesibles (y dominio inaccesible/404 en pruebas).
  - **Google Books (`IxxHAQAAMAAJ`, *Memoria del Ministerio del Interior presentada al Congreso Nacional*, 1916–1917, UIUC):** aparece marcada como *Vista completa*, pero la descarga directa de PDF y la consulta automatizada de páginas muestran **reCAPTCHA / HTTP 429 Too Many Requests** (no se intentó eludir el control). En búsquedas indexadas de Google sobre ese ID no aparecieron cuadros departamentales de electores.

---

## 4. Archivos locales en `_local/congreso1916/`

- `58-d-1916.pdf` y renders en `58d/` (`p_03.png`–`p_10.png`, `p_15.png`–`p_22.png`)
- `875-p-1916.pdf` y renders en `875p/` (`p_001.png`–`p_005.png`)
- `BaANH50598_Mensaje_1916.pdf`
- `santafe_piazzesi.pdf`
- `bo1916_scan.txt` y `bo1916_electoral_scan.txt`
