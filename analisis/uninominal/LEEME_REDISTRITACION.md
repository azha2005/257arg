# Argentina · Dibujo de distritos uninominales

El ZIP contiene un GeoPackage por jurisdicción, con las capas `radios_2022` y
`circuitos_2025`. Son dos formas de dibujar el mapa, cada una con sus propios
polígonos y cifras. Elegí una capa por plan.

## Dibujar en QGIS

1. Extraé el ZIP y arrastrá el GeoPackage de tu jurisdicción a QGIS. Usá
   `radios_2022` para mover unidades más chicas. La columna `distrito` carga
   el plan neutral del proyecto que procura mantener juntos los circuitos.
   En `circuitos_2025` todos los circuitos arrancan en 0, sin asignar.
2. Instalá [Statto Redistricter QGISv3](https://plugins.qgis.org/plugins/qgis3redistricter-master/)
   desde «Complementos → Administrar e instalar complementos». En el gestor
   del complemento, creá un plan con la capa elegida, `population` como
   población y `distrito` como asignación. Consultá `bancas` en
   `CONTROL.json` para usar el reparto del mapa de 257 distritos.
3. Agregá las columnas de voto que te interese sumar, seleccioná unidades en
   el mapa y aplicá «Update Selected Polygons» al distrito activo. Guardá los
   cambios en el GeoPackage. Si querés conservar el plan de partida, trabajá
   sobre una copia del archivo.

[Instrucciones del complemento](https://github.com/johnpholden/qgis3redistricter#quick-setup).

## Datos y cobertura

- `pid` es el identificador de la unidad. En la capa de radios, `circ` señala
  el circuito principal que le asignó el proyecto. `county` es el código del
  departamento censal en la capa de radios y el de la sección electoral en la
  capa de circuitos.
- En radios, `population` es la población censada en viviendas particulares
  en 2022. En circuitos es una estimación que distribuye la población
  provincial según el padrón de 2025.
- En `circuitos_2025`, `v25_*` y `pos25` contienen los votos positivos por
  fuerza y el total, observados en la base de 2025 y agrupados con el criterio
  del atlas. Seis listas que faltan en la tabla de agrupaciones se conservan
  bajo su número de lista. Los valores vacíos en estos campos representan circuitos sin
  positivos registrados en la base. `CONTROL.json` indica cuántos votos
  positivos de la base quedaron fuera de los polígonos.
- En `radios_2022`, los votos son **estimados**. El proyecto distribuyó los
  votos de cada circuito por población. Para circuitos sin radio propio usó
  el radio de mayor superposición o el más cercano. El redondeo genera pequeñas
  diferencias. Las columnas `v23_*` y `v25_*` representan el desglose por fuerza.
- `D23/R23`, `D23b/R23b` y `D25/R25` son las series de dos bloques que usó
  Mosaic. Para 2023, el proyecto llevó el voto de ese año a los circuitos
  de 2025. La adaptación en la serie de dos bloques y la del desglose por
  fuerza usan métodos distintos. `CONTROL.json` incluye las etiquetas de campos
  y los controles de población, asignación, cobertura y geometría.

## DRA

El GeoJSON de ejemplo usa el formato de «Custom Overlays → Add Layers →
Import New» de Dave's Redistricting. Es una capa de referencia para un mapa
existente. El editor de DRA usa la geografía que ya tiene cargada para el
estado del mapa. Las muestras argentinas se verificaron como archivos
GeoJSON locales. La carga en DRA queda sin probar.

[Importación de mapas](https://medium.com/dra-2020/importing-maps-67b0085c1ab6)
y [capas de referencia](https://medium.com/dra-2020/using-custom-overlays-8d1ab61a7017).
