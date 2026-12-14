# Post para X/Twitter: presidencial de 1916 por departamento y boletas

Tres tuits (247, 270 y 277 caracteres). El atlas no está publicado en el sitio (Pages en pausa): va con imágenes, sin enlace.

---

**1/** (imagen: `png_blanco/mapa1916/atlas_1916_gan.png`)

Hace 110 años Yrigoyen ganaba la primera elección presidencial con voto secreto y obligatorio. Reconstruí el mapa por departamento con los diarios de abril de 1916 y las actas de las juntas escrutadoras que guarda la Cámara de Diputados. ¡Fíjense!

**2/** (imágenes: `_local/mas1916/boletas/1916_SanJuan_Concentracion_Civica_Rivadavia_m2.png`, `..._dorso.png`, `1916_SanJuan_PS_presidente_y_diputados.png`, `1916_Jujuy_Partido_Provincial_Puch.png`)

Revisando esos expedientes aparecieron boletas originales. Esta es de la Concentración Cívica de San Juan, que llevaba a Ángel D. Rojas para presidente. Al dorso alguien escribió «voto por Partido Radical». La junta la discutió y la terminó contando como voto en blanco.

**3/** (imágenes: `png_blanco/mapa1916/atlas_1916_ucr.png`, `png_blanco/mapa1916/atlas_1916_con.png`)

Hay 321 departamentos con votos de la época. Santiago del Estero va con el total de la provincia, seis departamentos de San Luis y Córdoba son estimaciones (rayados) y siete de San Juan siguen en gris porque no encontré sus cifras. Los logos de la leyenda salen de las boletas.

---

## Texto alternativo

- `atlas_1916_gan.png`: «Mapa de la elección presidencial argentina del 2 de abril de 1916 por departamento, coloreado por la lista de electores ganadora: Yrigoyen (UCR) 48,11 %, Rojas (Concentración Conservadora) 21,21 %, De la Torre (PDP y aliados) 17,18 %, Justo (PS) 9,37 % y UCR Disidente 3,97 %. Los territorios nacionales, que no votaban, en gris claro.»
- `1916_SanJuan_Concentracion_Civica_Rivadavia_m2.png`: «Boleta de la Concentración Cívica de San Juan, 1916, con una bandera, los candidatos a diputados Roberto Vidart y Horacio C. Videla y siete electores de presidente.»
- `..._dorso.png`: «Dorso de la misma boleta, con la leyenda manuscrita "voto por Partido Radical".»
- `1916_SanJuan_PS_presidente_y_diputados.png`: «Boleta doble del Partido Socialista en San Juan, 1916: electores de Juan B. Justo y Nicolás Repetto y diputados Aldo Cantoni y Fernando Soldati.»
- `1916_Jujuy_Partido_Provincial_Puch.png`: «Boleta del Partido Provincial de Jujuy, 1916: seis electores de presidente y Ángel E. Puch para diputado.»
- `atlas_1916_ucr.png`: «Mapa del porcentaje de Yrigoyen por departamento en 1916.»
- `atlas_1916_con.png`: «Mapa del porcentaje de Rojas, la Concentración Conservadora, por departamento en 1916.»

## Cifras

- 48,11 / 21,21 / 17,18 / 9,37 / 3,97: tabla del artículo de la Wikipedia corregida en la Capital con el acta 21-P-1916 (`comun/wikitop.py`, `WIKI['1916p']`).
- 321 unidades con votos, seis rayadas, siete grises de San Juan: `mapas/mapa1916/CONTROL_ATLAS.json` y LEEME.
- La boleta de Concentración: expediente 19-P-1916, pp. 40-41 y acta del 4 de abril, pp. 44-49 (Moyano y Conforti, voto en blanco por el art. 62 de la ley 8871; Ruiz en disidencia). Ver `transcripciones/1916presi/boletas/LEEME.md`.
