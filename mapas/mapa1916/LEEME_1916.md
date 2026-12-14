# Presidenciales 1916 (electores, 2 de abril): atlas por departamento

`python mapas/mapa1916/build_1916.py` (equivale a `python transcripciones/entreguerras/construir.py 1916p`) regenera `atlas_1916.html`, `dataset_1916.json` y `CONTROL_ATLAS.json`. Usa el constructor de entreguerras (geometría `Departamentos_1914`, el mismo dibujo que 1918-1940) con el contrato de datos de `transcripciones/entreguerras/atlas_datos_1916p.py`. Las filas salen de `transcripciones/1916presi/datos_1916p.py`. Modos: GANÓ, UCR (Yrigoyen), CON (Rojas), PDP (De la Torre), PS (Justo), DIS (UCR Disidente) y PART.

No reemplaza a `mapas/mapa1916dip/` (diputados del mismo día) ni a la ucronía `mapas/mapa1916fic/`.

## Estimaciones y Santiago del Estero entero (14 de diciembre de 2026)

Pedido del usuario: «pinta sde de sólido rojo y deja solo las estimaciones de San Luis y Córdoba, que son las más sólidas; saca las de San Juan». Santiago del Estero va entero con el total provincial (en GANÓ, el rojo base de la UCR), sin `solidExcept`. El parcial urbano de Capital sigue en su ficha. Seis polígonos llevan rayado por `transcripciones/1916presi/estimaciones_partes/integrar.py`: San Luis (San Martín, Junín, Ayacucho y Chacabuco después de Renca) con cifras simuladas sobre los partes del 9 al 11 de abril, y Córdoba (Cruz del Eje y Río Seco) solo con el signo de la ventaja radical, porque la resta diverge más de 23 puntos de diputados. Los siete de San Juan siguen en gris. La clave «Rayado · estimación o indicio parcial» va en la leyenda; para que entre en el póster la leyenda arranca en y=1170. Método y sensibilidad en [`estimaciones_partes/LEEME.md`](../../transcripciones/1916presi/estimaciones_partes/LEEME.md).

## Salta incorporada el 13 de diciembre de 2026

Los [38 colegios de la Junta](https://apym.hcdn.gob.ar/uploads/expedientes/pdf/41-p-1916.pdf#page=10) cubren 21 departamentos. Se conservan las nueve filas de prensa para cotejo. El mapa toma un nombre por lista con desglose completo y cierre individual, Juan R. Uriburu por Unión Provincial (PDP), Carlos Outes por UCR y Ernesto Alarcón por PS. Los porcentajes usan la suma de esos tres nombres. El 23 de abril se repitió la mesa 5 de Rivadavia. Uriburu obtiene allí 120 + 82 = 202. Los 205 votantes del escrutinio inicial se indican en la nota para evitar confundirlos con el cierre. Los blancos y anulados son métricas separadas.

Las fichas explicitan que la correspondencia territorial es provisional, en particular Luna Muerta en Orán. Los votos nominales de Outes difieren de los de Saravia, quien figura con 6.769 en la proclamación y suma 6.768 por colegio. La ficha provincial conserva la tabla de la Wikipedia. [Transcripción, controles y búsqueda de las cuatro provincias restantes](../../transcripciones/1916presi/apym_1916/LEEME.md).

## Tres parciales incorporados el 13 de diciembre de 2026

Por pedido del usuario se pintan Coronel Pringles y General Pedernera con los tramos de electores recuperados por resta de acumulados, y Capital de Santiago del Estero con las 23 mesas urbanas de La Prensa. Las tres fichas y el CSV indican el alcance. GANÓ y los porcentajes corresponden a las listas del parcial. En los dos departamentos de San Luis el modo PS queda sin dato y PART usa las cifras departamentales del comicio. En Capital santiagueña falta participación. [Fuentes y controles](../../transcripciones/1916presi/revision_13dic/TRAMOS.md).

## Resultado nacional y provincial

La torta, las barras, las métricas y la ficha de cada provincia salen de la tabla del artículo «Elecciones presidenciales de Argentina de 1916» de la Wikipedia en español (rev. 176409558; `transcripciones/1916presi/w1916.txt` y `wiki_provincias_1916.json`), con clave propia `WIKI['1916p']` en `comun/wikitop.py`.

| Bloque | Votos | Qué suma |
|---|---:|---|
| UCR (Yrigoyen) | 340.802 | Unión Cívica Radical; en Santa Fe, los radicales situacionistas |
| CON (Rojas) | 150.245 | Concentración Conservadora: Conservador (Buenos Aires, La Rioja), Popular (Mendoza, San Luis), Unión Democrática (Santiago), Autonomista (Corrientes), Concentración Cívica (San Juan), Provincial (Jujuy) |
| PDP (De la Torre) | 135.308 | PDP; Unión Provincial (Salta); Concentración Catamarqueña; demócratas de Córdoba, Entre Ríos y Tucumán; liberales de Corrientes |
| PS (Justo) | 66.397 | Partido Socialista |
| DIS | 28.116 | UCR Disidente de Santa Fe (sin fórmula) |
| otros | 347 | Partido Socialista Argentino (Buenos Aires) |

Logo de la Concentración Conservadora (14-dic-2026, pedido del usuario): la bandera de la boleta de Concentración Cívica de San Juan del expediente 19-P-1916, p. 40, vectorizada y con el rayado pasado a celeste (`logos/Boleta_Concentracion_Civica_San_Juan_1916_color.svg`, entera; ver `transcripciones/1916presi/boletas/LEEME.md`). Antes iba sin logo. «PDP y aliados» lleva en blanco el «P. D.» de la boleta del Partido Demócrata de Córdoba de 1919 (167-OV-1919, p. 26) en lugar del escudo del PDP: es posterior a la elección, pero el usuario pidió usarlo. El «P. D.», la bandera de Concentración y el emblema del PS van centrados bajo la parte visible de la bandera UCR, que se recorta a la izquierda y queda como antes (`eje=True` y `bl` en `transcripciones/entreguerras/atlas_datos_1916p.py`, parche en `construir.py`).

Positivos 721.215, en blanco 26.256, votantes 747.471, inscriptos 1.189.254. Colores y emblemas, los de `mapa1916dip`: bandera radical bicolor para la UCR, escudo del PDP, emblema del PS y siglas CC y UCRD. Excepción (pedido del usuario, 8-dic-2026): la UCR Disidente va en frambuesa #c2185b, no en el rojo oscuro #a52a2a de diputados, para que no se confunda con los tonos oscuros de la UCR.

## Fuentes por unidad

1. **Votos de electores, de fuentes de época:**
   - **Capital Federal, las 20 circunscripciones.** 1 a 14: *La Prensa*, 12 de abril de 1916, p. 11 («Los votos para electores escrutados hasta anoche», radicales y socialistas por circunscripción); la 1.ª a 4.ª también salen el 7 de abril, p. 11, y la 8.ª el 10 de abril, p. 11. 15 a 20: *La Vanguardia*, 13 y 14 de abril de 1916, p. 2 (PDF del mes en cehti.org), porque Internet Archive no tiene esas páginas de *La Prensa*.
   - **Buenos Aires, los 108 polígonos.** *La Vanguardia*, 21 de abril de 1922, p. 4: el cuadro retrospectivo «Presidente y vice» de 1916 por partido, con columnas PR, PC y PS. Es el borrador de `mapas/mapa1916dip/ba16presi/`, salvo **Salto** corregido a `437 UCR / 1.044 CON / 11 PS` con *La Nación* 13-abr-1916 p. 10 (por error de copia de LV 1922 desde Rojas; reserva en San Antonio de Areco).
   - **Catamarca (15/15), Corrientes (24/24), Entre Ríos (14/14), Jujuy (14/14), Santa Fe (19/19), Tucumán (11/11), Córdoba (23/25), San Juan (13/20), San Luis (4/8) y Santiago del Estero (1/26).** Despachos de la Junta Escrutadora leídos a ojo en recortes nativos (172 filas activas de las 181 en `transcripciones/1916presi/laprensa_departamentos.csv`, columna `diario`):
     - *La Prensa* (IA, 7 al 12 de abril de 1916, más los números CRL 4, 5, 6, 13 y 14 de abril y 8-abr p. 6 para Jáchal: Entre Ríos cuadro completo 14-abr p. 12, Catamarca El Alto/La Paz/Santa Rosa y mejoras Capayán/Paclín/Pomán, Jujuy Capital/San Antonio, Corrientes San Cosme y Empedrado electores, San Juan Trinidad/Rivadavia/Santa Lucía/Chimbas y Jáchal derivado parcial 13/17 mesas, Santa Fe General Obligado directo 13-abr p. 13);
     - *La Nación* (CRL, 4 al 25 de abril de 1916, 22 números): Catamarca Ancasti (`28/370`) y confirmación de listas íntegras en toda la provincia; Córdoba General Roca, Juárez Célman, Unión (`2.936/1.238`), San Alberto y confirmación sin pliegue de Capital/Calamuchita/Colón/Minas; Salta La Caldera, Rosario de la Frontera y parciales Rosario de Lerma y Campo Santo; San Luis Belgrano y San Juan Calingasta derivados provisionalmente por resta de acumulados; Santa Fe Las Colonias directo (`1.269/493/55/2.713`) y cotejos; Entre Ríos cotejo 8–11 abr y mesas complementarias del 16-abr (20 y 23-abr, sin sumar al base); Jujuy Ledesma complementarias; Capital Federal confirmación de ausencia de PDP en electores (16-abr p. 11);
     - *La Época* (Buenos Aires, IA, 4 al 12 de abril): Mendoza, Corrientes (Capital, Saladas, San Roque, Mercedes, Sauce, General Paz, Monte Caseros, San Miguel), Salta (Capital, La Viña, La Candelaria, Chicoana, Metán), Catamarca (Tinogasta inicial) y San Juan (Capital);
     - *La Reacción* (Rosario, Biblioteca Argentina "Dr. Juan Álvarez", abril de 1916): Santa Fe (Constitución y Vera directos; cotejo en Las Colonias), San Juan (Concepción), Catamarca (Capital, Ambato, Valle Viejo, Piedra Blanca; más cotejo en Capayán/Paclín/Pomán/Tinogasta), Corrientes (Itatí y San Luis del Palmar; más cotejo en 8 departamentos y Empedrado diputados) y cotejo de Entre Ríos (Paraná);
     - *Diario Santa Fe* (IA, 11 de abril, p. 2, cuadro de la Junta): Santa Fe La Capital y Garay;
     - *La Vanguardia* (6 y 7 de abril de 1916, p. 2, PDF de cehti.org): San Juan Desamparados y San Luis La Capital.
     Detalle y recortes por fila en `transcripciones/1916presi/laprensa_departamentos.csv` (lotes de origen y notas de verificación en `transcripciones/1916presi/parciales/` y `transcripciones/1916presi/parciales_crl/`).
   - **La Rioja, los 18 departamentos.** Actas de la Junta Escrutadora (4 al 22 de abril de 1916) en el expediente 9-D-1916 de la Cámara de Diputados (copia de la HCDN en la Wayback Machine, 190 pp.), mesa por mesa, con columnas de diputados y de electores. Se suman las mesas de cada colegio, incluidas las tres anuladas que se repitieron el 16 de abril (Capital 13, General Roca 6, General San Martín 4). La suma (radicales 5.458, conservadores 6.740, socialistas 23) es el cómputo final del acta. Transcripción por mesa en `transcripciones/1916presi/larioja_9D_mesas.csv`.
   - **Mendoza, los 16 polígonos.** Resumen por departamento del acta de la Junta Escrutadora (expediente 31-P-1916 de la Cámara de Diputados, copia en la Wayback Machine, 102 pp., PDF pp. 91-95, pp. 44-46 del acta), a máquina y con las cifras en letras. Reemplaza a los despachos de prensa leídos antes, con los que coincide salvo La Paz (14 socialistas en *La Prensa*, 11 en el acta) y San Rafael (951 radicales y 33 socialistas en *La Prensa*, 954 y 36 en el acta). Los votos por mesa están en las pp. 5-90 del PDF, sin transcribir.
2. **Supuestos sobre cifras ilegibles o sin partido**, pedidos por el usuario el 8 de diciembre de 2026 («todo lo posible coloreado»):
   - **Dígitos tapados por el pliegue o cortados en el escaneo.** Córdoba Capital 8.923, Calamuchita 1.157, Colón 1.347, San Alberto 958, San Javier 954 (o 984) y Tercero Arriba 1.620; Monteros (Tucumán) 2.183 radicales; Unión (Córdoba) 1.233 demócratas (las dos últimas cifras, borrosas). En cada caso se elige la lectura coherente con los candidatos a diputados del mismo despacho; la ficha lo dice.
3. **Pintado sólido en Santiago del Estero y gris donde no hay cifra de electores** (pedido del usuario, 13 de diciembre de 2026: «pinta SDE en solido... deja grises los que no tengamos datos, no lo reemplaces por diputados»). Tras la integración CRL del 13-dic-2026 (*La Prensa* 5 números faltantes + *La Nación* 4–25 abr y el acta salteña, **11 de 15 distritos con todas las unidades representadas**):
   - **Santiago del Estero.** Desde el 14-dic-2026 el total provincial se aplica a los 26 departamentos (antes Capital iba aparte con el parcial urbano, que queda en la ficha).
   - **Sin cifra de electores:** los 7 de San Juan, en gris (#9e9e9e). Los 4 de San Luis y 2 de Córdoba que estaban en gris llevan rayado de estimación (ver arriba). Se mantiene `UMBRAL_SUSTITUTO = None`.

Territorios nacionales y Los Andes: gris, no votaban.

**Participación (PART):** inscriptos y votantes del comicio, los mismos para diputados y electores. En Capital vienen del CD (inscriptos del censo de 1914); en Salta, el 41-P solo da votantes, sin padrón por colegio, así que PART queda en beige. En el resto se usa el atlas de diputados por polígono. Quedan en beige La Rioja (sin votantes) y Necochea, Tres Arroyos y Juárez (dato compartido de Cantón). Las fichas dicen cuándo la suma de las listas no coincide con los votantes.

## Cierres contra la Wikipedia (solo unidades con votos de electores)

| Provincia | Unidades | UCR | CON | PDP | PS | DIS |
|---|---:|---|---|---|---|---|
| Buenos Aires | 108 | 85.391 / 84.118 | 90.915 / 89.447 | | 7.219 / 7.127 | |
| Capital Federal | 20 | 61.550 / 61.604 | | 0 / 13.617 | 52.892 / 52.895 | |
| Córdoba | 23 de 25 | 43.551 / 46.091 | | 19.782 / 20.037 | 599 / 693 | |
| Santa Fe | 19 de 19 | 23.577 / 24.090 | | 21.166 / 22.161 | 1.761 / 1.978 | 28.253 / 28.116 |
| San Juan | 13 de 20 | 5.712 / 7.572 | 6.995 / 9.170 | | 229 / 378 | |
| Tucumán | 11 de 11 | 24.900 / 25.023 | | 15.255 / 15.040 | 872 / 828 | |
| Mendoza | 16 de 16 | 14.704 / 15.082 | 10.017 / 10.444 | | 1.047 / 1.048 | |
| Jujuy | 14 de 14 | 3.511 / 3.501 | 5.238 / 5.265 | | | |
| Catamarca | 15 de 15 | 5.764 / 5.771 | | 8.656 / 8.795 | 39 / 97 | |
| Corrientes | 24 de 24 | 12.951 / 12.798 | 9.256 / 9.645 | 16.944 / 17.112 | 43 / 155 | |
| Salta | 21 de 21 | 6.768 / 6.799 | | 10.909 / 10.909 | 120 / 107 | |
| Entre Ríos | 14 de 14 | 24.043 / 25.947 | | 20.819 / 21.323 | 591 / 620 | |
| San Luis | 4 de 8 | 1.452 / 3.030 | 2.191 / 5.697 | 2.433 / 6.314 | sin dato / 56 | |
| Santiago del Estero | 1 de 26 | 1.798 / 13.925 | 818 / 13.921 | 141 / sin dato | 163 / 287 | |
| La Rioja | 18 de 18 | 5.458 / 5.451 | 6.740 / 6.656 | | 23 / 128 | |

Las diferencias se dejan como están; no se ajusta nada.
- **Buenos Aires:** *La Vanguardia* suma más que la Wikipedia, y sus propios totales impresos (PR 85.680, PC 91.816, PS 7.182) tampoco cierran con las filas. En Salto se corrige con *La Nación* 13-abr p. 10 (`437/1.044/11`), y en San Antonio de Areco consta en reserva que *La Nación* invierte `708 CON / 550 UCR`.
- **Capital:** el cuadro de *La Prensa* no trae columna demócrata por circunscripción. *La Nación* 16-abr p. 11 confirma que el PDP no presentó lista de electores en Capital y que los 13.617 votos provienen de Carlos Ibarguren, candidato a diputado (en el modo PDP Capital sigue en 0 %).
- **Cotejo:** las lecturas de prensa contra los diputados de cada departamento están en `transcripciones/1916presi/cotejo_prensa_vs_diputados.csv` (398 filas). Casi todas quedan a menos del 2 %. Los desvíos grandes son de una sola lista (por ejemplo, disidentes de San Justo y San Martín en Santa Fe, o demócratas de Marcos Juárez y San Justo en Córdoba) y se conservan como en el diario. Los desvíos de La Rioja (hasta +1.589 %) no son de la prensa: son los errores del cuadro de Cantón que deja ver el acta (arriba, en Reservas).

## Reservas

- **Números perdidos de *La Prensa* en Internet Archive.** Del 4, 5 y 6 de abril están las páginas de avisos pero no las electorales, y del 13 y 14 faltan las páginas del final del escrutinio (Internet Archive tiene un solo escaneo por día). *La Vanguardia* cubre Capital 15 a 20 y *La Época* (Buenos Aires, también en Internet Archive) parte de Mendoza, Corrientes y Córdoba; de lo demás traen sobre todo totales acumulados. *La Nación* de abril de 1916 no está en Internet Archive (solo el 9 de julio). Por eso faltan:
  - los primeros días de casi todas las provincias;
  - Constitución, General Obligado, Las Colonias y Vera de Santa Fe: el *Diario Santa Fe* de Internet Archive tiene tres páginas por número y no los publica uno por uno.
- **Garay (Santa Fe):** el despacho de *La Prensa* imprime para electores las mismas cuatro cifras que San Javier (583, 519, 171, «ninguno»). Garay va con el cuadro del *Diario Santa Fe* (493, 420, 135), que para San Javier da 550, 559 y 171; San Javier conserva la lectura de *La Prensa* con reserva.
- **Mendoza Capital:** el acta y *La Época* dan 3.594 radicales; *La Vanguardia* imprime 3.514.
- **Mendoza, total del acta:** 10.444 populares, 15.083 radicales y 1.048 socialistas (la Wikipedia da 15.082 radicales). Los 17 departamentos del resumen suman 82 populares y 53 radicales menos (los socialistas cierran); a diputado la diferencia es casi la misma (81 y 53), así que es una partida que la Junta sumó al total sin asignarla a un departamento. No se reparte. En San Martín el acta da 82 socialistas para electores y 83 a diputado; Cantón, 33.
- **Santa Fe La Capital:** el cuadro del *Diario Santa Fe* (11 de abril) da 2.849, 4.484 y 997; *La Época* del 7, al terminar la capital, 2.758, 4.348 y 973. Se usa el cuadro, posterior.
- **Corrientes:** *La Época* llama «conservadores» a los autonomistas. Sauce, empatado con los votos a diputado, lo ganan los demócratas con los de electores.
- **Tipo de cómputo:** «candidatos a electores», «listas completas» o totales sin categoría (Minas, Sobremonte, Pocito, Caucete). Se dice en cada ficha.
- **Marcos Juárez:** falta una mesa.
- **Tucumán:** el despacho que cierra Cruz Alta dice «Burruyacú» (errata del diario). Trancas trae 84 demócratas para electores contra 267 a diputado, como en el impreso. Las once filas no cierran exacto con la Wikipedia (arriba).
- **Catamarca:** el despacho de Andalgalá, Belén y Santa María habla de «mesas»; Capayán lleva 7 de 8 mesas (falta mesa 8/3 protestada) y Tinogasta suma el escrutinio inicial de *La Época* 6-abr (`769/809`) más las 2 mesas de electores de *La Prensa* 7-abr (`148/147`, excluidas en *La Reacción* `762/809`). Capital, Ambato, Valle Viejo, Piedra Blanca, Capayán, Paclín y Pomán no explicitan categoría en los telegramas de prensa; constan las diferencias entre *La Época* y *La Reacción* en la `reserva` de cada fila.
- **Mendoza, San Rafael:** sin General Alvear (326 radicales, 345 populares y 1 socialista en el acta), que no tiene polígono en 1914.
- **Goya y demás reservas de Corrientes:** en Goya (*La Prensa* 11-abr) se suspendió el escrutinio de dos urnas y se anularon tres (*La Época* 12-abr p. 1 trae una suspendida: 6 aut., 38 rad., 30 dem.; no se sumó a LP). Las diferencias entre *La Prensa*, *La Época* y *La Reacción* en Capital, Curuzú Cuatiá, Esquina, General Paz, Lavalle y Monte Caseros, así como las mesas anuladas o suspendidas (Bella Vista, Concepción, Mburucuyá, Santo Tomé), figuran en `reserva`.
- **Jujuy:** el 12-dic-2026 se rescataron Humahuaca (sumando las 2 urnas restantes del despacho superior de *La Prensa* 8-abr p. 6 col. 2 a las 4 urnas ya transcriptas) y Rinconada, Santa Catalina y Yavi (*La Prensa* 9-abr p. 11, donde el OCR había omitido los dos primeros). Quedan en gris Capital y San Antonio (cuyo acumulado conjunto previo en *La Prensa* 7-abr es `969 / 1.190`). El expediente 49-D-1916 (Jujuy, 18 pp.) solo trae el diploma de Puch y el acta general con los totales de la provincia: no sirve por departamento.
- **Salta, prensa sustituida por 41-P:** Capital (35/35 mesas: Rectoral 1–19 + Candelaria 1–16 en *La Época* 4 y 5-abr; el «mesa 20» de diputados ocupaba el lugar de mesa 2), La Viña (6/6) y La Candelaria (4/4) completos; Chicoana (7/8, faltó mesa 6.ª) y Metán (8 mesas parciales, faltan mesa 7.ª reservada y San José de Orquera) con reserva.
- **Santa Fe (Constitución, Las Colonias, Vera, General Obligado):** Las Colonias toma *La Época* 12-abr (`2.707` DIS, que cierra el salto del acumulado `22.423 -> 25.131`; *La Reacción* 13-abr imprime `2.797`). Constitución y Vera provienen de *La Reacción* 13 y 14-abr; Vera (`676` UCR) cierra exacto `23.414 + 676 = 24.090` UCR con Wikipedia. General Obligado (`2.879` UCR, `344` PDP, `687` DIS) es un valor **derivado provisional** por resta de los acumulados consecutivos de *La Reacción* 13-abr tras Constitución (`20.535 / 21.643 / 26.350`) y 14-abr previo a Vera (`23.414 / 21.987 / 27.037`), sujeto a reemplazo si aparece su despacho directo. El cuadro «COMICIOS DE SANTA FE» de *La Prensa* 16-abr contiene cifras de diputados, no de electores.
- **Entre Ríos (Paraná):** *La Reacción* 8-abr p. 5 da `4.626 / 3.887 / 147` explícitamente como electores del departamento Paraná (con reserva por déficit frente a los 10.922 votantes en Cantón diputados y mesas anuladas). *La Época* 7-abr trae solo Paraná ciudad (`2.883 / 1.864 / 144`, 34 mesas).
- **San Juan (Capital, Concepcion, Chimbas):** Capital explícito en electores en *La Época* 4-abr p. 1 (`1.132 / 873 / 78`); Concepcion explícito en *La Reacción* 5-abr p. 5 (`608 / 758 / 38`, 10 mesas); Chimbas (`84 / 54`) corresponde a una única urna en *La Época* 5-abr sin categoría explícita (con reserva).
- **San Luis (La Capital):** *La Vanguardia* 7-abr p. 2 (`1.290` dem., `1.217` pop., `715` rad.); *La Prensa* 7-abr p. 12 imprime `625` radicales en 27 mesas sin nombrar departamento (probable errata por `715`).
- **La Rioja:** el acta (5.458, 6.740, 23) no coincide con la tabla provincial de la Wikipedia (5.451, 6.656, 128); se deja el acta. Gobernador Gordillo no tiene mesas en el acta. San Blas de los Sauces empata 358 a 358 (*La Prensa* del 8 de abril comenta la coincidencia) y en GANÓ va rayado en los dos colores (UCR `#bf0015` y CON `#29b5aa`). Las columnas de diputados del mismo acta dan, colegio por colegio, casi lo mismo que las de electores, y muestran errores grandes en el cuadro de diputados de Cantón para La Rioja (por ejemplo Sanagasta 21 conservadores contra 215, Castro Barros 36 radicales contra 363, General Lavalle 27 conservadores contra 456, General Sarmiento 23 contra 232): `mapa1916dip` sigue con Cantón, sin corregir. En PART La Rioja sigue en beige (no se transcribieron votantes por mesa).
- ***La Vanguardia*:** la continuación Rojas–Zárate tiene encabezado «1920» (ver `mapas/mapa1916dip/COTEJO_presidencial_BA.md`).
- **Fuentes que siguen pendientes:**
  - *La Nación* de abril de 1916 (no está en Internet Archive; la Hemeroteca de la Biblioteca Nacional, en sala);
  - NewspaperARCHIVE (otra digitalización de *La Prensa* y *La Época*), hoy fuera de alcance: la cuenta de la Wikipedia Library dejó de calificar (pide 10 ediciones en el último mes);
  - **Hemeroteca Digital de Santa Fe** (`503 Service Unavailable` el 12-dic-2026) y CRL bajo AWS WAF.

## Controles

- `CONTROL_ATLAS.json`: **321** polígonos con votos de electores (incluyendo Calingasta, Jáchal 13/17 mesas y Belgrano derivados provisionalmente), los **26** de Santiago del Estero pintados sólidos con su total provincial (`solid: ["Santiago del Estero"]`, desde el 14-dic-2026), **6** rayados por estimación (San Luis 4, Córdoba 2) y **7** en gris sin cifra de electores (`#9e9e9e`, San Juan; 85 territorios/Los Andes en `#cfcfcf`). Ganadores por polígono en `unidades_con_votos`: UCR 139, CON 108, PDP 60, DIS 10, PS 3 y un empate rayado UCR/CON (`emp-UCR-CON-2`, San Blas de los Sauces, 358 a 358). `sin_poligono: []`. El mini de provincias sigue pintado con el total de cada provincia y el recuadro `sj` encuadra el Gran San Juan completo.
- Al correr `construir.py 1918`, `CONTROL_ATLAS.json` y `dataset_1918.json` quedan idénticos (sin cambios nuestros en `construir.py` tras el soporte previo de `1916p`; `atlas_1918.html` solo difiere en una columna `#b-csv` heredada del `template.html` ya modificado en el repo y se restauró sin cambios).
- Capturas de los siete modos en `img/`, exportaciones en `png_blanco/mapa1916/` y `png_transparentes/mapa1916/`. Se verificaron por clic Capital de Salta, Rivadavia, Orán y Capital de Santiago, el desplegable de fuentes y la descarga CSV de 444 unidades con 21 referencias al 41-P. En los siete modos se compararon las filas fuera de Salta por nombre de lista y los totales nacionales con la versión anterior, sin diferencias.
