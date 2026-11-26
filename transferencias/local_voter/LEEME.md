# Ponderación espacial para los Sankeys del proyecto

Mantendría el RxC actual como estimador principal y usaría la variante espacial como prueba de sensibilidad. El ajuste espacial más amplio reduce el error promedio de **2,324 a 2,312 puntos porcentuales** en 20 cruces. En Santa Cruz y Chubut el signo de la diferencia cambia entre las dos particiones geográficas de prueba. Los promedios sin elección de origen también alcanzan o superan al RxC en estos cruces de gobernador. Eso limita la lectura de los flujos, aun cuando sus márgenes provinciales ajusten bien.

## Qué se probó

*The Local Voter* estudia cómo el contexto, los errores espacialmente dependientes y la agregación pueden sesgar la inferencia ecológica. Su corrección geográficamente ponderada recurre a un modelo autorregresivo espacial semiparamétrico en ejemplos con tablas 2 × 2. El piloto aplica la idea de dar más peso a las unidades cercanas a las matrices RxC del proyecto, con probabilidades entre cero y uno y filas de suma uno. Para cada zona reservada, estima B con pesos wᵢ × exp[−(dᵢ/h)²], donde wᵢ es el padrón de destino y dᵢ es la distancia al centro de la zona. La penalización encoge los logits locales hacia el ajuste provincial de entrenamiento. [Calvo y Escolar, *The Local Voter*](https://doi.org/10.1111/1540-5907.00013)

- **Partición.** Cinco zonas por cercanía en coordenadas proyectadas, con dos particiones deterministas. Cada bloque se predice con los otros cuatro. La regularización del RxC de referencia se elige dentro de los datos de entrenamiento. El piloto usa una matriz local por bloque de prueba y mantiene el mismo ajuste provincial como centro para ambos anchos.
- **Comparaciones.** RxC provincial de la misma familia que el visor provincial, media de destino provincial sin voto de origen, media espacial sin voto de origen, y RxC espacial con dos anchos. Los anchos son los percentiles 25 y 50 de las distancias a las unidades de entrenamiento de cada bloque. Los pesos normalizados para el ajuste tienen media 1. El mínimo de penalización del modelo local es 0,0001 por unidad de entrenamiento.
- **Alcance.** Se cubrieron siete distritos en algún cruce. Los padrones se ponderan dentro de cada cruce. Al resumir, cada distrito × par aporta lo mismo, aun si comparte elecciones con otro cruce. Santa Fe 2023→2025 y tres casos de 2019→2023 quedaron fuera por falta de unidades con geocódigo directamente comparable. Santa Fe 2023→balotaje conserva el 76,85 % del padrón comparable después del empalme cartográfico. La prueba usa circuitos y localidades observados. Los centros de población de los radios sirven para localizar unidades existentes en el modelo.

## Resultados fuera de muestra

RMSE de las participaciones sobre padrón, en puntos. El promedio de cada fila nacional es la media de los RMSE distritales de esa fila.

| Cruce | Casos | Media provincial | RxC provincial | RxC espacial 25 | RxC espacial 50 |
|---|---:|---:|---:|---:|---:|
| Presidente 2019 → presidente 2023 | 4 | 4,564 | 2,424 | 2,322 | 2,348 |
| Presidente 2023 → balotaje 2023 | 7 | 5,417 | 1,311 | 1,317 | 1,314 |
| Presidente 2023 → diputados 2025 | 6 | 4,385 | 2,821 | 2,865 | 2,831 |
| Chubut, gobernador → diputados | 1 | 3,265 | 3,273 | 3,396 | 3,260 |
| Santa Cruz, gobernador por lema → diputados | 1 | 3,334 | 3,531 | 3,539 | 3,542 |
| Santa Cruz, gobernador por candidatura → diputados | 1 | 3,334 | 3,868 | 3,823 | 3,850 |
| **Media de los 20 casos** | 20 | 4,621 | 2,324 | 2,323 | 2,312 |

El ancho más amplio mejora el error en 12 de 20 cruces sobre el padrón. Entre votos positivos, mejora 16 de 20, con un cambio medio de 3,618 a 3,596 puntos. El mayor beneficio promedio aparece en presidente 2019 → 2023. Los tres casos de gobernador aportan poca evidencia a favor de un cambio general. El poder de predecir participaciones territoriales es una prueba del ajuste agregado. La validez de cada transferencia individual requeriría datos conjuntos o una referencia independiente.

## Uso para el proyecto

El procedimiento alcanza para comparar dónde agrega capacidad predictiva una matriz que varía en el espacio. Conviene exigir una mejora que se repita con diferentes bloques y elecciones, y controlar cuánto se mueven las celdas importantes. Si se geolocalizan radios por reparto de circuitos, la validación y cualquier ajuste se hacen al nivel observado. Replicar un circuito en decenas de radios no aporta observaciones independientes.

La base del port está bien como estimador ecológico penalizado, con las reservas documentadas en la auditoría anterior. En particular, los dos riesgos que conviene vigilar por separado son el margen derecho estimado y la sensibilidad a la categoría de referencia. El uso de una corrección geográfica no resuelve esos dos puntos por sí solo. [Auditoría matemática de la implementación](../provinciales/PATAGONIA_2023_2025.md#auditoría-matemática)

Ejecutar `python transferencias/local_voter/evaluar.py` con la venv de Mosaic. [Resultados por cruce y métrica](resultados.csv) · [Errores por bloque y semilla](bloques.csv) · [Cobertura](cobertura.json)
