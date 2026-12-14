# Subir 1916 a Commons y a la Wikipedia, en orden

Estado al 14-dic-2026: nada subido todavía. Cuenta de Commons: `ItsAHardLife`. El procedimiento de cada subida (formulario clásico, qué pegar, qué revisar) está en [`INSTRUCCIONES_GENERICAS.md`](INSTRUCCIONES_GENERICAS.md); acá va el orden y lo propio de 1916.

El orden importa: las descripciones de los mapas citan los logos y las boletas por su nombre en Commons, y los artículos usan todo. Si un paso falla, no seguir con el siguiente.

## 0. Antes de empezar

- **Todo está generado y chequeado** (14 de 14 SVG del presidencial y 8 de 8 de diputados dan `ok`). Solo si se cambia algo, regenerar en este orden (unos 10 minutos; las boletas van al final porque leen los nombres de los mapas):
  ```
  python commons/paquete.py 1916p
  python commons/paquete.py 1916
  python commons/boletas_1916.py
  python commons/chequeo.py 1916p
  python commons/chequeo.py 1916
  ```
- **Categoría que falta:** «1919 elections in Argentina» no existe en Commons y la usa el logo del PD. O se crea antes, con el mismo contenido que la de 1920 (página `Category:1919 elections in Argentina` con el texto `{{Elections in Argentina by year|19|19}}`) o se borra esa línea del `.txt` del logo antes de subirlo.
- **Licencias:** en el desplegable de licencia elegir siempre «Ninguna seleccionada». Las boletas y los logos traen en su `.txt` `{{PD-AR-Anonymous}}` y `{{PD-US-expired}}`; los mapas, `{{self|cc-by-4.0}}` y `{{Cc-by-2.5-ar}}`. Si la página del archivo muestra GFDL o una licencia duplicada, editarla y dejar solo las del `.txt`.

## 1. Logos (carpeta `commons/1916p/boletas_y_logos/subir/`)

1. `Bandera de la Concentración Cívica de San Juan (boleta de 1916).svg`
2. `Bandera de la Concentración Cívica de San Juan (boleta de 1916, en color).svg`
3. `Logo del Partido Demócrata de Córdoba (boleta de 1919).svg`

Mirar que la miniatura del SVG se vea completa: la bandera en color, con las ondas transparentes, y el «P. D.» negro.

## 2. Boletas (la misma carpeta)

1. `Boleta elecciones argentinas de 1916 - Diputado La Rioja - José María Jaramillo.png`
2. `Boleta elecciones argentinas de 1916 - Diputado La Rioja - Pelagio B. Luna.png`
3. `Boleta elecciones argentinas de 1916 - Presidente y diputados Jujuy - Partido Provincial.png`
4. `Boleta elecciones argentinas de 1916 - Presidente y diputados San Juan - Concentración Cívica (dorso).png`
5. `Boleta elecciones argentinas de 1916 - Presidente y diputados San Juan - Concentración Cívica.png`
6. `Boleta elecciones argentinas de 1916 - Presidente y diputados San Juan - PS.png`
7. `Boleta elecciones argentinas de 1916 - Presidente y diputados San Juan - UCR (fragmento).png`
8. `Boleta elecciones argentinas de 1916 - Presidente y diputados San Juan - UCR (fragmento, dorso).png`

Son PNG de los expedientes de la Cámara de Diputados, con la fuente y la página en la descripción. Detalle en [`1916p/boletas_y_logos/LEEME_SUBIDA.md`](1916p/boletas_y_logos/LEEME_SUBIDA.md).

## 3. Mapas presidenciales (carpeta `commons/1916p/subir/`)

Primero los «solo mapa», después «con leyenda» y al final los PNG; el de Resultados antes que los demás.

1. `Elecciones presidenciales de Argentina de 1916 - Resultados por departamento (solo mapa).svg`
2. `Elecciones presidenciales de Argentina de 1916 - Resultados por departamento (con leyenda).svg`
3. `Elecciones presidenciales de Argentina de 1916 - Resultados por departamento tw.png`
4. `Elecciones presidenciales de Argentina de 1916 - Resultados por departamento.png`
5. `Elecciones presidenciales de Argentina de 1916 - Participacion por departamento (solo mapa).svg`
6. `Elecciones presidenciales de Argentina de 1916 - Voto a Angel D. Rojas por departamento (solo mapa).svg`
7. `Elecciones presidenciales de Argentina de 1916 - Voto a Hipolito Yrigoyen por departamento (solo mapa).svg`
8. `Elecciones presidenciales de Argentina de 1916 - Voto a Juan B. Justo por departamento (solo mapa).svg`
9. `Elecciones presidenciales de Argentina de 1916 - Voto a Lisandro de la Torre por departamento (solo mapa).svg`
10. `Elecciones presidenciales de Argentina de 1916 - Voto a UCR Disidente por departamento (solo mapa).svg`
11. `Elecciones presidenciales de Argentina de 1916 - Participacion por departamento (con leyenda).svg`
12. `Elecciones presidenciales de Argentina de 1916 - Voto a Angel D. Rojas por departamento (con leyenda).svg`
13. `Elecciones presidenciales de Argentina de 1916 - Voto a Hipolito Yrigoyen por departamento (con leyenda).svg`
14. `Elecciones presidenciales de Argentina de 1916 - Voto a Juan B. Justo por departamento (con leyenda).svg`
15. `Elecciones presidenciales de Argentina de 1916 - Voto a Lisandro de la Torre por departamento (con leyenda).svg`
16. `Elecciones presidenciales de Argentina de 1916 - Voto a UCR Disidente por departamento (con leyenda).svg`
17. `Elecciones presidenciales de Argentina de 1916 - Participacion por departamento.png`
18. `Elecciones presidenciales de Argentina de 1916 - Voto a Angel D. Rojas por departamento.png`
19. `Elecciones presidenciales de Argentina de 1916 - Voto a Hipolito Yrigoyen por departamento.png`
20. `Elecciones presidenciales de Argentina de 1916 - Voto a Juan B. Justo por departamento.png`
21. `Elecciones presidenciales de Argentina de 1916 - Voto a Lisandro de la Torre por departamento.png`
22. `Elecciones presidenciales de Argentina de 1916 - Voto a UCR Disidente por departamento.png`

Avisos propios en [`1916p/LEEME_SUBIDA.md`](1916p/LEEME_SUBIDA.md): seis departamentos estimados (rayados), San Juan en gris oscuro y la Capital corregida.

## 4. Mapas de diputados (carpeta `commons/1916/subir/`)

1. `Elecciones legislativas de Argentina de 1916 - Resultados por departamento (solo mapa).svg`
2. `Elecciones legislativas de Argentina de 1916 - Resultados por departamento (con leyenda).svg`
3. `Elecciones legislativas de Argentina de 1916 - Resultados por departamento.png`
4. `Elecciones legislativas de Argentina de 1916 - Participacion por departamento (solo mapa).svg`
5. `Elecciones legislativas de Argentina de 1916 - Voto a Concentracion Conservadora por departamento (solo mapa).svg`
6. `Elecciones legislativas de Argentina de 1916 - Voto a UCR (Comite Nacional) por departamento (solo mapa).svg`
7. `Elecciones legislativas de Argentina de 1916 - Participacion por departamento (con leyenda).svg`
8. `Elecciones legislativas de Argentina de 1916 - Voto a Concentracion Conservadora por departamento (con leyenda).svg`
9. `Elecciones legislativas de Argentina de 1916 - Voto a UCR (Comite Nacional) por departamento (con leyenda).svg`
10. `Elecciones legislativas de Argentina de 1916 - Participacion por departamento.png`
11. `Elecciones legislativas de Argentina de 1916 - Voto a Concentracion Conservadora por departamento.png`
12. `Elecciones legislativas de Argentina de 1916 - Voto a UCR (Comite Nacional) por departamento.png`

Los nombres van sin tildes («Participacion», «Concentracion», «Comite»), como se armó el paquete en octubre. Avisos en [`1916/LEEME_SUBIDA.md`](1916/LEEME_SUBIDA.md).

## 5. Comprobar

```
python commons/verificar_commons.py 1916p
python commons/verificar_commons.py 1916
```
Tiene que decir `IGUAL` en todo. Las boletas y los logos no entran en ese control: abrirlos a mano.

## 6. Artículo presidencial

«Elecciones presidenciales de Argentina de 1916». Los cambios y el porqué están en [`1916p/boletas_y_logos/ARTICULO_1916.md`](1916p/boletas_y_logos/ARTICULO_1916.md): logos de los cuadros, el mapa por departamento reemplaza al de la ficha (decisión del 14-dic-2026), mapas por candidato, boletas y la corrección de la Capital (De la Torre 121.691, 17,18 %).

1. Ver el historial: si la última revisión sigue siendo la 176409558, editar el código fuente y pegar entero [`articulo_1916_corregido.wiki`](1916p/boletas_y_logos/articulo_1916_corregido.wiki). Si cambió, aplicar a mano [`articulo_1916.diff`](1916p/boletas_y_logos/articulo_1916.diff).
2. «Mostrar previsualización»: que se vean los logos, el mapa de la ficha, la galería y la nota de la Capital con la referencia al acta.
3. Resumen de edición: el sugerido al final del punto 5 de `ARTICULO_1916.md`. Como cambia cifras del cuadro, conviene dejar además una nota en la discusión del artículo con el enlace al acta (https://apym.hcdn.gob.ar/uploads/expedientes/pdf/21-p-1916.pdf#page=6).

## 7. Artículo de las legislativas

«Elecciones legislativas de Argentina de 1916». Ver [`1916/ARTICULO_LEGISLATIVAS_1916.md`](1916/ARTICULO_LEGISLATIVAS_1916.md): logos de la ficha, sección «Resultados por departamento» y sección «Boletas»; las cifras no cambian.

1. Si la última revisión sigue siendo la 173883957, pegar entero [`articulo_legislativas_1916_corregido.wiki`](1916/articulo_legislativas_1916_corregido.wiki); si no, aplicar [`articulo_legislativas_1916.diff`](1916/articulo_legislativas_1916.diff).
2. Previsualizar y guardar con el resumen sugerido en `ARTICULO_LEGISLATIVAS_1916.md`.

## Si algo sale mal

- **Miniatura rota en Commons:** mandar una captura; no subir el resto de esa carpeta hasta resolverlo.
- **Alguien revierte el artículo:** discutirlo en la página de discusión, sin volver a poner el mismo cambio. Lo más discutible es el «P. D.» de 1919 (posterior a la elección) y los seis departamentos estimados del presidencial.
- **Un nombre ya existe en Commons:** no pisarlo; avisar.
