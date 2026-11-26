# Santa Cruz y Chubut por radio censal

[Abrir el Sankey con mapa](PATAGONIA_RADIOS.html) · [Cruces originales](PATAGONIA_2023_2025.md) · [Evaluación de la variante espacial](../local_voter/LEEME.md)

El visor cruza gobernador 2023 con diputados nacionales 2025. El botón **Circuitos electorales** abre los polígonos de los ámbitos que entraron al ajuste. En Santa Cruz son circuitos y uniones. En Chubut, se conservan los grupos de circuitos donde el definitivo provincial publica gobernador por localidad. El botón **Radios censales** activa el reparto geolocalizado y la búsqueda por radio. En las dos vistas se pueden mostrar los locales de votación de 2025. Santa Cruz también ofrece el cruce por lema y por candidatura.

## Resultado electoral, porcentajes y cintas

El panel **Diputados nacionales 2025** muestra el definitivo provincial o el provisorio del ámbito seleccionado. Al elegir un radio, el panel muestra la composición asignada al radio. En el definitivo de Santa Cruz ganó Fuerza Santacruceña, 53.421 votos y 32,13 % de los positivos, contra 52.646 y 31,66 % de La Libertad Avanza. En Chubut ganó La Libertad Avanza, 89.982 y 28,24 %, contra 88.904 y 27,90 % de Unidos Podemos. Los porcentajes de las listas usan votos positivos. [Acta de Santa Cruz, p. 1](https://www.electoral.gob.ar/nuevo/paginas/pdf/actas_escrutinio/2025/SANTA%20CRUZ.pdf#page=1) · [Acta de Chubut, p. 2](https://www.electoral.gob.ar/nuevo/paginas/pdf/actas_escrutinio/2025/CHUBUT.pdf#page=2)

La vista inicial **Padrón completo** calibra ambas matrices con el ajuste biproporcional (IPF) en cada ámbito. La suma de las cintas que llegan a una lista coincide con el provisorio territorial. Del lado de 2023 se conserva la composición de cada ámbito, llevada al tamaño del padrón de 2025. Los anchos se calculan sobre el padrón completo. Los rótulos de las listas muestran porcentajes de positivos y los de abstención y blanco/nulo indican su porcentaje del padrón.

**Subconjunto que votó ambas veces (estimado)** recorta las cintas de «No votó» en ambos extremos y usa como denominador la suma de las cintas conservadas. El resultado electoral del panel siempre usa el universo completo de votos positivos. La versión anterior mostraba en la vista condicional a LLA por encima de Fuerza Santacruceña en Santa Cruz por lema. Ese orden correspondía al subconjunto modelado. El perfil de cada fuerza conserva la alerta de identificación insuficiente. Los intervalos de remuestreo se pueden consultar en el ajuste original, previo a la calibración.

Los colores de 2025 se leen por lista distrital del atlas, sin agrupar los resultados del cruce. En 2023 se emplea la paleta del atlas para las fuerzas y se comparte el color de cada lema entre sus candidaturas. El PLICH usa el negro del definitivo de Chubut. Por Santa Cruz usa el color de cada año, que cambia en el atlas de 2025.

| Distrito | Radios con reparto / radios del censo | Locales ubicados / locales en la base | Padrón comparable de 2025 cubierto por esos locales |
|---|---:|---:|---:|
| Santa Cruz | 452 / 464 | 107 / 111 | 261.691 / 271.130 (96,5 %) |
| Chubut | 1.019 / 1.028 | 231 / 255 | 440.931 / 480.484 (91,8 %) |

Los electores de la última columna corresponden al padrón de las mesas con cómputo en los ámbitos comparables, dentro de las fuentes originales. El número de locales cuenta establecimientos únicos. Un local puede contener mesas de más de un circuito.

## Cómo se asignan los flujos

1. El cruce parte del RxC ajustado sobre **35 circuitos y uniones en Santa Cruz y 47 localidades y grupos de circuitos en Chubut**. Se calibran los flujos de cada ámbito con la composición de origen y el provisorio territorial de 2025. El código usa las mesas de 2025 únicamente para asociar electores de esa misma elección a sus locales. El empalme de 2023 a 2025 es territorial.
2. El punto interior de cada radio determina su circuito de destino. Si coincide con varios límites se toma el polígono menor. Un circuito sin radio habitado propio va al radio de mayor intersección, con cercanía como respaldo si queda sin intersección. El control lista los circuitos con este tratamiento.
3. El padrón informado de cada local se distribuye dentro de su circuito según población 2022 × distancia⁻², con piso de 250 metros para evitar concentrar asignaciones por una coincidencia de coordenadas. El padrón de locales sin punto aceptado se distribuye por población del circuito. Se conserva la población particular de CONICET como base auxiliar, con el mismo insumo del proyecto de los 257 distritos.
4. Para un ámbito electoral u, sea Nᵤ el padrón de destino, Xᵤ la composición de 2023 y B la matriz provincial. Cada celda r → c arranca en Nᵤ × Xᵤᵣ × Bᵣ꜀ y se calibra alternando el escalado de filas y columnas. El radio q recibe de la celda calibrada la fracción del padrón de u que le asigna el paso 3. Al sumar todos los radios se recuperan las celdas y los márgenes de cada ámbito.

**Alcance de la geolocalización.** Los radios muestran un reparto modelado. La composición partidaria de los radios que reciben masa de un mismo ámbito es idéntica por construcción. En el caso de Chubut, el detalle de origen sigue al nivel del definitivo por localidad. La localización escolar se usa para aproximar dónde vive el electorado del ámbito. Si se usa solo población, cambia de radio el 29,8 % de la masa de Santa Cruz y el 29,1 % de la de Chubut. La medida es la mitad de la suma de las diferencias absolutas entre los dos repartos del padrón por radio. La suma de la provincia y su matriz se conservan en ambos repartos.

## Fuentes

- Radios 2022 y población en viviendas particulares. Se reutilizan los SHP del proyecto `analisis/uninominal/shp_radios`, construidos a partir de Rodríguez, CONICET/INDEC. Para Chubut se usa la capa 2025 del inventario. Para Santa Cruz, el sigE consultado en 2026 aporta los sufijos rurales que faltan en la otra capa. La sección 17 del visor CNE corresponde a la 7 de Güer Aike en los votos DINE. Esa cartografía sirve como aproximación de la geografía electoral. [Radios 2022 de CONICET](https://ri.conicet.gov.ar/items/22a785fc-5fd8-459c-9c68-9f51cbaf6813) · [sigE de la Cámara Nacional Electoral](https://www.padron.gov.ar/cne_sige/)
- Los puntos corresponden a la capa pública de locales 2025 del sigE. El empalme exige coincidencias de institución, sección y rango de mesas de 2025 o domicilio, con control espacial hasta 1,5 km del circuito. Se aceptaron 18 casos de Chubut con código de circuito vecino cuando coincidieron la identidad del local y el rango completo de mesas de 2025, y la distancia al circuito DINE pasó el control. Para el resto, el padrón se distribuye por población. [Locales CNE, Chubut](https://www.padron.gov.ar/cne_sige/api/download_layer.php?layer=distrito_07.locales_votacion_2025&format=geojson) · [Locales CNE, Santa Cruz](https://www.padron.gov.ar/cne_sige/api/download_layer.php?layer=distrito_20.locales_votacion_2025&format=geojson) · [DINE 2025](https://datos.mininterior.gob.ar/dataset/elecciones_legislativas_2025)

## Archivos y verificación

- [Control de cobertura](radios_patagonia/control.json)
- Santa Cruz [radios GeoJSON](radios_patagonia/20_radios.geojson), [locales GeoJSON](radios_patagonia/20_locales.geojson), [reparto](radios_patagonia/20_reparto.csv) y [control por local](radios_patagonia/20_locales_control.csv)
- Chubut [radios GeoJSON](radios_patagonia/07_radios.geojson), [locales GeoJSON](radios_patagonia/07_locales.geojson), [reparto](radios_patagonia/07_reparto.csv) y [control por local](radios_patagonia/07_locales_control.csv)

Usar la venv de Mosaic para `python transferencias/provinciales/radios_patagonia.py`. Luego `python transferencias/provinciales/visor_radios.py` construye el HTML autocontenido. Las fracciones se guardan sin redondear y la suma de cada ámbito se verifica al construir. En Edge se verificaron la búsqueda por código, el selector de ámbito, las dos variantes de estimación, la descarga CSV y el ancho del visor en móvil.
