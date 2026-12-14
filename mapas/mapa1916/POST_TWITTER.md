# Post para X/Twitter: presidencial de 1916 por departamento y boletas

Cinco tuits (247, 270, 277, 262 y 257 caracteres). El atlas no está publicado en el sitio (Pages en pausa): va con imágenes, sin enlace.

---

**1/** (imagen: `png_blanco/mapa1916/atlas_1916_gan.png`)

Hace 110 años Yrigoyen ganaba la primera elección presidencial con voto secreto y obligatorio. Reconstruí el mapa por departamento con los diarios de abril de 1916 y las actas de las juntas escrutadoras que guarda la Cámara de Diputados. ¡Fíjense!

**2/** (imágenes: `_local/mas1916/boletas/1916_SanJuan_Concentracion_Civica_Rivadavia_m2.png`, `..._dorso.png`, `1916_SanJuan_PS_presidente_y_diputados.png`, `1916_Jujuy_Partido_Provincial_Puch.png`)

Revisando esos expedientes aparecieron boletas originales. Esta es de la Concentración Cívica de San Juan, que llevaba a Ángel D. Rojas para presidente. Al dorso alguien escribió «voto por Partido Radical». La junta la discutió y la terminó contando como voto en blanco.

**3/** (imágenes: `png_blanco/mapa1916/atlas_1916_ucr.png`, `png_blanco/mapa1916/atlas_1916_con.png`)

Hay 321 departamentos con votos de la época. Santiago del Estero va con el total de la provincia, seis departamentos de San Luis y Córdoba son estimaciones (rayados) y siete de San Juan siguen en gris porque no encontré sus cifras. Los logos de la leyenda salen de las boletas.

**4/** (imágenes: `_local/mas1916/tw_capital/acta_21P_p6_electores.png`, `acta_21P_p7_diputados.png`)

Un hallazgo de paso: en la Wikipedia, De la Torre figura con 13.617 votos en la Capital que nunca tuvo. El acta de la Junta muestra que el PDP no presentó lista de electores ahí: esos votos son de Ibarguren, su candidato a diputado. Queda con 17,18 %.

**5/** (imágenes: `_local/mas1916/tw_capital/LP_1916-03-29_calculo_pdp.png`, `LP_1916-03-31_manifiesto_ps.png`, `LP_1916-03-23_boletas.png`)

¿Por qué no fue con electores? Tercero, no iba a sacar ninguno. Pidió votar a los electores socialistas para quitarle a Yrigoyen los 30 de la mayoría, contando con que lo votaran en el colegio. El PS negó todo pacto. No alcanzó: la UCR ganó por 8.700 votos.

---

## Texto alternativo

- `atlas_1916_gan.png`: «Mapa de la elección presidencial argentina del 2 de abril de 1916 por departamento, coloreado por la lista de electores ganadora: Yrigoyen (UCR) 48,11 %, Rojas (Concentración Conservadora) 21,21 %, De la Torre (PDP y aliados) 17,18 %, Justo (PS) 9,37 % y UCR Disidente 3,97 %. Los territorios nacionales, que no votaban, en gris claro.»
- `1916_SanJuan_Concentracion_Civica_Rivadavia_m2.png`: «Boleta de la Concentración Cívica de San Juan, 1916, con una bandera, los candidatos a diputados Roberto Vidart y Horacio C. Videla y siete electores de presidente.»
- `..._dorso.png`: «Dorso de la misma boleta, con la leyenda manuscrita "voto por Partido Radical".»
- `1916_SanJuan_PS_presidente_y_diputados.png`: «Boleta doble del Partido Socialista en San Juan, 1916: electores de Juan B. Justo y Nicolás Repetto y diputados Aldo Cantoni y Fernando Soldati.»
- `1916_Jujuy_Partido_Provincial_Puch.png`: «Boleta del Partido Provincial de Jujuy, 1916: seis electores de presidente y Ángel E. Puch para diputado.»
- `atlas_1916_ucr.png`: «Mapa del porcentaje de Yrigoyen por departamento en 1916.»
- `atlas_1916_con.png`: «Mapa del porcentaje de Rojas, la Concentración Conservadora, por departamento en 1916.»
- `acta_21P_p6_electores.png` y `acta_21P_p7_diputados.png`: «Acta de proclamación de la Junta Escrutadora de la Capital, 15 de abril de 1916: tres listas de electores (UCR 61.604, Partido Socialista 52.895, Partido Socialista Argentino 760) y la lista de diputados, donde Carlos Ibarguren tiene 13.617 votos.»
- `LP_1916-03-29_calculo_pdp.png`: «La Prensa, 29 de marzo de 1916: el comité central del PDP cuenta los 30 electores de la Capital como dudosos y espera que los socialistas prefieran la fórmula demócrata.»
- `LP_1916-03-31_manifiesto_ps.png`: «La Prensa, 31 de marzo de 1916: manifiesto del Partido Socialista sobre la actitud de los demócratas, que niega todo compromiso con otro partido.»
- `LP_1916-03-23_boletas.png`: «La Prensa, 23 de marzo de 1916: la Junta aprueba las boletas de diputados de cuatro partidos y las de electores solo del Partido Socialista.»

## Cifras

- 48,11 / 21,21 / 17,18 / 9,37 / 3,97: tabla del artículo de la Wikipedia corregida en la Capital con el acta 21-P-1916 (`comun/wikitop.py`, `WIKI['1916p']`).
- 321 unidades con votos, seis rayadas, siete grises de San Juan: `mapas/mapa1916/CONTROL_ATLAS.json` y LEEME.
- La boleta de Concentración: expediente 19-P-1916, pp. 40-41 y acta del 4 de abril, pp. 44-49 (Moyano y Conforti, voto en blanco por el art. 62 de la ley 8871; Ruiz en disidencia). Ver `transcripciones/1916presi/boletas/LEEME.md`.
- Capital (tuits 4 y 5): acta 21-P-1916 pp. 6-7; *La Prensa* 23-mar p. 11, 29-mar p. 12 y 31-mar p. 11; 61.604 - 52.895 = 8.709. Ver `transcripciones/1916presi/capital_pdp_electores.md`.
