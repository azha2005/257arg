# Boletas que sobreviven de 1916 (y una de 1917)

Revisión del 14 de diciembre de 2026, pedido del usuario: «quiero ver si sobreviven boletas viejas». Se miraron página por página, con hojas de miniaturas y ampliación de lo dudoso, los expedientes de 1916 de la Cámara de Diputados que ya estaban bajados: 30 en `_local/mas1916/apym/` (844 pp.) y 58-D, 875-P, 9-D, 49-D, 31-P, 11-D, 247-D, 43-D y 55-D (`_local/congreso1916/`, `_local/exp1916/`, `transcripciones/1916dip/expedientes_hcdn/`). Unas 1.300 páginas.

## Antecedente

Las cuatro boletas de Santa Fe 1912 que están en Commons (`Boleta elecciones argentinas de 1912 - Diputados Santa Fe - *.png`, subidas por Yilku1 el 16-sep-2022, `{{PD-text}}`) salen del [expediente 2-D-1912, p. 77](https://apym.hcdn.gob.ar/uploads/expedientes/pdf/2-d-1912.pdf#page=77). Las juntas pegaban a sus actas las boletas que discutían o anulaban, y esas actas llegaban a la Cámara con el diploma.

## Hallazgos

Todas en el **19-P-1916** (Juzgado Federal de San Juan, documentos del escrutinio, [PDF](https://apym.hcdn.gob.ar/uploads/expedientes/pdf/19-p-1916.pdf)), salvo la última. Recortes a 300 ppp en `_local/mas1916/boletas/` (locales, como los demás recortes de `fuentes/`).

| Página del PDF | Boleta | Por qué está en el expediente |
|---|---|---|
| [26](https://apym.hcdn.gob.ar/uploads/expedientes/pdf/19-p-1916.pdf#page=26) (27, dorso en blanco) | **Partido Socialista**, San Juan, «Elecciones del 2 de abril de 1916». Doble, con troquel: a la izquierda presidente Juan B. Justo, vice Nicolás Repetto y siete electores (Ramón Arce, Absalón Carrizo, Eduardo R. Gonzales, Juan B. Guardia, Salvador Yrustia, Luis Marchio, Ramiro Ramírez); a la derecha diputados Aldo Cantoni y Fernando Soldati. Emblema del PS y sello de la Junta Electoral de San Juan. | [Acta de la mesa 5 del colegio Capital, 2 de abril, p. 28](https://apym.hcdn.gob.ar/uploads/expedientes/pdf/19-p-1916.pdf#page=28): el presidente de mesa retiró las boletas del PS «por no reunir las condiciones» del decreto reglamentario del art. 41 de la ley 8871 y agregó una al acta, firmada por el suplente y los apoderados Saúl Perona y José D. Álvarez. |
| [38](https://apym.hcdn.gob.ar/uploads/expedientes/pdf/19-p-1916.pdf#page=38) (39, dorso) | **Partido Radical (UCR) de San Juan**, rota: estrella, «PARTIDO…», diputados Marcial [V. Quiroga] y Arturo [de la Rosa Ponte], electores Federico…, César Ga…, José W. Tasc…, Zorobabel Sánchez, Carlos P. Quin…, Raúl Barriga y Diógenes Perramón. Folio 112. | [Acta del 5 de abril, p. 42](https://apym.hcdn.gob.ar/uploads/expedientes/pdf/19-p-1916.pdf#page=42): la Junta Escrutadora la halló en un sobre de la mesa 1 de Trinidad como «fracción de boleta» y la computó como voto en blanco (Ruiz y Moyano; en disidencia Conforti). |
| [40](https://apym.hcdn.gob.ar/uploads/expedientes/pdf/19-p-1916.pdf#page=40) (41, dorso) | **Concentración Cívica**, entera: bandera, diputados Roberto Vidart y Horacio C. Videla, electores Saturnino S. Aráoz, Amador Izasa, José E. Delgado, Apolinar Flores, José P. Rodríguez, Cirilo Rojas y Juan Maurín. En el dorso, a mano: «voto por Partido Radical». Folio 114. | [Acta del 4 de abril, pp. 44-49](https://apym.hcdn.gob.ar/uploads/expedientes/pdf/19-p-1916.pdf#page=44): mesa 2 de Rivadavia. Ruiz quería contarla para Concentración; De la Rosa Ponte, candidato radical, pedía la nulidad; Moyano y Conforti la consideraron voto en blanco por el art. 62 de la ley 8871 («escritos varios cuyo orden no puede determinarse»), y así resolvió la Junta por mayoría. |
| [987-P, p. 11](https://apym.hcdn.gob.ar/uploads/expedientes/pdf/987-p-1916.pdf#page=11) | **Unión Cívica Radical de Córdoba**, dos boletas de diputado nacional: Dr. José Torres Altamira y Dr. Enrique Martínez. | No es de abril de 1916: el 987-P (carátula «Año 1916», entrada 2-mar-1917) es la protesta del Partido Demócrata por la elección de un diputado del 4 de febrero de 1917, que pide anular. |

En los demás expedientes no hay boletas: actas, diplomas, telegramas, padrones y recortes de diario (los papelitos pegados del 28-D de Santiago son recortes, no boletas).

## Otra copia: la boleta impresa en el diario

*La Vanguardia* del 1 de abril de 1916, p. 3, reprodujo las boletas oficiales del PS de Capital (presidencial y diputados) para recortar, «aprobada por la H. Junta» (transcripción en `transcripciones/1916dip/lavanguardia_abril1916/LV-Abril-1916-COMPLETO.md`, línea 724; PDF de cehti.org). Es el mismo diseño que la boleta sanjuanina del 19-P.

## Para Commons

Paquete armado en `commons/1916p/boletas_y_logos/` con `python commons/boletas_1916.py` (14-dic-2026, pedido del usuario): las ocho boletas de 1916 (San Juan PS, UCR con dorso y Concentración Cívica con dorso; Jujuy Partido Provincial; La Rioja Luna y Jaramillo) y los tres logos (bandera de Concentración en negro y en color, «P. D.» de 1919), cada uno con su wikitext. Licencia `{{PD-AR-Anonymous}}` + `{{PD-US-expired}}`: `{{PD-text}}`, como en las de 1912, no alcanza para las que llevan dibujo o emblema. `ARTICULO_1916.md` trae los cambios propuestos al artículo: bandera radical bicolor en lugar del escudo de 1931, la bandera de Concentración y el «P. D.» en los cuadros de candidaturas, el mapa por departamento en la ficha en lugar del de provincias (que pasa a «Resultados por distrito»), los mapas por candidato y la galería de boletas. La de Córdoba de 1917 y las de 1919 y 1926 quedan fuera. Sin subir.

## Segunda tanda (14 de diciembre de 2026): otros expedientes de diputados

Barrido de 45 expedientes más de 1916 (`_local/mas1916/apym/`) y de los de Santa Fe y Córdoba de 1912 a 1930 (`_local/boletas_hcdn/`). Recortes a 300 dpi en `_local/mas1916/boletas/`.

| Expediente | Página | Boleta |
|---|---|---|
| 20-P-1916 (Jujuy) | 3 | Partido Provincial, impresa: electores (Napoleón Álvarez Soto y otros cinco) y diputado Ángel E. Puch, con escudo; «Boletas aprobadas por decreto de Marzo 18 de la Junta Escrutadora Nacional de Jujuy». Entera y legible |
| 22-P-1916 (La Rioja) | 53, 55, 57, 59, 61 | Votos para diputado por Pelagio B. Luna (2.ª mesa de la Capital) y por José María Jaramillo (1.ª mesa), sin nombre de partido; las páginas pares son los dorsos |
| 167-OV-1919 (Córdoba) | 21-22, 24, 26 | **Partido Demócrata**: «P. D.» en letras grandes, «Partido Demócrata / VOTO», diputados Mariano P. Ceballos, Manuel J. Astrada, Guillermo Rothe y otros. La de la p. 21 dice a mano «Santa Rosa, Mesa N.º 3»; la de la p. 26, limpia y entera, es la mejor para el logo |
| 167-OV-1919 | 27 | UCR: «U C R» vertical y «Unión Cívica Radical / VOTO», diputados Daniel Fernández, Arturo M. Bas y otros |
| 167-OV-1919 | 28 | Voto manuscrito de protesta (no es boleta impresa) |
| 19-OV-1926 (Santa Fe) | 13 | UCR (Unificada), 7 de marzo de 1926, con la figura de un hombre de galera y barba (sin identificar) |
| 19-OV-1926 | 15 | Partido Socialista con el monograma PS en círculo, papel rosado |
| 19-OV-1926 | 17 | Partido Comunista (Sección Argentina de la Internacional Comunista), con hoz, martillo y espigas |
| 19-OV-1926 | 19 | «Unión Cívica Radical Alem» |
| 19-OV-1926 | 21 | Unión Cívica Radical con dos retratos (sin identificar) |

**UCR Disidente de Santa Fe (1916): no apareció ninguna boleta.** Ningún expediente santafesino de 1912 a 1925 trae boletas (18-P y 27-P, 711-P, 33/34/45/46-D, 249-D, 248-D, 333-D, 38-P de 1916; 22-P-1914; 123-OV-1919; 16-OV-1922; 12-PE-1924; 6-OV-1925, que es solo el acta impresa de la Junta). La primera tanda santafesina es la de 1926; si la UCR Unificada de ese año viene de los disidentes de 1916 está sin verificar.

**Partido Demócrata de Córdoba: hay boleta, pero de 1919**, no de 1916. Su marca es tipográfica («P. D.»), sin emblema dibujado.

Sin boletas: 21-P, 24-P, 23-P, 16-P, 29-P, 226-P y 8-D de 1916; 18-P y 19-P-1912; 26-P-1914; 49-P-1915; 6-OV-1918; 6-P-1924; 18-OV-1924; 26-OV, 30-OV y 33-OV-1928; 7-OV-1930. El 184-PE-1930 da 404.

## Logos sacados de las boletas (14 de diciembre de 2026)

`python transcripciones/1916presi/boletas/hacer_logos.py` renderiza la página a 600 dpi, separa la tinta negra (descarta el sello violeta), borra motas y vectoriza el contorno de la tinta impresa. Salidas en `logos/`:

- `Boleta_Concentracion_Civica_San_Juan_1916.svg` / `.png`: la bandera del encabezado (19-P-1916, p. 40), en negro, tal cual la boleta. `_color.svg`: el rayado de las franjas de arriba y abajo reemplazado por celeste #74acdf, mástil y franja del medio blancos y las ondas de la tela junto al mástil transparentes, como la bandera nacional (pedido del usuario). La versión `_color.svg`, entera, va en la Concentración Conservadora del atlas presidencial de 1916.
- `Boleta_Partido_Democrata_Cordoba_1919.svg` / `.png`: las letras «P. D.» (167-OV-1919, p. 26). Aunque es de 1919, va en blanco (`_blanco.svg`) en «PDP y aliados» del atlas de 1916, en lugar del escudo del PDP (pedido del usuario).

## Dónde seguir buscando

- Los expedientes de 1916 que no están bajados, sobre todo los de impugnaciones de Capital, Buenos Aires y Córdoba (índice en `transcripciones/1916presi/apym_1916/indice_1916.csv`).
- Los de otras elecciones del período Sáenz Peña (1912-1930) que ya están en el proyecto (`fuentes/hcdn/`, `transcripciones/busqueda1912/`, `busqueda1914/`, `1916dip/`, entreguerras): el mismo barrido de miniaturas sirve.
