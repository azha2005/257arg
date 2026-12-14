# Paquete 1916p para Commons — Elecciones presidenciales de Argentina de 1916

Estado al 2026-12-14. Todo **sin subir**. Instrucciones del procedimiento: [`../INSTRUCCIONES_GENERICAS.md`](../INSTRUCCIONES_GENERICAS.md). Usuario de Commons: `ItsAHardLife`.

## Qué hay en `subir/`
Por cada modo del atlas, tres versiones (cada archivo con su wikitext `<archivo>.txt`): `(solo mapa).svg` (sin texto ni leyenda, como el mapa por departamento de 2019 de es.wikipedia; cada unidad con `<title>`), `(con leyenda).svg` (el cartel completo, texto a trazados) y `.png` (el cartel del atlas, transparente).

**Prioridad:** subir primero `gan` «solo mapa» y comprobar la miniatura; después el resto de los modos. 

| Modo | Versión | Estado |
|---|---|---|
| Resultados por departamento | solo mapa | Para subir |
| Resultados por departamento | con leyenda | Para subir |
| Resultados por departamento | png | Para subir |
| Voto a Hipolito Yrigoyen por departamento | solo mapa | Para subir |
| Voto a Hipolito Yrigoyen por departamento | con leyenda | Para subir |
| Voto a Hipolito Yrigoyen por departamento | png | Para subir |
| Voto a Angel D. Rojas por departamento | solo mapa | Para subir |
| Voto a Angel D. Rojas por departamento | con leyenda | Para subir |
| Voto a Angel D. Rojas por departamento | png | Para subir |
| Voto a Lisandro de la Torre por departamento | solo mapa | Para subir |
| Voto a Lisandro de la Torre por departamento | con leyenda | Para subir |
| Voto a Lisandro de la Torre por departamento | png | Para subir |
| Voto a Juan B. Justo por departamento | solo mapa | Para subir |
| Voto a Juan B. Justo por departamento | con leyenda | Para subir |
| Voto a Juan B. Justo por departamento | png | Para subir |
| Voto a UCR Disidente por departamento | solo mapa | Para subir |
| Voto a UCR Disidente por departamento | con leyenda | Para subir |
| Voto a UCR Disidente por departamento | png | Para subir |
| Participacion por departamento | solo mapa | Para subir |
| Participacion por departamento | con leyenda | Para subir |
| Participacion por departamento | png | Para subir |

## Antes de subir
- Sin impedimentos conocidos más allá de los avisos de abajo.

## Avisos de este atlas
- **Incluye estimaciones propias** (seis departamentos rayados, decisión del usuario del 14-dic-2026). Commons las admite si la descripción lo dice (lo dice), pero en es.wikipedia alguien puede objetarlas como investigación original. Si eso pasa, se puede regenerar el atlas sin `integrar.py` y quedan en gris. Solo San Martín (demócrata) se sostiene en todas las combinaciones probadas; **Chacabuco** (557 a 549, solo el tramo posterior a Renca), **Junín** y **Ayacucho** pueden cambiar de ganador con la tolerancia de ±5 puntos, y en Córdoba solo se representa el signo.
- Cobertura: 321 de 359 departamentos con votos de electores de época (uno es Capital de Santiago del Estero, cuyo parcial queda en la ficha); los 26 santiagueños se pintan con el total provincial; 6 rayados; 7 de San Juan en gris oscuro; 85 territorios nacionales y Los Andes en gris claro.
- Varias unidades son escrutinios parciales o derivados por resta de acumulados (Coronel Pringles, General Pedernera, Jáchal 13/17 mesas, Calingasta, Belgrano, General Obligado) y algunos dígitos tapados por el pliegue se leyeron por coherencia con los diputados del mismo despacho. Las fichas del atlas lo dicen; el «solo mapa» lo lleva en el <title> de cada unidad.
- En La Rioja el acta (5.458 / 6.740 / 23) no coincide con la tabla provincial de la Wikipedia (5.451 / 6.656 / 128): el mapa usa el acta. San Blas de los Sauces empata 358 a 358 (rayado UCR/CON).
- La torta y las barras son la tabla del artículo **corregida en la Capital** (De la Torre 121.691 en lugar de 135.308; ver `boletas_y_logos/ARTICULO_1916.md`, punto 5); la suma territorial puede diferir. Detalle y controles en `mapas/mapa1916/LEEME_1916.md`.
- El artículo usa hoy `1916 Argentine presidential election.png` (por provincia). Decisión del usuario (14-dic-2026): este mapa lo reemplaza en la ficha y el de provincias pasa a «Resultados por distrito».
- **Subir antes** las boletas y los logos de [`boletas_y_logos/`](boletas_y_logos/LEEME_SUBIDA.md) (`python commons/boletas_1916.py`): las versiones con leyenda enlazan los logos por su nombre en Commons. Los cambios propuestos al artículo (logos de los cuadros de candidaturas, mapa de la ficha, mapas por candidato y galería de boletas) están en [`boletas_y_logos/ARTICULO_1916.md`](boletas_y_logos/ARTICULO_1916.md).

## Fuentes y licencia
- **Votos:** Capital Federal: ''La Prensa'', 12/4/1916, p. 11 (circunscripciones 1 a 14), y ''La Vanguardia'', 13 y 14/4/1916, p. 2 (15 a 20). Buenos Aires: cuadro retrospectivo de ''La Vanguardia'', 21/4/1922, p. 4. Actas de la Junta Escrutadora Nacional en los expedientes de la Cámara de Diputados (apym.hcdn.gob.ar y copias en la Wayback Machine): Mendoza (31-P-1916), La Rioja (9-D-1916) y Salta (41-P-1916; 38 colegios agrupados en 21 departamentos, agrupación provisional). Tucumán, Santa Fe, Corrientes, Entre Ríos, Catamarca, Jujuy, Córdoba (23 de 25), San Juan (13 de 20) y San Luis (4 de 8, algunos por resta de acumulados): despachos de la Junta Escrutadora en ''La Prensa'', ''La Nación'', ''La Época'', ''La Vanguardia'', ''Santa Fe'' y ''La Reacción'' (Rosario), abril de 1916, leídos a mano de las imágenes. Estimaciones (rayado): San Luis, cuatro departamentos simulados sobre los partes del 9 al 11 de abril y el acta 47-D-1916, con la variación entre localidades calibrada con las actas de diputados; Córdoba, Cruz del Eje y Río Seco, solo el signo de la ventaja por resta de acumulados. Santiago del Estero y resultado nacional: tabla del artículo de la Wikipedia en español, corregida en la Capital con el acta de proclamación de la Junta Escrutadora (expediente 21-P-1916, pp. 6-7): el PDP no presentó lista de electores (los 13.617 votos de la tabla son de Carlos Ibarguren, candidato a diputado) y el Partido Socialista Argentino tuvo 760.
- **Geometría:** Departamentos de 1914 (censo de 1914). Rodríguez, G. M. (2022), CONICET, hdl:11336/149867, **CC BY 2.5 Argentina**. Los mapas sin emblemas llevan `{{self|cc-by-4.0}}` + `{{Cc-by-2.5-ar}}`. Ver las instrucciones genéricas.
- **Logos** (solo «con leyenda» y PNG): Flag of Radical Civic Union.svg, Emblema del Partido Socialista Argentino.svg. El detalle de cada licencia está en `logos/LICENCIAS.md`.
- **Fecha de la elección:** 2 de abril de 1916 (cotejada con el artículo).
- **Categorías de Commons que no existen y se omitieron:** 1916 election maps.

## Discusión del artículo
Texto sugerido para la página de discusión de «Elecciones presidenciales de Argentina de 1916» en es.wikipedia (editarlo a gusto, y avisar al autor del mapa vigente):
```
== Propuesta: mapa de resultados por departamento ==
Hola. Subí a Commons mapas de esta elección por departamento (división departamental de 1914): [[:commons:File:Elecciones presidenciales de Argentina de 1916 - Resultados por departamento (solo mapa).svg|ganador por departamento]], más las versiones con el voto de cada bloque y la participación.

Las cifras salen de las fuentes citadas en la descripción de cada archivo y los bloques siguen la tabla de este artículo. La geometría es la base cartográfica de Rodríguez (CONICET, CC BY 2.5 AR).

Propongo sumarlo en la sección de resultados, sin reemplazar los mapas que ya están. ¿Les parece bien? ~~~~
```
