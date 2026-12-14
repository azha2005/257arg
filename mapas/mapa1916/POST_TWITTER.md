# Post para X/Twitter: presidencial de 1916 por departamento y boletas

Hilo principal de tres tuits (247, 270 y 277 caracteres) y un segundo hilo de dos (278 y 268) sobre el colegio electoral. El atlas no está publicado en el sitio (Pages en pausa): va con imágenes, sin enlace.

---

**1/** (imagen: `png_blanco/mapa1916/atlas_1916_gan.png`)

Hace 110 años Yrigoyen ganaba la primera elección presidencial con voto secreto y obligatorio. Reconstruí el mapa por departamento con los diarios de abril de 1916 y las actas de las juntas escrutadoras que guarda la Cámara de Diputados. ¡Fíjense!

**2/** (imágenes: `_local/mas1916/boletas/1916_SanJuan_Concentracion_Civica_Rivadavia_m2.png`, `..._dorso.png`, `1916_SanJuan_PS_presidente_y_diputados.png`, `1916_Jujuy_Partido_Provincial_Puch.png`)

Revisando esos expedientes aparecieron boletas originales. Esta es de la Concentración Cívica de San Juan, que fue sin candidato presidencial (Güemes había renunciado días antes). Al dorso alguien escribió «voto por Partido Radical». La junta la discutió y la terminó contando como voto en blanco.

**3/** (imágenes: `png_blanco/mapa1916/atlas_1916_ucr.png`, `png_blanco/mapa1916/atlas_1916_con.png`)

Hay 321 departamentos con votos de la época. Santiago del Estero va con el total de la provincia, seis departamentos de San Luis y Córdoba son estimaciones (rayados) y siete de San Juan siguen en gris porque no encontré sus cifras. Los logos de la leyenda salen de las boletas.


---

## Segundo hilo: la trastienda del colegio electoral

**1/** (imágenes: `_local/mas1916/tw_capital/acta_21P_p6_electores.png`, `acta_21P_p7_diputados.png`, `LP_1916-03-29_calculo_pdp.png`, `LP_1916-03-31_manifiesto_ps.png`)

Otra que apareció: en la Capital el PDP no presentó electores. Los 13.617 votos que la Wikipedia le da ahí a De la Torre (baja a 17,18 %) son de Ibarguren, su candidato a diputado. Tercero, mandó a votar a los socialistas para quitarle a Yrigoyen la mayoría porteña. No alcanzó.

**2/** (imagen: `_local/mas1916/tw_capital/LP_1916-05-14_lehmann.png`)

Yrigoyen quedó con 133 electores, 18 menos de los 151. La llave la tenían los 19 radicales disidentes de Santa Fe. Conservadores y demócratas los buscaron dos meses, pero el gobernador Lehmann avisó que «la solución deberá ser radical». El 12 de junio lo votaron: 152.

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
- `LP_1916-05-14_lehmann.png`: «La Prensa, 14 de mayo de 1916: "¿Cómo votarán los 19 electores disidentes? La solución deberá ser radical. Exclusión de toda fórmula conservadora", reportaje al gobernador de Santa Fe, Rodolfo Lehmann.»
- `LP_1916-03-23_boletas.png`: «La Prensa, 23 de marzo de 1916: la Junta aprueba las boletas de diputados de cuatro partidos y las de electores solo del Partido Socialista.»

## Cifras

- 48,11 / 21,21 / 17,18 / 9,37 / 3,97: tabla del artículo de la Wikipedia corregida en la Capital con el acta 21-P-1916 (`comun/wikitop.py`, `WIKI['1916p']`).
- 321 unidades con votos, seis rayadas, siete grises de San Juan: `mapas/mapa1916/CONTROL_ATLAS.json` y LEEME.
- La boleta de Concentración: expediente 19-P-1916, pp. 40-41 y acta del 4 de abril, pp. 44-49 (Moyano y Conforti, voto en blanco por el art. 62 de la ley 8871; Ruiz en disidencia). Ver `transcripciones/1916presi/boletas/LEEME.md`.
- Segundo hilo, tuit 2 (colegio): *La Prensa* 14 y 15-may, 4, 5, 9, 12 y 13-jun-1916; colegio de la tabla del artículo (Yrigoyen 152, Rojas 104, De la Torre 20, Justo 14, Carbó 8). Ver `transcripciones/1916presi/colegio_1916_disidentes.md`.
- Segundo hilo, tuit 1 (Capital): acta 21-P-1916 pp. 6-7; *La Prensa* 23-mar p. 11, 29-mar p. 12 y 31-mar p. 11; 61.604 - 52.895 = 8.709. Ver `transcripciones/1916presi/capital_pdp_electores.md`.
