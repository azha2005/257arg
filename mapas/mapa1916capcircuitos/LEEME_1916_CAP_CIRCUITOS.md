# Capital Federal 1916 por circuito (Diputados nacionales)

Atlas local de las elecciones legislativas del 2 de abril de 1916 en la Capital Federal, desagregado en **198 circuitos** (sobre los **209 polígonos históricos** de la ciudad) y **826 mesas**.

```powershell
python mapas/mapa1916capcircuitos/preparar_datos.py
python mapas/mapa1916capcircuitos/build_1916_cap_circuitos.py
```

Salida principal: `mapas/mapa1916capcircuitos/atlas_1916_capital_circuitos.html` (HTML autónomo, ~172 KB), `dataset_1916_cap_circuitos.json` y `CONTROL_1916_CAP_CIRCUITOS.json`.

## Fuentes

| Qué | Fuente | Alcance |
|---|---|---|
| Votos por circuito | *La Vanguardia*, 6 al 14 de abril de 1916 (`transcripciones/1916dip/lavanguardia_abril1916/paginas_jpg/p-{045,053,062,069,077,084,092,097,103}.jpg`, más `LV-Abril-1916.pdf` p. 62) | 20 secciones, 198 circuitos (diputados nacionales) |
| Padrón, mesas y direcciones | Boletín Oficial de la República Argentina N.º 6645, 13 de marzo de 1916 (decreto del 28 de febrero de 1916, pp. 245-249; copia local `_local/mas1916/bora_1916-03-13.pdf`) | 209 circuitos/radios, 826 mesas, 165.299 inscriptos y local de cada mesa |
| Totales oficiales de la ciudad | Acta de proclamación de la Junta Escrutadora, 15 de abril de 1916 (exp. `21-P-1916`, pp. 7-8) y Cantón-Jorrat CD planilla 35 (`datos/canton_ciudad/cd_largo.csv`) | Totales de la ciudad y por sección (165.933 inscriptos, 126.425 votantes) |
| Geometría | `geometria/catalogo_shp/sin_fecha_verificada/circuitos_y_auxiliares/caba_circuitos_a537d25927/caba_circuitos.shp` (209 circuitos históricos pre-2008, `EPSG:22193`) | 209/209 polígonos (excluye `0000`, Puerto Madero / rellenos posteriores) |

## Validación geométrica (209 circuitos de 1916 = 209 circuitos pre-2008)

El conteo del Boletín Oficial del 13 de marzo de 1916 arroja exactamente **209 unidades**, en correspondencia uno a uno con `caba_circuitos.shp`, verificada por geocodificación de las direcciones del decreto contra el shapefile:

| Secciones 1916 | Unidades en BO (13-mar-1916) | Polígonos en `caba_circuitos.shp` | Agrupación en *La Vanguardia* |
|---|---:|---|---|
| 1.ª Vélez Sársfield | 13 (`Radios A-I`, `Circ. 2`, `3 N.E.`, `3 N.O.`, `3 S.`) | `0001`-`0013` (Secs. 1, 21, 22, 23) | 5 barrios: Vélez Sársfield (`1-7`), Mataderos (`8`), Liniers (`9`), V. Riachuelo (`10`), Nueva Pompeya (`11-13`) |
| 2.ª a 14.ª | 124 (`Circ. 4` a `127`) | `0014`-`0137` (`circ_209 = circ_1916 + 10`) | 123 polígonos: `Circ. 39` (98 inscriptos, sin urna propia) votaba en la 3.ª mesa de `Circ. 38`, se disuelven `48+49`; `21a` y `21b` (La Boca) se suman en `Circ. 21` (`0031`) |
| 15.ª San Bernardo | 13 (`128 Sud`, `128 Norte`, `128 Oeste`, `129` a `138`) | `0138`-`0150` (`128` = `138+139+140`; `129-138` = `circ_1916 + 12`) | 11 polígonos: los tres subcircuitos de `128` se disuelven en uno |
| 16.ª a 20.ª | 59 (`Circ. 139` a `197`) | `0151`-`0209` (`circ_209 = circ_1916 + 12`) | 59 polígonos directos |
| **Total** | **209** | **209 usados (0 faltantes, 0 duplicados)** | **198 polígonos en el mapa** |

## Cobertura y auditoría de datos

Todas las cifras fueron leídas visualmente sobre recortes de alta resolución y controladas por suma horizontal y contra el acta oficial `21-P-1916`:

- **Gallo (UCR):** suma de los 198 circuitos = **58.954** vs. acta oficial **58.983** (-29, -0,05 %).
- **Justo (PS):** suma de los 198 circuitos = **42.716** vs. acta oficial **42.726** (-10, -0,02 %). *(Nota: Cantón planilla 35 imprime 1.370 en Sección 9.ª por errata de 1.000 votos; *La Vanguardia* y el acta oficial confirman 2.390).*
- **Bonifacio (UCR, 8.º):** 49.249 vs. 49.143 (+106).
- **Penelón (PS, 8.º):** 37.796 vs. 37.776 (+20).
- **Inscriptos:** BO (28-feb-1916) = **165.299** vs. Cantón (2-abr-1916) = **165.933** (-634, -0,38 %, atribuible a altas/reclamos de marzo y la probable errata `697` por `597` en `Circ. 18` del BO).

### Cobertura por partido (sin imputaciones)
- **UCR y PS:** 198/198 circuitos (20/20 secciones). Ganadores: **UCR 165 circuitos**, **PS 33 circuitos**, 0 empates.
- **Alfredo L. Palacios (PSA / «Amarillos»):** 137/198 circuitos (14 secciones: 1.ª-9.ª, 12.ª-13.ª, 17.ª, 19.ª-20.ª). Las 6 secciones sin desglose por circuito (10.ª, 11.ª, 14.ª, 15.ª, 16.ª y 18.ª) quedan en beige con el total seccional en la ficha.
- **Lista PSA (Mantecón / Otros amarillos):** 102/198 circuitos (11 secciones: 1.ª-6.ª, 12.ª-13.ª, 17.ª, 19.ª-20.ª).
- **Partido Demócrata Progresista (Ibarguren / Virasoro):** 49/198 circuitos (secciones 1.ª-6.ª). Desde la 7.ª sección *La Vanguardia* dejó de imprimir al PDP por circuito; esas 14 secciones quedan en beige con su total seccional de Cantón en la ficha.
- **Electores presidenciales:** no fueron publicados por circuito en la prensa de 1916 (solo por sección 1.ª-20.ª).

### Erratas literales del diario conservadas
Se conservan literales las cifras impresas en *La Vanguardia* (ver detalle completo en `CONTROL_1916_CAP_CIRCUITOS.json`):
- **Circ. 13 (Sec. 3.ª):** Bonifacio impreso `197` frente a Gallo `195` (probable `177`, que cerraría exacto la suma de la sección).
- **Circ. 135 (Sec. 15.ª):** Justo impreso `511` frente a Penelón `515` (probable `551`).
- **Circ. 44 y Circ. 45 (Sec. 6.ª):** en *La Vanguardia*, Circ. 44 suma solo 26,5 % de sus 1.572 inscriptos (Gallo 182 + Justo 235) y Circ. 45 suma 119,0 % de sus 1.029 inscriptos (Gallo 601 + Justo 624), mientras que sumados dan 63,1 % sobre 2.601 inscriptos (igual al resto de la 6.ª). Probable mezcla o traslado de mesas entre ambas columnas en el escrutinio publicado; se conservan literales y se advierte en la ficha de ambos circuitos.

## Capas auxiliares
- **Secciones 1-20:** contornos y etiquetas de las 20 circunscripciones de 1916 (disueltos desde `caba_circuitos.shp`).
- **Barrios actuales:** los 48 barrios oficiales de la Ciudad (GCBA `barrios.geojson`, reproyectados a `EPSG:22193` y corregidos por el corrimiento de datum Campo Inchauspe del shapefile 2003 sin `.prj`: `+52,01 m` E y `-54,45 m` N, medido sobre 26 intersecciones exactas de tres barrios/circuitos en los 4 cuadrantes; error RMS = 3,69 m, IoU de Mataderos = 0,9981), recortados al perímetro de 1916 con bordes interiores únicos de un solo trazo, etiquetas centradas con `polylabel` y búsqueda insensible a tildes.

## Modos del visor (10 vistas)
1. **Ganó:** ganador por circuito (UCR 165, PS 33), intensidad por porcentaje bipartidario.
2. **UCR vs. PS:** escala divergente naranja-rojo sobre `Gallo / (Gallo + Justo)`.
3. **UCR:** votos a Gallo sobre inscriptos del BO (198/198).
4. **PS:** votos a Justo sobre inscriptos del BO (198/198).
5. **Palacios (PSA):** votos a Palacios sobre inscriptos del BO (137/198, resto beige).
6. **PDP:** votos a Ibarguren sobre inscriptos del BO (49/198, resto beige).
7. **Borratina UCR:** `(Gallo - Bonifacio) / Gallo` (198/198).
8. **Borratina PS:** `(Justo - Penelón) / Justo` (198/198).
9. **Corte Palacios:** `(Palacios - Otros amarillos) / Palacios` (102/198, resto beige).
10. **Densidad padrón:** inscriptos del BO por km² (198/198).

Atlas local, sin publicación en el sitio, paquete de Commons ni commit.
