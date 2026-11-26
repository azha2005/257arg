# Buenos Aires 1815: electores y diputados al Congreso de Tucumán

`build_1815.py` (venv de Mosaic) → `atlas_1815.html` y `CONTROL_1815.json`. Estilo del visor de 1827. Datos en
`transcripciones/1815/` (ver `BUSQUEDA_VOTOS_POPULARES.md` para todo lo que se buscó). Local, sin catálogo, PNG ni commit.

## Modos

- **Voto por mesa**: ganador de cada mesa de campaña en las actas primarias de julio-agosto de 1815 (DHA t. VIII), tono =
  porcentaje del ganador. Mesas sin cifras en beige, partidos sin elección en gris rayado.
- **Votantes**: votantes por mesa de Galimberti (2021, cuadro 7), que toma la elección más concurrida de cada mesa en el año.
  Rayado blanco: la cifra no es la del Congreso (San Pedro, Baradero y Luján son de diciembre) o no se sabe.
- **Junta Electoral**: boletas de los 23 electores del 22 de agosto (cierran con la regulación del escribano); selector por
  persona votada.
- **Ciudad** (pedido del usuario: lo más desagregado posible): la ciudad no votaba por parroquia sino en **cuatro
  departamentos**. Para la elección del Congreso (14-15 de agosto) solo hay escrutinio de la ciudad entera (el t. VIII dice que
  las listas de agosto no se conservaron). Lo más bajo que existe es **el 19 de abril de 1815** (electores para el gobierno
  provisional): votantes por departamento de Rodríguez, *Historia de Alvear* II, pp. 471-472, de los registros originales
  (186, 97, 106 y 265; suman 654 y el libro dice 604: no se corrige). El panel trae además las listas de la ciudad entera de
  1815 a 1821 de la *Gaceta*, cotejadas con el escaneo (`listas_ciudad_1815_1821.csv`).

- **Monarquía** (pedido del usuario, 19-nov-2026): voto popular por lista, como si las posturas del debate de 1816 fueran
  listas. Cada voto de la mesa sigue a su elector y se reparte 1/7 entre los nombres de su boleta en la Junta. Los que
  salieron diputados llevan su lista (`transcripciones/1816_congreso/diputados_1816.csv`). Los siete porteños son B. En la ciudad
  cada votante escribía doce nombres: sus votos por candidato se dividen por 12 (como en 1827). Resultado: 344 votos a B,
  390 a otros nombres y 851 a quienes no salieron electores (Salto, Pergamino, no electos de la ciudad, votos menores). El build
  exporta `mesas_1815_mon.geojson` y `mesas_1815_mon_fichas.json` para el atlas del Congreso (`mapas/mapa1816/`).

## Velocidad

La geometría (unión, recorte a la frontera y suavizado) tarda unos 3 minutos. Queda en `geom_cache.pkl`, que se rehace solo
si cambian el shapefile, el HGIS, `mesas_1815.csv`, las láminas de 1864 y 1896 o el código de `_geometria()` y del Riachuelo. Con la caché, el build tarda 1 segundo.

## Riachuelo, San Fernando y astillas (19-nov-2026, pedido del usuario)

- **Riachuelo**: el SHP de 1869 lleva el borde sur de la ciudad y de Flores casi en recta, hasta 1 km al sur del río. Ahora
  la ciudad y **toda la frontera sur de Flores** siguen el Riachuelo de las láminas municipales
  (`geometria/parroquias_capital_1864_1898`, trazo `lamina`): el de 1864 en el frente de la ciudad y, río arriba, el de 1896
  (que coincide con el de 1864 donde se superponen) hasta el puente de La Noria, que es el vértice sur de Flores en el SHP
  de 1869. Lo que queda al sur pasa a Magdalena y Quilmes (Barracas al Sud); lo que queda al norte, a la ciudad si cae en la
  lámina de 1864 y si no a Flores (`con_riachuelo` en el build). El último kilómetro, de la Vuelta de Rocha a la boca, sigue
  como en el SHP de 1869: ahí ya va por la orilla y la lámina corre el río unos 300 m dentro de Barracas al Sud; el corte
  cae donde los dos trazos se cruzan. El contorno de la vista «Ciudad» lleva el mismo Riachuelo.
- **San Fernando** salía hueco: el polígono de «fuera de la frontera» (enorme, con 34 huecos) le daba a GEOS una intersección
  falsa del tamaño del partido y el suavizado le asignaba la cara a «fuera». Las caras se asignan ahora por un punto interior.
- **Astillas**: las rendijas de área casi cero entre partidos del SHP iban a «fuera de las mesas» (281 pedazos, puntitos
  grises). Ahora van al vecino con más borde.

## Departamentos de la ciudad (estimación)

Bando del 12 de agosto (Registro Nacional I, n.º 807, citado en DHA VIII, p. LXII): el 1.º es lo que abraza una línea desde la
esquina de la plaza por la calle de las Torres (Rivadavia) al poniente y otra al norte; los otros tres, «al este, sud y sudeste
del primero». Se toma la esquina del Cabildo (Rivadavia y San Martín); la línea al norte es San Martín y su prolongación al sur,
Bolívar, separa el sur del sudeste (eso último no lo dice el texto citado). Ejes de OpenStreetMap (`calles_1815_osm.py` →
`transcripciones/1815/eje_sanmartin_bolivar_osm.geojson`; Rivadavia de `transcripciones/1829/`). Contorno de la ciudad de 1864.
Que los departamentos de abril sean los de agosto lo dice el t. VIII; tres presidentes se repiten (Rufino, Segurola, Barros) y
Oliden (abril) / Ugarte (agosto) quedan para el del este por la ubicación de sus sedes.

## Cotejo de las cifras

Leídas a ojo sobre el escaneo: actas de campaña del t. VIII (Areco 228, Salto 295, Pergamino 199, Arrecifes 187, Flores 116;
sección IX 207/138/117), boletas y regulación, ciudad del 16 de agosto, y las seis listas de la *Gaceta*. El OCR fallaba en
Gómez 1821 (338 → 328), Riglos 1821 (105 → 125), Cossío 1816 (65 → 63) y el total de 1820 (492 → 472 sufragios). Nombres de
Areco como en el impreso (Felipe Rima, Mariano Galiano, Pedro Pablo Jenes).

## Pendiente

- Texto completo del bando del 12 de agosto (límites de los departamentos 2 a 4) y los registros de votantes de abril (papeles
  de Carranza).
- No hay votaciones nominales de los diputados porteños en *El Redactor* (la elección de Pueyrredón da solo «23 votos en el
  número de 25»); el modo Monarquía usa las posturas del debate. Verificación del dossier en
  `transcripciones/1815/VERIFICACION_DOSSIER.md`.
