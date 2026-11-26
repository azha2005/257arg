# Post para X/Twitter: editor uninominal

Tres tuits. Largos medidos con el conteo de X (el enlace cuenta 23): 277, 243 y 165 caracteres.

---

**1/** (sin imagen: el enlace muestra la tarjeta con `portada.png`; si X guardó una tarjeta vieja, subir el número de `?v=`)

Armé un editor para que dibujen sus propios distritos uninominales, o sus propias provincias (¡armen su AMBA!): radio por radio, por circuito o por departamento, con la población del censo 2022 y los votos de 2023 y 2025 estimados por local de votación.
https://azha2005.github.io/editor257/?v=1

**2/** (imágenes: `img/post_editor_amba.png`, `img/post_editor_caba.png`)

Se puede elegir el reparto de bancas (la ley Bignone tal cual o actualizada al censo, sin piso, proporcional), la cantidad de distritos, unir provincias o recortar provincias nuevas, y exportar el mapa en SVG o PNG. También anda en el celular.

**3/** (imagen: `img/post_editor_provincias.png`)

Por ejemplo: un AMBA con CABA y los radios a menos de 25 km de su centro tendría 10,5 millones de habitantes y 45 bancas; el resto de la provincia, 10 millones y 43.

---

## Texto alternativo de las imágenes

- `portada.png`: «Mapa del AMBA dividido en distritos uninominales numerados, coloreados por el margen de la fuerza ganadora en Diputados 2025, junto al título Dibujá tus propios distritos uninominales.»
- `post_editor_amba.png`: «El editor abierto con CABA y Buenos Aires unidas en 88 distritos, coloreados por el margen en Diputados 2025: La Libertad Avanza 51 y Fuerza Patria 37.»
- `post_editor_caba.png`: «Exportación del editor: los 15 distritos de CABA, numerados y coloreados por el margen de La Libertad Avanza en Diputados 2025.»
- `post_editor_provincias.png`: «Modo Armá tu propio AMBA: CABA y los radios a menos de 25 km de su centro forman una provincia de 10.480.528 habitantes con 45 bancas; el resto de Buenos Aires queda con 10.023.832 y 43.»

Cifras verificadas en la página (versión nacional, `outputs/editor_uninominal_nacional`): plan de la base, reparto Bignone actualizado sin garantía, Cámara de 257, locales geolocalizados. Votos por local en las 24 jurisdicciones: 66.501 de 66.502 radios en Diputados 2025 (informe de la sesión que hizo la geolocalización nacional). Las imágenes salen de `EDITOR_257=outputs/editor_uninominal_nacional python analisis/uninominal/editor_local/portada.py`.
