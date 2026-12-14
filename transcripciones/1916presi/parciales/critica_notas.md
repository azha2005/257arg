# Búsqueda en *Diario Crítica* (abril de 1916, Internet Archive)

Revisión completa de los **29 números** de *Diario Crítica* disponibles en Internet Archive para abril de 1916 (`BNA_S001181802_19160401N00915` a `BNA_S001181802_19160430N00943`; no hay edición del viernes santo 21 de abril).

## Conclusión

**0 filas nuevas** para los 127 polígonos faltantes (y 0 resoluciones de reservas de `laprensa_departamentos.csv`). `transcripciones/1916presi/parciales/critica.csv` queda con solo la cabecera de 20 columnas.

*Crítica* concentra su cobertura numérica del escrutinio en la **Capital Federal** (solo acumulados por tanda o totales, nunca por circunscripción) y la **Provincia de Buenos Aires** (totales provinciales acumulados y algunos partidos parciales el 4, 5 y 6 de abril y Vedia el 11 de abril, distrito que ya está cubierto 108/108 desde *La Vanguardia* del 21-abr-1922). Para las **10 provincias con huecos** solo publica totales provinciales parciales sin departamento (Catamarca el 3 y 4 de abril) o comentarios políticos sin cifras departamentales.

## Metodología

1. Se descargaron los metadatos y `_djvu.txt` completos de los 29 ejemplares en `_local/critica1916/meta/` y `_local/critica1916/txt/`.
2. Se indexaron en el OCR todos los bloques electorales (`_local/critica1916/indice_ocr.txt`, `bloques_ocr.txt`), los nombres de las 10 provincias y los 127 departamentos faltantes (`depts_ocr.txt`), encabezados en mayúsculas en las primeras páginas y agrupamientos numéricos (`clusters_num.txt`, `tablas_ocr.txt`) a lo largo de las ~8-10 páginas de cada ejemplar.
3. Para no depender del OCR en tablas o columnas de las páginas informativas, se descargaron imágenes a resolución nativa (`2720x4037` vía `iiif.archive.org`) en `_local/critica1916/img/` y se leyeron **a ojo** con `read_file`:
   - **3 al 16 de abril**: p. 1 y p. 3 completas de todos los números (`BNA_S001181802_19160403N00917` a `19160416N00930`), más p. 2 de 4, 5 y 6 de abril.
   - **17 al 24 de abril** (elecciones complementarias del 16 de abril): p. 1 de `0417`, `0418`, `0419`, `0420`, `0422` y `0424`, más p. 3 de `0419`, `0420`, `0422` y p. 8 de `0418`.
   - **Recortes nativos** específicos: `crop_19160403_p01_catamarca_sj.png`, `crop_19160404_p01_catamarca_mza.png`, `crop_19160406_p01_col5.png`.

## Inventario de menciones relevantes (leídas a ojo)

| Fecha | Ítem IA | Págs. vistas | Qué trae sobre electores/provincias | Por qué no entra al CSV |
|---|---|---|---|---|
| 1 y 2 abr | `0401N00915`, `0402N00916` | OCR | Previas al comicio, denuncias en San Luis (Buena Esperanza, Candelaria) y Corrientes, avisos oficiales de convocatoria | Sin cifras de escrutinio |
| 3 abr | `0403N00917` | p. 1, p. 3, recorte `crop_19160403_p01_catamarca_sj.png` | «CATAMARCA Y SAN JUAN — En Catamarca triunfan los Conservadores»: Conservadores **1359** (OCR decía 1350), Radicales **832**, Socialistas **32**; San Juan: «en las mesas 1, 2, 3, 4 y 5, llevan los radicales una pequeña ventaja» | Cifra parcial provincial de Catamarca sin departamento ni distinción diputados/electores; San Juan solo cualitativo |
| 4 abr | `0404N00918` | p. 1, p. 2, p. 3, recorte `crop_19160404_p01_catamarca_mza.png` | «CATAMARCA 4 p. m. (Escrutinio parcial)»: Conservadores **393**, Radicales **116**, Varios **12**; «MENDOZA 4 p. m.»: Radicales **5522**, Interventor **3661**, Socialistas **637**; además Capital (1.ª urna) y Buenos Aires (La Plata, Almirante Brown 3 mesas) | Catamarca es parcial sin departamento; Mendoza es parcial provincial (ya completa 16/16 por exp. 31-P); BA ya completa |
| 5 abr | `0405N00919` | p. 1, p. 2, p. 3 | Capital (totales) y Buenos Aires por partido (Azul, Ayacucho, Bahía Blanca 13 mesas, Almirante Brown, Avellaneda, Alberti) | Solo Capital acumulada y Buenos Aires (ya completa 108/108) |
| 6 abr | `0406N00920` | p. 1, p. 2, p. 3, recorte `crop_19160406_p01_col5.png` | Capital (totales por sección 1-4) y Buenos Aires por partido (Bahía Blanca, Baradero, Adolfo Alsina, Bartolomé Mitre, Bragado, Bolívar, Campana, Cañuelas, Casares 3 mesas, y «TALLERES» [errata por parcial/totales, 7016/8590/984]) | Solo Capital y Buenos Aires (ya completa) |
| 7–10 abr | `0407N00921`–`0410N00924` | p. 1 y p. 3 de cada día | Solo acumulados de Capital Federal y totales acumulados provinciales de Buenos Aires | Sin datos departamentales del interior |
| 11 abr | `0411N00925` | p. 1, p. 3 | En p. 1 col. 5 («El acto eleccionario en todo el país»): sueltos breves cualitativos sin cifras sobre Santa Fe, San Luis, Corrientes, Salta y Córdoba. En p. 3 col. 4: Vedia (BA, 339 sufragantes, 250 conservadores) | Sin cifras de las 10 provincias; Vedia es Buenos Aires (Leandro N. Alem, sin polígono 1914) |
| 12–13 abr | `0412N00926`, `0413N00927` | p. 1 y p. 3 de cada día | Capital Federal acumulada, actas de la Junta Electoral de Capital, totales provinciales de Buenos Aires (`89.293 / 77.932 / 5.868`), notas sobre los 19 electores disidentes de Santa Fe | Sin cifras departamentales |
| 14 abr | `0414N00928` | p. 1, p. 3 | En p. 3 col. 1-2 («Terminación del escrutinio en toda la república»): notas cualitativas sobre Corrientes, Santiago del Estero, Santa Fe y totales finales de Buenos Aires (`89.447 / 84.118 / 7.121` electores) | Sin cifras departamentales del interior |
| 15–16 abr | `0415N00929`, `0416N00930` | p. 1 y p. 3 de cada día | Editorializaciones antirradicales («Los hijos de Juan Machain»), sin cuadros | Sin cifras |
| 17–24 abr | `0417N00931`–`0424N00937` | p. 1 (17, 18, 19, 20, 22, 24), p. 3 (19, 20, 22), p. 8 (18) | Comentarios sobre complementarias del 16 de abril en Santiago del Estero (menciona derrota radical del 2 de abril por 37 votos, sin deptos.), Corrientes y Santa Fe (Guillermina, Vera, El Toba, Villa Ana, Florencia, Las Toscas — denuncias de fraude sin cifras) | Sin cifras departamentales |
| 25–30 abr | `0425N00938`–`0430N00943` | OCR + titulares p. 1 | Polémica sobre los 19 electores disidentes de Santa Fe, intervención a Corrientes y Banco de la Nación | Sin tablas ni cifras departamentales |
