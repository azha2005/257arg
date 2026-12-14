# Cambios propuestos al artículo «Elecciones presidenciales de Argentina de 1916»

Artículo: https://es.wikipedia.org/wiki/Elecciones_presidenciales_de_Argentina_de_1916 (texto leído el 2026-12-14; copia local en `_local/w1916presi_actual.txt`). **Hacerlos después de subir** las boletas, los logos y los mapas: si un archivo no existe en Commons, el enlace sale en rojo. Los edita el usuario; desde el proyecto no se toca la Wikipedia.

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
