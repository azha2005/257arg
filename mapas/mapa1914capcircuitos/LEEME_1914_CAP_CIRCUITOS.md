# Capital Federal 1914 por circuito (Diputados nacionales)

Atlas local de las elecciones legislativas del 22 de marzo de 1914 (más la complementaria del 5 de abril en el circuito 35) en la Capital Federal, desagregado en **195 circuitos** sobre los **209 polígonos históricos** de la ciudad, con los **28 candidatos** de las cuatro listas principales.

```powershell
python transcripciones/busqueda1914/lv1914_circuitos/consolidar.py
python mapas/mapa1914capcircuitos/preparar_datos.py
python mapas/mapa1914capcircuitos/build_1914_cap_circuitos.py
```

Salida principal: `mapas/mapa1914capcircuitos/atlas_1914_capital_circuitos.html` (HTML autónomo, ~277 KB), `dataset_1914_cap_circuitos.json` y `CONTROL_1914_CAP_CIRCUITOS.json`.

## Fuentes

| Qué | Fuente | Alcance |
|---|---|---|
| Votos por circuito (22-mar-1914) | *La Vanguardia*, tapas del 25 de marzo al 2 de abril de 1914 («El escrutinio», PDF del CEHTI en `_local/LV-1914-Marzo.pdf` y `_local/LV-1914-Abril.pdf`) | 20 secciones, 194 unidades (28 candidatos por circuito: 7 PS, 7 UCR, 7 Unión Cívica, 7 Partido Constitucional) |
| Circuito 35 (complementarias 5-abr-1914) | *La Vanguardia*, lunes 6 y martes 7 de abril de 1914, pp. 4-5 («El resultado de las elecciones complementarias» y «Los votos socialistas por circuito...») | Urna 206 (única escrutada en el circuito 35 de la 5.ª, cuyas dos mesas habían sido anuladas el 22-mar), 28 candidatos |
| Totales oficiales de la ciudad | Acta general de escrutinio y proclamación de la Junta Escrutadora, 6 de abril de 1914 (exp. `13-D-1914`, `transcripciones/busqueda1914/textos/capital_federal_13-d-1914.txt`, cotejada con *La Vanguardia* 6-7 abr. p. 5) | Cómputo oficial definitivo incluyendo las 19 urnas complementarias |
| Inscriptos y votantes por sección | Cantón-Jorrat CD planilla 34 (`datos/canton_ciudad/cd_largo.csv`) | 154.033 inscriptos, 109.698 votantes (71,2 %) |
| Geometría y barrios actuales | `caba_circuitos.shp` (209 circuitos históricos) y capa de 48 barrios del GCBA heredada de `mapas/mapa1916capcircuitos/dataset_1916_cap_circuitos.json` (ajuste datum `+52,01 / -54,45 m`, bordes interiores únicos) | 209/209 polígonos (0 sin dato) |

## Cierre y auditoría

- **Transcripción y auditoría de tablas:** `transcripciones/busqueda1914/lv1914_circuitos/base_larga.csv` + `correcciones_{A,B,C,D,E}.csv`. Todas las filas cierran contra el total impreso de cada sección (`no_cierran.csv` y `sospechosas.csv` vacíos). Cada celda releída o inferida queda registrada en la ficha del circuito y en el modo **Auditoría**.
- **Ganadores (195/195 circuitos):** **Partido Socialista 104**, **Unión Cívica Radical 80**, **Unión Cívica 8** (Belgrano, Recoleta, Retiro, Palermo y San Nicolás), **Partido Constitucional 1** (Circ. 130, Villa Devoto), **empate PS/UCR 2** (Circ. 35 en Flores/Caballito, 35-35; Circ. 140 en Villa Urquiza/Saavedra, 35-35).
- **Totales de la ciudad (cabeza de cada lista):**
  - Acta oficial definitiva `13-D-1914` (con las 19 urnas complementarias): PS (Repetto) **44.335**, UCR (Castellanos) **38.722**, Unión Cívica (Beazley) **20.222**, Partido Constitucional (Dellepiane) **15.193**.
  - Recuadro «Totales» de *La Vanguardia* (2-abr, antes de complementarias): PS **43.336**, UCR **37.517**, UC **20.130**, PC **15.154**.
  - Suma de cabezas de los 195 circuitos: PS **43.458**, UCR **37.650**, UC **20.159**, PC **15.625**.
  - **Errata en Cantón-Jorrat (planilla 34):** Unión Cívica figura con `21.131` en la ciudad porque la Sección 20.ª (Socorro) está impresa con `2.300` en lugar de `~1.300` (el acta `13-D-1914` confirma `20.222` en toda la Capital y *La Vanguardia* da `1.293` en la 20.ª).

## Notas particulares y huecos resueltos

- **Circuito 35 (Sec. 5.ª, Flores/Caballito):** ausente en el cuadro del 27-mar porque sus dos mesas (urnas 205 y 206) fueron anuladas y convocadas a complementarias el 5-abr. La Junta escrutó la urna 206 (PS 35, UCR 35, PC 14, UC 3), incorporada literal al mapa y confirmada en la tabla final socialista de *La Vanguardia* (6-7 abr. p. 5).
- **Circuitos 40 a 43 (Sec. 6.ª, San Carlos Sud):** no salieron publicados por separado en *La Vanguardia* (ni en el cuadro del 28-mar ni en el resumen final del 6-7 abr., que solo imprimen los circuitos 44 a 48 más el total seccional). Se muestran agrupados como total de la 6.ª menos la suma de los circuitos 44 a 48.
- **Sección 1.ª y circuitos agrupados:** los 5 barrios de la 1.ª (`1-7`, `8`, `9`, `10`, `11-13`), `38-39` (`48+49`) y `128` (`138+139+140`) se disuelven exactamente como imprime el diario.

## Modos del visor (9 vistas)

1. **Ganó:** ganador entre las cuatro listas (PS 104, UCR 80, UC 8, PC 1, empate 2).
2. **PS vs. UCR:** duelo bipartidario `cabeza PS / (cabeza PS + cabeza UCR)`.
3. **PS / UCR / Unión Cívica / Constitucional:** porcentaje de la cabeza de cada lista sobre la suma de las cuatro cabezas.
4. **Borratina PS / Borratina UCR:** diferencia entre el candidato más y menos votado de la lista en cada circuito.
5. **Auditoría:** cantidad de celdas releídas o inferidas por circuito.

Atlas local, sin publicación en el sitio, paquete de Commons ni commit.
