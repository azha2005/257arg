# Cambios propuestos al artículo «Elecciones presidenciales de Argentina de 1916»

Artículo: https://es.wikipedia.org/wiki/Elecciones_presidenciales_de_Argentina_de_1916 (texto leído el 2026-12-14; copia local en `_local/w1916presi_actual.txt`). **Hacerlos después de subir** las boletas, los logos y los mapas: si un archivo no existe en Commons, el enlace sale en rojo. Los edita el usuario; desde el proyecto no se toca la Wikipedia.

**Atajo:** [`articulo_1916_corregido.wiki`](articulo_1916_corregido.wiki) es el artículo entero con los cinco cambios, armado sobre la revisión 176409558 (la vigente el 2026-12-14). Si nadie editó el artículo desde entonces, se puede pegar entero; si no, aplicar a mano lo de [`articulo_1916.diff`](articulo_1916.diff). Se regenera con `python commons/boletas_1916.py`.

## 1. Logos en los cuadros de «Candidaturas»

**Unión Cívica Radical.** El cuadro usa el escudo, que es de 1931. En 1916 el emblema era la bandera bicolor (ya está en Commons). Reemplazar

```
[[Archivo:Escudo de la UCR.svg|90px|centro|link=Unión Cívica Radical]]
```
por
```
[[Archivo:Flag of Radical Civic Union.svg|90px|centro|link=Unión Cívica Radical]]
```

**Concentración Conservadora.** Hoy no tiene imagen. Agregar una fila arriba del título, justo después de la primera línea `|-` del cuadro:
```
| colspan="2" style="background:white;" |[[Archivo:Bandera de la Concentración Cívica de San Juan (boleta de 1916, en color).svg|80px|centro|link=Concentración Nacional]]
|-
```

**Partido Demócrata Progresista.** Reemplazar
```
[[Archivo:Escudo_del_PDP.svg|105px|link=Partido Demócrata Progresista]]
```
por
```
[[Archivo:Logo del Partido Demócrata de Córdoba (boleta de 1919).svg|90px|link=Partido Demócrata Progresista]]
```
Reserva: es el «P. D.» del Partido Demócrata de Córdoba, aliado de De la Torre, en una boleta de 1919. Si alguien lo objeta por ser posterior o de otro partido, volver al escudo del PDP.

Resumen de edición sugerido: «Emblemas de época: bandera radical bicolor (el escudo es de 1931) y emblemas tomados de boletas conservadas en los expedientes de la Cámara de Diputados».

## 2. Mapa de la ficha: reemplazarlo por el de departamentos

En la ficha, reemplazar
```
| mapa = File:1916 Argentine presidential election.png
| mapa_tamaño = 200px
| mapa_título = Mapa del resultado de la elección
```
por
```
| mapa = File:Elecciones presidenciales de Argentina de 1916 - Resultados por departamento (solo mapa).svg
| mapa_tamaño = 250px
| mapa_título = Resultado por departamento: voto a las listas de electores. Gris: territorios nacionales y departamentos sin cifra; rayado: estimación.
```

El mapa por provincia que se saca no se pierde: pasa al comienzo de «Resultados por distrito», arriba de la tabla:
```
[[Archivo:1916 Argentine presidential election.png|miniaturadeimagen|Resultado por provincia.]]
```

Resumen de edición sugerido: «Mapa de la ficha por departamento (actas de las juntas escrutadoras y prensa de abril de 1916); el mapa por provincia pasa a Resultados por distrito».

## 3. Mapas por departamento de cada candidato

Nueva subsección al final de «Resultados», antes de `==Resultados del Colegio Electoral==`, con la versión con leyenda y los demás modos:

```
=== Resultados por departamento ===
[[Archivo:Elecciones presidenciales de Argentina de 1916 - Resultados por departamento (con leyenda).svg|miniaturadeimagen|centro|550px|Voto a las listas de electores por departamento (división departamental de 1914). Gris claro: territorios nacionales, que no votaban; gris oscuro: sin cifra de electores en las fuentes consultadas; rayado: estimación a partir de los partes de la prensa (San Luis) o solo el signo de la ventaja (Córdoba). Santiago del Estero se pinta con su total provincial. Fuentes: actas de las juntas escrutadoras en los expedientes de la Cámara de Diputados y despachos de ''La Prensa'', ''La Vanguardia'' y otros diarios de abril de 1916.]]
<gallery mode="packed" heights=220>
Elecciones presidenciales de Argentina de 1916 - Participacion por departamento (solo mapa).svg|Participación
Elecciones presidenciales de Argentina de 1916 - Voto a Angel D. Rojas por departamento (solo mapa).svg|Voto a Ángel D. Rojas
Elecciones presidenciales de Argentina de 1916 - Voto a Hipolito Yrigoyen por departamento (solo mapa).svg|Voto a Hipólito Yrigoyen
Elecciones presidenciales de Argentina de 1916 - Voto a Juan B. Justo por departamento (solo mapa).svg|Voto a Juan B. Justo
Elecciones presidenciales de Argentina de 1916 - Voto a Lisandro de la Torre por departamento (solo mapa).svg|Voto a Lisandro de la Torre
Elecciones presidenciales de Argentina de 1916 - Voto a UCR Disidente por departamento (solo mapa).svg|Voto a UCR Disidente
</gallery>
```

Reserva: seis departamentos son estimaciones propias (rayados) y lo dicen las páginas de Commons. Si se objetan como fuente primaria o investigación original, el atlas se puede rehacer sin ellas (ver `../LEEME_SUBIDA.md`).

## 4. Boletas

En «Galería», después de la galería existente:

```
=== Boletas ===
Boletas agregadas a las actas de las juntas escrutadoras, conservadas en los expedientes de la [[Cámara de Diputados de la Nación Argentina|Cámara de Diputados]].
<gallery mode="packed" heights=200>
Boleta elecciones argentinas de 1916 - Presidente y diputados San Juan - PS.png|Boleta del Partido Socialista en San Juan (electores y diputados), retirada en la mesa 5 de la Capital.
Boleta elecciones argentinas de 1916 - Presidente y diputados San Juan - UCR (fragmento).png|Fragmento de boleta radical de San Juan, computado como voto en blanco.
Boleta elecciones argentinas de 1916 - Presidente y diputados San Juan - Concentración Cívica.png|Boleta de la Concentración Cívica de San Juan, de la mesa 2 de Rivadavia.
Boleta elecciones argentinas de 1916 - Presidente y diputados San Juan - Concentración Cívica (dorso).png|Su dorso: «voto por Partido Radical». La Junta la computó como voto en blanco.
Boleta elecciones argentinas de 1916 - Presidente y diputados Jujuy - Partido Provincial.png|Boleta del Partido Provincial de Jujuy, aliado de la Concentración Conservadora.
Boleta elecciones argentinas de 1916 - Diputado La Rioja - Pelagio B. Luna.png|Boleta para diputado por La Rioja (Pelagio B. Luna).
Boleta elecciones argentinas de 1916 - Diputado La Rioja - José María Jaramillo.png|Boleta para diputado por La Rioja (José María Jaramillo).
</gallery>
```

## 5. Corrección del resultado: el PDP no compitió por electores en la Capital

El acta de proclamación de la Junta Escrutadora de la Capital, del 15 de abril de 1916 (expediente [21-P-1916, pp. 6-7](https://apym.hcdn.gob.ar/uploads/expedientes/pdf/21-p-1916.pdf#page=6)), trae solo tres listas de electores: UCR (61.602 a 61.604), Partido Socialista (52.894 a 52.895) y Partido Socialista Argentino (760). Los 13.617 votos que la tabla le da al PDP en la Capital son los de Carlos Ibarguren en la lista de **diputados** de la misma acta. Lo confirma *La Nación* del 16 de abril de 1916, p. 11. La tabla también omite los 760 del Partido Socialista Argentino. Como los votantes de la Capital eran la suma de las listas (128.116 = 61.604 + 13.617 + 52.895), la tabla cerraba igual y nada avisaba del error.

| | Antes | Después |
|---|---:|---:|
| De la Torre (total) | 135.308 (18,76 %) | 121.691 (17,18 %) |
| Partido Demócrata Progresista | 115.604 (16,03 %) | 101.987 (14,40 %) |
| Partido Socialista Argentino | 347 (0,05 %) | 1.107 (0,16 %) |
| Yrigoyen | 47,25 % | 48,11 % |
| Rojas | 20,83 % | 21,21 % |
| Justo | 9,21 % | 9,37 % |
| UCR Disidente | 3,90 % | 3,97 % |
| Votos positivos | 721.215 | 708.358 |
| Votantes y participación | 747.471 (62,85 %) | 734.614 (61,77 %) |
| Capital: UCR / PS / otros | 48,08 / 41,29 / — % | 53,45 / 45,89 / 0,66 % |
| Capital: votantes | 128.116 (77,23 %) | 115.259 (69,48 %) |

Cambia en la ficha (`válidos`, `votantes`, `participación`, los porcentajes, `votos3`, `votos5`), en el texto de «Resultados» (62,85 % y 47,25 %), en la tabla nacional (con todos los porcentajes de las filas), en la fila de la Capital y en la fila «Total» de «Resultados por distrito». La nota que lo explica, con la referencia al acta, va en el total de De la Torre y en la celda de 760. Los electores no cambian: en la Capital el PDP salía tercero de todos modos. Los votantes de la Capital siguen el criterio de la tabla (suma de las listas, sin blancos).

Contexto, si se quiere agregar al texto del artículo: el PDP no presentó electores en la Capital porque, tercero, no iba a sacar ninguno con la lista incompleta. Indicó a sus votantes que votaran a los electores socialistas, con la esperanza de que el PS le ganara a la UCR los 30 electores de la mayoría y los votara a De la Torre en el colegio. El PS negó cualquier pacto en un manifiesto del 30 de marzo. Fuentes: *La Prensa*, 23-mar-1916 p. 11, 29-mar p. 12 y 31-mar p. 11. Detalle en `transcripciones/1916presi/capital_pdp_electores.md`.

Resumen de edición sugerido: «Capital: el PDP no presentó lista de electores; los 13.617 votos eran de Ibarguren (diputado). Se agregan los 760 del Partido Socialista Argentino. Fuente: acta de la Junta Escrutadora, expediente HCDN 21-P-1916».
