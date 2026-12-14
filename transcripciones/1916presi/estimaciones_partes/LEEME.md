# Electores de 1916 por diferencia entre partes

[Abrir el cuaderno con cuatro mapas](partes_1916.html) · [Volver al atlas](../../../mapas/mapa1916/atlas_1916.html)

Trabajo del 14 de diciembre de 2026. Se conservan separados los resultados del atlas, las diferencias entre partes y los repartos hipotéticos. **El atlas incorpora 6 rayados de San Luis y Córdoba mediante integrar.py. Se conservan los totales publicados.** Los intervalos miden sensibilidad a supuestos. Ninguno es un intervalo de confianza.

## San Luis

El [acta general en 47-D, pp. 38 y 40–43](https://apym.hcdn.gob.ar/uploads/expedientes/pdf/47-d-1916.pdf#page=40) es copia autorizada para Miguel B. Pastor. El 23 de abril reúne el comicio del 2 y la complementaria del 16. Hay resultados provinciales de ambas categorías. El [oficio de 17-P, pp. 5–7](https://apym.hcdn.gob.ar/uploads/expedientes/pdf/17-p-1916.pdf#page=5) explica la confusión de planillas. No se ha localizado la planilla departamental original.

Tomando una referencia nominal alta por lista, la fracción popular sobre populares y demócratas pasa de 6.140 / (6.140 + 6.618) en diputados a 6.080 / (6.080 + 6.642) en electores. Se centra la sensibilidad en esa variación de **−0,3354 puntos**. Se preservan las seis [referencias nominales](acta_47d.csv). No se suman candidatos de una misma lista. El corte del acta es posterior a los partes, de modo que se usa su diferencia entre categorías y se respetan los volúmenes de los telegramas.

### Reconstrucción anterior a las complementarias

| Tramo de la serie principal | UCR | U. Popular | Dem. | Asignación central del volumen |
|---|---:|---:|---:|---|
| Renca → Dolores y Larca | 100 | 327 | 322 | Chacabuco, solo después de Renca |
| Hasta Paso Grande | 72 | 536 | 608 | 2/5 Chacabuco y 3/5 San Martín |
| Hasta la primera de Merlo | 222 | 612 | 644 | 1/4 San Martín y 3/4 Junín |
| Hasta San Francisco y Salinas | 218 | 491 | 351 | 1/3 Junín y 2/3 Ayacucho |
| Hasta que solo queda Belgrano | 208 | 417 | 396 | Ayacucho, tramo final |
| **Suma de los cinco tramos** | **820** | **2.383** | **2.321** | 5.524 votos entre las tres listas |

Fuentes del recorrido. [La Reacción del 9, p. 9](https://www.biblioargentina.gob.ar/prensa-historica/LaReaccion/1916/04/LaReaccion19160409.pdf#page=9) trae 3.557 demócratas en el cuadro y 3.357 en el texto tras Renca. Se prefiere el cuadro porque la otra lectura retrocede frente a los 3.400 de [La Prensa del 9, p. 12](https://archive.org/details/LaPrensa_BuenosAires_19160409/page/n11/mode/1up) si vale el orden propuesto. La Nación del 9, p. 12, nombra Dolores y Larca, después Villa del Carmen, Naschel, San Martín, Guzmán y Paso Grande. El 10, p. 8, ubica Las Chacras, Santa Rosa, un topónimo dudoso y la primera de Merlo. [La Reacción del 11, p. 5](https://www.biblioargentina.gob.ar/prensa-historica/LaReaccion/1916/04/LaReaccion19160411.pdf#page=5) permite aislar el corte de Salinas. La Nación del 11, p. 10, sitúa el final de Ayacucho antes de Belgrano. [La Vanguardia del 11, p. 2](https://cehti.org/wp-content/uploads/2021/07/LV-Abril-1916.pdf#page=84) da la secuencia de localidades. El [índice puntano del censo de 1869](https://www.gensanluis.com/p/censo-1869.html) ubica Salinas y Corrales en Ayacucho, Nogolí en Belgrano, Dolores en Chacabuco y Guzmán en San Martín. Es una referencia geográfica anterior al comicio. Hay homónimos.

Se asigna a cada mención de localidad el mismo peso inicial. Es una aproximación al volumen, pues una localidad podía contener varias mesas. Se multiplica el peso relativo de cada lado izquierdo por 0,5, 1 o 2. En la segunda tanda mixta se prueba el nombre dudoso a ambos lados y sin contarlo. Con dos versiones de Renca, Dolores, Merlo y del corte previo a Belgrano se obtienen 16 × 3 × 27 = 1.296 combinaciones. No son observaciones independientes. Algunas lecturas son deliberadamente adversas.

### Calibración y resultados

Los [38 pares de Salta](salta_pares.csv) tienen el mismo número de colegio y los mismos sufragantes, 18.229 en total, antes de la complementaria. Se comparó la proporción radical entre los dos candidatos de referencia por categoría. En [58-D, p. 6](https://apym.hcdn.gob.ar/uploads/expedientes/pdf/58-d-1916.pdf#page=6) se tomaron Outes y Usandivaras. En [41-P, pp. 10–11](https://apym.hcdn.gob.ar/uploads/expedientes/pdf/41-p-1916.pdf#page=10) se tomaron Outes y Uriburu. Cada colegio pesa igual. Se calculan percentiles inclusivos interpolados de la diferencia absoluta. Campo Santo tiene una lectura tentativa en diputados. Con Echazú y Cornejo en diputados se obtiene otra referencia.

Trasladar esta variación a otras listas y a otra provincia es una hipótesis. Se eligió P95, **5,03 puntos**, para incluir una parte amplia de las diferencias sin depender de un único colegio. P90 da 2,01 puntos, el P95 con otros candidatos da 8,81 y el máximo del primer par da 10,16. El sesgo provincial se aplica al centro y se usa como ancho la diferencia absoluta salteña sin descontar su media.

La [tabla legislativa usada por el atlas](../../../mapas/mapa1916dip/dataset_1916.json) aporta proporciones departamentales. En [Cantón, p. 29 impresa, 13 del extracto](../../1916dip/canton_diputados_1916/canton_1916_diputados_tablas.pdf#page=13) hay lecturas incompletas. En San Martín los 438 populares salen por diferencia, frente a 629 demócratas. En Junín los 622 populares son estimados y los 544 demócratas provienen del cotejo con Lupu–Stokes. Se extrapola el perfil departamental a la parte observada. La incertidumbre de esas reconstrucciones no está incluida en los rangos.

En cada combinación se fija la UCR por volumen y se conserva la suma de las otras dos listas asignada a cada lado. Se permite intercambiar populares y demócratas dentro de cada bloque mixto, conservando los totales por fuerza en todos los cortes. El [escenario central](san_luis_calibrado.csv) minimiza en continuo la suma de diferencias cuadráticas frente a la cuota legislativa corregida, ponderadas por el tamaño de cada par. La corrección común se cancela en el punto central al imponer la suma provincial del tramo. Sí cambia las bandas. Se redondea por restos mayores y se comprueba la factibilidad entera. Para los extremos, una pasada hacia adelante y otra hacia atrás delimitan los repartos admisibles. Cada extremo puede corresponder a una combinación distinta.

| Tramo | UCR | UP | Dem. | Margen UP central | [Extremos P95](bandas.csv) |
|---|---:|---:|---:|---:|---:|
| Chacabuco desde Dolores | 129 | 557 | 549 | +8 | −188 a +112 |
| San Martín | 99 | 424 | 577 | −153 | −489 a −58 |
| Junín | 239 | 668 | 555 | +113 | −60 a +242 |
| Ayacucho | 353 | 734 | 640 | +94 | −90 a +203 |

**San Martín es el único primero estable en P95.** Con el par alternativo aún gana el demócrata por al menos 7. Con el máximo puede perder por 29. En P90 Junín queda popular en las 984 combinaciones compatibles y 312 son inviables. El [reparto previo por topónimos](san_luis_simulacion.csv) y sus [intercambios mínimos](sensibilidad.csv) se guardan como contraste sin calibrar. El tramo final de Ayacucho por sí solo favorece a los populares por 21 en La Reacción y 15 con el cierre de La Nación.

## Córdoba

[La Prensa del 7, p. 12](https://archive.org/details/LaPrensa_BuenosAires_19160407/page/n11/mode/1up) tras Minas da 18.405 y 6.564. Descontando los siete conocidos quedan **2.113 y 303** para Cruz del Eje. Con 524 u 824 en vez de 724 demócratas en Juárez Célman quedan 503 o 203. El [parte del 8, p. 5](https://archive.org/details/LaPrensa_BuenosAires_19160408/page/n4/mode/1up) da 30.619 y 11.419. Tras descontar el cierre anterior y seis departamentos quedan **304 y 66** para Río Seco. Marcos Juárez tiene una mesa faltante. Los acumulados socialistas son incompatibles. La lectura de La Vanguardia tras Río IV tampoco permite encadenar limpiamente los totales. La columna demócrata daría −577 tras descontar Río Primero y Río Segundo.

[Comparación con diputados](cordoba_pares.csv) sobre las dos listas principales. Los residuos se apartan 23,38 y 24,43 puntos de Cantón frente a 8,00 de máximo en 21 unidades comparables. Se excluyeron General Roca y Juárez Célman por dato compartido. Las diferencias también pueden reflejar voto nominal, candidaturas y lecturas dudosas. **Se conserva solo la hipótesis de ventaja radical.**

[Control](controles.csv) con La Nación del 11, p. 10. De 46.091 y 20.037 se resta el corte del 8. Al ocultar cada uno de los diez departamentos posteriores se obtiene siempre el mismo error de +123 y −114. Cambia el ganador de Sobremonte. El resultado de nueve aciertos sobre diez comparte ese error. Como contraste independiente, La Nación del 5, p. 11, permite restar el cierre tras la primera sección de Rosario de la Frontera y la segunda sección informada por separado. La Caldera da 119 y 217 frente a 119 y 216 del acta de Salta.

## San Juan y Santiago del Estero

- [La Reacción del 7, p. 5](https://www.biblioargentina.gob.ar/prensa-historica/LaReaccion/1916/04/LaReaccion19160407.pdf#page=5) tras 9 de Julio menos La Prensa del 6, pp. 12–13, deja 181 radicales, 203–209 de Concentración y 15 socialistas, con una posible mesa de Santa Lucía. [Descontar una mesa media](nueve_de_julio.csv) da 127, 102–108 y 9. El ganador cambia según el descuento.
- La Prensa del 7, p. 12, y La Nación del 7, p. 10, dejan a Concentración adelante en el grupo de 25 de Mayo, Angaco Sud y Albardón. Las lecturas de los dígitos se emparejan como en el CSV. En Angaco Norte se contradicen los acumulados y el relato favorable a la UCR en [La Prensa del 8, p. 6](https://archive.org/details/LaPrensa_BuenosAires_19160408/page/n5/mode/1up) y La Nación del 8, p. 10. La referencia de esta última a Valle Fértil se toma con reserva porque también incluye a Iglesia, donde el desglose de La Prensa favorece a la UCR. Para Ullum falta un corte.
- En Santiago, [La Prensa del 9, p. 12](https://archive.org/details/LaPrensa_BuenosAires_19160409/page/n11/mode/1up) y La Nación del 9, p. 13, mezclan Aguirre y Atamisqui con Capital. La Nación del 10, p. 8, señala una ventaja de ocho votos radicales en ocho mesas urbanas de La Banda. Los partes del 12, 20 y 21 permiten distinguir las complementarias de la rectificación del cierre provincial. Ningún saldo se distribuye entre departamentos.

## Reproducción

Desde la raíz ejecutar `python transcripciones/1916presi/estimaciones_partes/visor.py` para regenerar todo con Shapely y la caché del atlas. Ejecutar `python transcripciones/1916presi/estimaciones_partes/verificar.py` para 24 controles independientes por programación lineal con SciPy. Los cálculos solos se regeneran con `calibrar.py` y la biblioteca estándar.

Los [cortes nuevos](cortes.csv) y los [anteriores](../revision_13dic/cortes_adicionales.csv) usan fecha de publicación de abril de 1916. [Diferencias](diferencias.csv) registra también controles fallidos. Cada blanco indica dato ausente. CON identifica Unión Popular en San Luis, Concentración en San Juan y Unión Democrática en Santiago. PDP identifica demócratas o progresistas según el distrito. Los recortes de La Nación se conservan localmente en `_local/crl1916/crops/`. Ver también el [inventario de remisiones y expedientes](../apym_1916/LEEME.md).
