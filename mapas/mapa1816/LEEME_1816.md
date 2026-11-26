# Provincias Unidas, 1816: Congreso de Tucumán y debate de la monarquía

`build_1816.py` (venv de Mosaic, unos 3 segundos) → `atlas_1816.html` (visor estilo 1827), `atlas_1816_poster.html` (póster
con la plantilla de los atlas nacionales, como 1827 y 1868; lo arma `poster_1816.py`), `dataset_1816_poster.json` y
`CONTROL_1816.json`. Capturas en `img/`. Local, sin catálogo, PNG de render ni commit.

## Geometría

HGIS de las Indias, recorte de 1808 (`geometria/hgis_indias/rio_de_la_plata_1808.geojson`, Stangl, doi:10.7910/DVN/YPEU5E,
CC BY-NC-SA 4.0). Sus 61 jurisdicciones y 7 fronteras se agrupan en **54 pueblos** con `transcripciones/1816_congreso/unidades_1816.csv`.
Orán va con Salta, La Puna con Jujuy, Patagones con Buenos Aires y Montevideo con la Banda Oriental. Contexto (Chile, Perú y
América portuguesa) de `contexto_1808.geojson`. Proyección ESRI:102033. **Son límites de 1808, no de 1816.**

Categorías: representada (13), eligió diputado pero ausente el 9 de julio (San Luis, Tarija, Cochabamba), Liga de los Pueblos
Libres (5), Paraguay, Alto Perú en poder realista (26; rayado donde hubo republiqueta), sin control colonial (Chaco,
Patagonia, Bopis, Guaycurús) y Malvinas. Córdoba se había declarado en la Liga en 1815, pero mandó diputados.

**Cobertura limpia** (`cobertura.py`, 19-nov-2026, pedido del usuario: el HGIS dibujaba líneas blancas cortadas a lo largo de
los ríos): las jurisdicciones del HGIS se pisan (710 km² en total) y dejan rendijas (183 huecos dentro de los pueblos, 3.541 en el
contorno). Se arma una cobertura sin solapes ni rendijas: astillas de menos de 1 km² fuera, cada solape al pueblo más chico,
huecos internos de menos de 100 km² al pueblo, rendijas entre pueblos (cierre de 2,5 km) al vecino con más borde compartido y,
al final, un nodado común de todos los bordes, así la simplificación (`coverage_simplify`) no vuelve a abrir rendijas. Bahías
y lagos grandes (Mar Chiquita, Poopó) no se rellenan. Ningún pueblo cambia más de 104 km² (Tierra Magallánica). Tarda unos
4 minutos; queda en caché en `cobertura_cache.pkl` (fuera de git).

**Contorno sin puntitos** (19-nov-2026, pedido del usuario): la unión de la cobertura deja 25 huecos de área cero entre
pueblos vecinos (redondeo; casi todos entre Oruro y Arque, también Lipes/Porco y Catamarca/Tucumán). El contorno del país
(`TODO`, clase `out` del póster y `cont` del visor) los dibujaba como puntitos grises en Bolivia. Se quitan los huecos de
menos de 1 km²; quedan el Poopó y el delta del Paraná. La mancha gris junto a Mizque es la jurisdicción de Cochabamba del
HGIS (104 km², el Cercado; ausente el 9 de julio), no un solape.

**Costa de Buenos Aires** (19-nov-2026, pedido del usuario: la costa salía demasiado simplificada en los recuadros): la del
HGIS tiene un vértice cada 3,3 km (23 en 77 km frente a la ciudad). La unidad «Buenos Aires» toma la costa del SHP de 1869,
la de las mesas de 1815: salen 34 km² que el SHP deja en el agua (la franja gris de los recuadros) y entran 37 km² de tierra
de 1869 sin pueblo (costa e islas); después se vuelve a nodar la cobertura. En el póster, Buenos Aires se rellena con la
simplificación fina (0,04 px, como las mesas) y el contorno se dibuja a 0,02 px dentro de la zona de Buenos Aires (0,3 px en
el resto). El recuadro «Ciudad y alrededores» baja hasta La Noria para mostrar Flores entero con el Riachuelo (`CIU_W`).

## Modos

- **Congreso**: tono = proporción de los diputados del pueblo que firmaron el acta del 9 de julio. Hemiciclo de 35
  (29 firmaron). Diputados de la Wikipedia (33) más Carrasco (Cochabamba, incorporado el 17-ago-1816) y Zegada (Tarija, ausente).
- **Monarquía** (pedido del usuario: el debate de julio y agosto de 1816 como el «voto por gobernador» de 1827): cada
  diputado en la lista más cercana a su postura (`diputados_1816.csv`, fuentes y base en `POSTURAS_MONARQUIA.md`). A incaica
  13, B constitucional sin el Inca 9, C consultar a los pueblos o república 2, D sin postura conocida 11. No hubo votación
  nominal. Color del pueblo = lista de la mayoría de sus diputados sin contar D; empates en Mendoza (A y C) y Tucumán (A y B).
  **Buenos Aires por mesa** (pedido del usuario): sobre la provincia y en un recuadro, con ampliación de la ciudad, las mesas
  de 1815 (`mapas/mapa1815/mesas_1815_mon.geojson`, que exporta `build_1815.py`) con la parte de su voto popular que llega a
  diputados de la lista B. Hay que correr antes el build de 1815.
- **Voto popular por lista**: solo Buenos Aires conserva votos primarios. Cada voto sigue al elector que ganó la mesa y se
  reparte 1/7 entre los nombres de su boleta en la Junta. En la ciudad cada votante escribía doce nombres, así que sus votos
  por candidato se dividen por 12 (como en 1827, votos de los electos sobre las bancas). Totales, leídos del archivo de 1815:
  344 van a B (los siete porteños son B), 390 a nombres que no salieron diputados y 851 a quienes no salieron electores
  (Sepúlveda en el Salto, Echevarría en Pergamino, los no electos de la ciudad). Es una estimación: votos repartidos por la
  boleta del elector, no votos por una lista.

## Póster

Modos FIRMAS (color por firmantes, torta 29/6) e INCA (color por lista; barras con las bancas por lista y torta con el voto
popular estimado de Buenos Aires: B, otros nombres y no electores, como el póster de 1827; debajo, 19-nov-2026 a pedido del
usuario, el porcentaje de cada porción con su color, 21,7 / 24,6 / 53,7 %, y la participación de Galimberti, cuadros 1 y 7:
2.895 votantes sobre 90.854 habitantes de 1815, 3,2 %; campaña 6,6 %, ciudad 0,4 %. Es un piso: faltan 5 mesas de campaña, la
ciudad es el más votado y no había padrón, así que va sobre la población), hemiciclo de 35 en la columna izquierda y recuadro del
Alto Perú. Sin logos (no hay emblemas de época). **Mesas de Buenos Aires** (19-nov-2026, pedido del usuario): en INCA, las mesas
de 1815 sobre la provincia y en dos recuadros (provincia y ciudad con sus alrededores), con la misma escala que el visor; en
FIRMAS quedan ocultas y Buenos Aires va entera. En INCA la Liga, el Paraguay y el Alto Perú ocupado llevan un tono claro de su
color de FIRMAS en vez de un gris común, y el mapa rotula «Liga de los Pueblos Libres», «Alto Perú en poder realista» y
«Paraguay (independiente)». El sector de los votos a quienes no salieron electores pasó de gris a rosa viejo (#c2577a, pedido
del usuario) en la torta y en las barras de los dos atlas.

## Pendiente

- Actas secretas originales (Ravignani, *Asambleas constituyentes* I, pp. 497-519), sin consultar: las votaciones del
  4 de septiembre se citan por Pérez Guilhou y Durán.
- Posturas de Colombres, Laprida, Gallo y Uriarte (sin dato) y Sánchez de Bustamante (fuentes contradictorias).
- Verificación del dossier de partida: `transcripciones/1815/VERIFICACION_DOSSIER.md`.
