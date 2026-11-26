# AMBA 1946: Capital Federal y Conurbano

Atlas local del 24 de febrero de 1946. Mantiene la plantilla regional AMBA, con recuadro de Capital Federal y modos «Ganó», «Perón», «Tamborini» y «Participación».

## Fuente y transcripción

Darío Cantón y Luis R. Acosta, con la colaboración de Jorge R. Jorrat, *Una hipótesis rechazada* (2013), apéndice documental 7. PDF local `Downloads/2003alt/2013_una-hipotesis-rechazada.pdf`. El cuadro 51 está en la página impresa 120 (PDF 140) y el 52 en la 121 (PDF 141). El apéndice 3 identifica las divisiones empleadas por el estudio (PDF 126–127).

Los CSV de `transcripciones/canton1946/amba/` conservan todas las cifras, ceros y totales impresos. Se cotejaron visualmente ambos cuadros completos con las páginas renderizadas. Los encabezados de los CSV y los acentos de algunos topónimos se normalizaron. El constructor comprueba cobertura y geometría y vuelve a generar `CONTROL.json`. Todas las columnas suman el total impreso y los cuatro componentes de la sumatoria peronista del cuadro 52 cierran por fila. La columna «Conjunción Peronista» y la sumatoria de parciales son series distintas y se conservan ambas.

## Mapa y porcentajes

- **Capital Federal:** 20 circunscripciones, vinculadas por número a las secciones del SHP `Departamentos_1947_2026v2`.
- **Conurbano:** las 16 unidades municipales del cuadro 52, con los límites históricos de ese mismo SHP. Los nombres divergentes se cruzan explícitamente en el constructor, incluido Tigre con Las Conchas. Se usa la unión de Avellaneda y Lanús para el único dato publicado de ambos. La cartografía de 1947 evita los solapes detectados en el SHP de 1955 entre Tigre y partidos vecinos. La cobertura es la del estudio de Cantón y Acosta.
- Perón usa la columna Conjunción Peronista. Tamborini usa Unión Democrática. Los porcentajes, la torta y las barras usan el voto entre ambas fórmulas, con los totales impresos de Capital y Conurbano. Demócrata Nacional y el desglose peronista del cuadro 52 aparecen en las fichas como cifras separadas. Participación es votantes sobre inscriptos.
- Totales regionales entre ambas fórmulas: 485.688 Perón y 351.214 Tamborini (58,03 % y 41,97 %). Perón gana las 16 unidades del Conurbano. En Capital, cada fórmula gana 10 circunscripciones.
- Los colores y emblemas se reutilizan del atlas nacional de 1946. La ficha de cada unidad indica el cuadro y la página PDF.

## Regeneración y verificación

```powershell
& "$HOME/Desktop/Escritorio 26/mosaic_python-main/.venv/Scripts/python.exe" mapas/mapaAMBA1946/build_amba1946.py
python comun/render_transparentes.py mapaAMBA1946
python comun/render_blanco.py mapaAMBA1946 atlas_amba1946.html
```

Revisadas las capturas de los cuatro modos. En Edge se comprobaron los cuatro botones, los 36 polígonos, el recuadro de Capital, las fichas de Balvanera Oeste y Avellaneda/Lanús y el ancho móvil de 390 px. La copia con la capa del sitio está en `outputs/sitio_local/mapas/mapaAMBA1946/`. Atlas local.
