# Electores de presidente, 2 de abril de 1916: transcripciones

**[Salta, planilla presidencial hallada en 41-P-1916](apym_1916/LEEME.md)**, 13-dic-2026. Acta por 38 colegios, complementaria y cruce propuesto con los 21 departamentos. Integrado al atlas con Uriburu, Outes y Alarcón. Incluye referencias a los envíos de actas de San Luis, Santiago del Estero, San Juan y Córdoba.

**[Tres parciales para los huecos del atlas](revision_13dic/TRAMOS.md)**, 13-dic-2026. Capital de Santiago del Estero, Pringles y General Pedernera. Las [tres filas incorporadas](revision_13dic/filas_propuestas.csv) conservan el alcance de los despachos y quedan fuera de los totales departamentales.

**[Revisión de los cinco distritos con faltantes, 13-dic-2026](revision_13dic/LEEME.md).** El expediente 58-D, p. PDF 11, sí contiene votos presidenciales de una mesa de Rivadavia, Salta. El 7-D, pp. 11–13, permite cotejar las 40 candidaturas principales de Santiago del Estero y las 14 proclamaciones. Hay diferencias entre las actas y los totales usados por el atlas en los cinco distritos. Los demás parciales quedan en revisión.

Material del atlas `mapas/mapa1916/` (ver su `LEEME_1916.md`). Leído a ojo en las imágenes de Internet Archive, de los ítems `LaPrensa_BuenosAires_19160403` a `19160520`, recortados a resolución nativa por IIIF. Para los números que faltan en *La Prensa* se usaron *La Vanguardia* de abril y mayo de 1916 (PDFs de cehti.org, CeDInCI), *La Época* de Buenos Aires (`LaEpoca_BuenosAires_19160403` a `0429` en IA), el *Diario Santa Fe* (`DiarioSantaFe19160403` a `0430` en IA) y *La Reacción* de Rosario (abril de 1916, Colección Histórica Digital de la Biblioteca Argentina "Dr. Juan Álvarez"), leídos igual, a ojo. *La Nación* de abril de 1916 no está en Internet Archive (solo en sala en BNMM). El OCR de Internet Archive se usó solo para ubicar páginas, porque confunde cifras: Pocito sale 731 donde la imagen dice 781, y en Salta Capital/Rinconada omite o deforma dígitos.

| Archivo | Qué es |
|---|---|
| `w1916.txt`, `wiki_provincias_1916.json` | wikitext del artículo (rev. 176409558) y su tabla «Resultados por distrito» |
| `capital_laprensa.csv` | Capital, las 20 circunscripciones: radicales y socialistas, votos para las listas de electores; 1 a 14 de *La Prensa* (7 y 12 de abril, p. 11), 15 a 20 de *La Vanguardia* (13 y 14 de abril, p. 2) |
| `laprensa_departamentos.csv` | **181 filas, 172 activas y 9 de Salta para cotejo** (146 previas + 3 parciales + 32 nuevas y 9 reemplazos/mejoras del barrido CRL del 13-dic-2026, incl. Jáchal parcial): Entre Ríos (14), Catamarca (15), Jujuy (14), Corrientes (24), Santa Fe (19), La Rioja (18, actas exp. 9-D), Mendoza (16, acta exp. 31-P), Tucumán (11), Córdoba (23), San Juan (13), Salta (9), San Luis (4) y Santiago del Estero (1); fecha, página, despacho, cita, tipo de cómputo, notas, reservas y `diario` (vacío = *La Prensa* IA) |
| `parciales/` y `parciales_crl/` | Lotes de trabajo y auditoría del barrido del 12-dic-2026 (`parciales/`) y del barrido CRL de *La Prensa* (4, 5, 6, 13 y 14 abr) y *La Nación* (4–25 abr) del 13-dic-2026 (`parciales_crl/`: `lp_crl.csv`, `ln_4a7.csv`, `ln_8a11.csv`, `ln_12a18.csv`, `ln_19a25.csv`, notas y `verificacion_crl.md`) |
| `larioja_9D_mesas.csv` | La Rioja, actas de la Junta Escrutadora (exp. 9-D-1916): página del PDF, colegio, mesa, circuito, electores por lista y diputados por lista (dos cifras separadas por «/» cuando los dos candidatos de la lista sacaron distinto); incluye las mesas repetidas el 16 de abril |
| `cotejo_prensa_vs_diputados.csv` | Cada cifra de electores (398 comparaciones sobre las 177 filas de `laprensa_departamentos.csv` con dato en `mapa1916dip`) contra los diputados del mismo departamento |
| `datos_1916p.py` | Arma las filas del atlas: prensa (incl. `'La Nación': 'LN'` y `'La Reacción': 'LR'` en `ABREV`), actas, *La Vanguardia* 1922 para Buenos Aires (con Salto corregido por *La Nación* 13-abr p. 10) y los grises (`UMBRAL_SUSTITUTO = None`); `python datos_1916p.py` imprime los cierres |

## Hallazgos

- **Capital, planilla 36 del CD de Cantón y Jorrat (presidente 1916).** La columna U.C.R tiene siempre la cifra mayor. En las circunscripciones 2, 4 y 8 *La Prensa* da esa cifra a los socialistas: 2.469, 4.472 y 3.348. El resto de las cifras coincide con *La Prensa* del 12 de abril. El visor `mapas/capital_canton/` hereda la inversión y no se corrigió.
- **Capital, circunscripciones 15 a 20 (*La Vanguardia*, 13 de abril, PDF p. 97, y 14 de abril, p. 2, PDF p. 104).** Confirman que la cifra mayor es radical en las seis. Dos errores más del CD: socialistas de la 19.ª, 2.709 contra 3.709, y de la 15.ª, 2.125 contra 2.115 (2.115 cierra con el total del diario). Con las 20 circunscripciones Capital suma UCR 61.550 y PS 52.892, contra 61.604 y 52.895 de la Wikipedia.
- **Capital, totales impresos.** El 12 de abril, las circunscripciones 1 a 14 más las 4 urnas de la 15.ª (radicales 380, socialistas 258) suman 42.887 y 36.920. El total impreso es 42.867 y 36.916.
- **Santa Fe:** el despacho de Garay repite las cifras de electores de San Javier. San Jerónimo da 1.132 demócratas para electores contra 1.606 para diputados, como en el impreso.
- **Tucumán, el despacho de las 8 p. m. del 7 de abril** dice «Burruyacú» pero es Cruz Alta (sus votos a diputado son los de Cruz Alta en Cantón). Las once filas suman UCR 24.900, demócratas 15.255 y PS 872, contra 25.023, 15.040 y 828 de la Wikipedia; no se ajustan.
- **Jujuy (actualizado 12-dic-2026):** en *La Prensa* 8-abr p. 6 col. 2 (parte superior omitida previamente) estaban las 2 urnas restantes de Humahuaca (`111 / 164`, sumando `316 / 511`), y en *La Prensa* 9-abr p. 11 el mismo despacho contenía por separado Rinconada (`94 / 198`), Santa Catalina (`44 / 486`) y Yavi (`266 / 394`). Quedan solo Capital y San Antonio en gris (cuyo acumulado previo en LP 7-abr suma `969 / 1.190`).
- **La Rioja:** entera desde las actas de la Junta Escrutadora del expediente 9-D-1916 (HCDN, en la Wayback Machine), mesa por mesa en `larioja_9D_mesas.csv` (página del PDF, colegio, mesa, circuito, electores y diputados por lista). La suma por colegio va como 18 filas de `laprensa_departamentos.csv` (`diario` = actas de la Junta). Cierra con el cómputo final del acta: 5.458, 6.740 y 23. Se incluyen las tres mesas anuladas y repetidas el 16 de abril. El 49-D (Jujuy) solo trae el diploma y los totales provinciales.
- **Fechas sin páginas electorales en Internet Archive:** 4, 5, 6, 13 y 14 de abril de 1916. Internet Archive tiene un solo escaneo por día. *La Vanguardia* de esos días trae sobre todo totales provinciales acumulados y algunos departamentos sueltos (Mendoza Capital el 5, Desamparados el 6).

## Para seguir

Tras integrar también el 41-P de Salta el 13-dic-2026, quedan **13 polígonos en gris** sin cifra de electores y **25 de Santiago del Estero** con el total provincial.
- **Santiago del Estero (25).** Todos salvo Capital, que lleva el parcial de 23 mesas urbanas.
- **San Juan (7):** 25 de Mayo, 9 de Julio, Albardón, Angaco Norte, Angaco Sud, Ullum y Valle Fértil (Calingasta y Jáchal [13/17 mesas, `LP 8-abr p. 6`] quedan incorporados como derivados provisionales).
- **San Luis (4).** Ayacucho, Chacabuco, Junín y Libertador General San Martín. Pringles y General Pedernera llevan datos parciales.
- **Córdoba (2):** Cruz del Eje (solo publicó diputados en *La Nación* 7-abr y *La Prensa* 7-abr) y Río Seco (solo diputados en *La Nación* y *La Prensa* 8-abr, 271/205 sin línea de electores).

Las fuentes CRL agotadas y los lotes verificados se documentan en `transcripciones/1916presi/parciales_crl/verificacion_crl.md` y `mapas/mapa1916/SESION_2026-12-08.md` (recortes en `_local/crl1916/`). Por pedido del usuario (13-dic-2026), `UMBRAL_SUSTITUTO = None` en `datos_1916p.py` mantiene los 13 faltantes en gris y `SOLID = {'Santiago del Estero'}` en `atlas_datos_1916p.py` aplica el total provincial salvo en Capital, que lleva el parcial urbano.

## Expedientes de la Cámara de Diputados (revisados el 8-dic-2026)

Los que cita la Wikipedia para las legislativas de 1916, bajados de la Wayback Machine a `_local/exp1916/` (fuera de git):

- **Mendoza, 31-P-1916 (102 pp.)**: acta de la Junta mesa por mesa, a máquina y en letras, con diputados y electores por lista. Usado: el resumen por departamento (PDF pp. 91-95) da los 16 polígonos y reemplaza a la prensa. Los votos por mesa (pp. 5-90) siguen sin transcribir.
- **La Rioja, 9-D**: ya usado (`larioja_9D_mesas.csv`).
- **Salta, 58-D**: ya usado en `mapa1916dip` (planilla por colegio).
- Solo totales de la provincia o diploma, no sirven por departamento: Catamarca 11-D (28 pp., suma por candidato), Córdoba 36-D, Entre Ríos 55-D, San Luis 27-D, Santa Fe 43-D, Jujuy 49-D, San Juan 53-D y Santiago del Estero 7-D. El 247-D es la elección complementaria de Santa Fe de septiembre de 1916, no la de abril.
- Sin revisar: Capital 4-D (Capital ya está completa). Buenos Aires 19-D no está en la Wayback Machine. Corrientes y Tucumán no tienen expediente citado.
