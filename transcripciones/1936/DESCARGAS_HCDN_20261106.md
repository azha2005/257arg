# HCDN 1936: ampliación del 6 de noviembre de 2026

El usuario precisó el alcance: **electorales y antecedentes**, no los 2.437 expedientes de todos los temas que el catálogo devuelve para 1936.

## Resultado

- **56 PDF nuevos, 460 páginas, 517.101.724 bytes (unos 517 MB)**. Primero se completaron los doce archivos pequeños omitidos en el sondeo anterior; luego se descargaron los 44 PDF nuevos seleccionados mediante el catálogo.
- Colección local: **230 PDF** en `expedientes_hcdn/`.
- Se reunieron **614 fichas distintas** mediante búsquedas por materia y comisión. Se seleccionaron **181**: **157 tienen PDF local** y **24 no presentan enlace de PDF en el catálogo**. Se conservaron también los 433 descartes por materia, para hacer revisable el recorte.
- Los 44 enlaces nuevos de la selección se descargaron: **no queda ninguno pendiente de esa cola**. Eso no significa que todos los fondos históricos de la HCDN estén digitalizados o que no existan otros localizadores.
- Se validaron cabecera PDF, apertura, páginas y **SHA256 de los 56 archivos nuevos**. No se transcribieron íntegramente las 460 páginas ni se incorporaron nuevos resultados al atlas.

## Archivos de consulta

| Archivo | Uso |
|---|---|
| [inventario_electoral_hcdn.csv](inventario_electoral_hcdn.csv) | Las 181 fichas seleccionadas: síntesis, fechas, páginas del catálogo, URL real y estado local. |
| [indice_nuevos_hcdn_20261106.csv](indice_nuevos_hcdn_20261106.csv) | Los 56 PDF nuevos: páginas reales, tamaño, hash y señales del OCR. **El OCR es un localizador, no certifica tablas ni su ausencia.** |
| [pendientes_digitalizacion_hcdn.csv](pendientes_digitalizacion_hcdn.csv) | Las 24 fichas seleccionadas sin PDF enlazado. No se probaron reiteradamente URLs supuestas. |
| [catalogo_electoral_1936.json](catalogo_electoral_1936.json) | Las 614 fichas reunidas, con metadatos y referencias a las páginas HTML originales guardadas. Incluye falsos positivos. |
| [descartes_catalogo_hcdn.csv](descartes_catalogo_hcdn.csv) | Exclusiones por tema: electricidad, títulos profesionales, diplomacia, pensiones, etc. |
| [descargas_hcdn.jsonl](descargas_hcdn.jsonl) | Registro de las peticiones: fecha UTC, URL, código, tamaño y hash cuando corresponde. |
| [CONTROL_DESCARGAS_20261106.json](CONTROL_DESCARGAS_20261106.json) | Totales y controles finales. |
| [plan_descarga_electoral_20261106.json](plan_descarga_electoral_20261106.json) | La cola original de los 44 enlaces nuevos, conservada antes de actualizar sus estados. |

## Pistas principales para seguir leyendo

Estas son fuentes recuperadas o localizadores prioritarios, **no una declaración de que contengan nuevas series departamentales completas**.

- **294½-D**, archivo [294_1_2-d-1936.pdf](expedientes_hcdn/294_1_2-d-1936.pdf), **112 páginas**: Castex remite documentación electoral de Buenos Aires. P3 autentica el anexo de la Orden del Día 3; p15 contiene su sumario. Se localizaron testimonios y denuncias por partidos/mesas, remisiones a juzgados y anexos impresos. P89 contiene una estadística histórica de mesas anuladas de 1912–1934; p105 reproduce cómputos provinciales por candidato. Los listados de nombres y matrículas de pp99/101/105 no son tablas de votos por partido territorial. La revisión fue focal, no integral.
- **92-AA**, [92-aa-1936.pdf](expedientes_hcdn/92-aa-1936.pdf), **20 páginas**: pedido del acta de mesa155 de Guaymallén y documentación del registro electoral. P5 condiciona el envío de copia al examen del distrito por la comisión. Se observaron padrones y un formulario de acta sin completar en p19; no adjudicar votos desde nombres del padrón. **109-AA**, seis páginas, conserva otro tramo de ese trámite.
- **98-AA**, doce páginas: testimonios de telegramas relativos a San Andrés de Giles. El OCR localiza denuncias sobre coacción al voto; revisar imágenes antes de citar literalmente. **65-AA** pide las actas de Rosario y menciona su agrupación en tres legajos. **66-AA/70-AA** solicitan el resultado de mesa11 de General Villegas, pero sus PDF descargados tienen solo dos páginas: la descripción de lo solicitado no prueba que la respuesta esté adjunta.
- **4-P**, ocho páginas: documentación retenida por la Junta de Buenos Aires. **5-P**, 47 páginas: impugnación del diploma de Ravignani; el OCR identifica un extenso anexo de controversia universitaria, que no debe confundirse con cómputos electorales.
- **72-P**, ocho páginas: protesta del Partido Comunista sobre su exclusión de las actividades preelectorales y electorales. **147-D**, cuatro páginas: proyecto de anulación de los comicios de Corrientes. **196-PE**, diez páginas: informes sobre leyes electorales y cuestiones conexas de Santa Fe. **821½-D**, cuatro páginas, archivo `821_1_2-d-1936.pdf`: propuesta sobre adopción de la ley nacional de elecciones en Santa Fe.
- Los doce faltantes pequeños iniciales fueron examinados visualmente en sus **32 páginas**: ver [REVISION_FALTANTES_20261106.md](REVISION_FALTANTES_20261106.md). Destacan 119-D (facultades investigadoras sobre diplomas de Santa Fe) y 120-D (nulidad de la elección bonaerense), sin tabla territorial de votos identificada en ese sondeo.

## Fichas sin PDF especialmente prometedoras

- **8-P-1936**, 47 páginas según catálogo: pedido radical de rechazo de los diputados bonaerenses de la mayoría; remisión a Orden del Día3/1936.
- **28-PE-1936**, 12 páginas según catálogo: informe del comisionado nacional sobre Buenos Aires y antecedentes, con mención de **24 legajos** más otros dos descriptos por el catálogo. La ficha ubica el expediente en caja2.
- **61-AA-1936**, 21 páginas según catálogo: devolución de registros remitidos por la Junta de Santa Fe. **82-AA**: padrones/actas de Rosario.
- **58-AA/84-AA**, Junín; **67-AA**, denuncias y telegramas; **100-AA**, Chivilcoy. Ver el inventario completo de pendientes.

«Sin PDF enlazado» describe el estado observado del catálogo; no significa que el documento no exista en el archivo. No se intentó sortear ese estado mediante variantes de URL o consultas repetidas.

## Descarga prudente y reproducibilidad

Se usó un solo cliente y una identidad estable, **una petición a la vez**, con separación mínima de **12 segundos** entre inicios de solicitudes. Se reutilizaron los PDF y HTML locales; no hubo barrido de miles de números posibles. Los números fraccionarios se guardaron usando la URL efectivamente enlazada, que difiere del identificador visible del catálogo.

El registro del cliente contiene **111 respuestas200** y **un404 de `/robots.txt`**; no hubo403 ni429 en ese lote. La herramienta externa de consulta web había recibido un403 en la portada, pero las consultas y descargas públicas del cliente directo respondieron normalmente. No se rotaron User-Agent, IP ni cookies para insistir sobre una respuesta bloqueada.

`descargar_hcdn.py` y los consultores detienen el lote ante403/429 y dejan una **pausa persistente**, conservando `Retry-After`. Reejecutar no elimina esa pausa. Dos comprobaciones sin red verificaron ese comportamiento para403 y429; sus códigos simulados no forman parte del registro real. También hay freno por poco espacio disponible y validación de PDF antes de renombrar la descarga temporal.

Scripts:

1. `catalogar_hcdn.py --consultas consultas_catalogo.json`: reutiliza las páginas guardadas y consulta solo las faltantes.
2. `seleccionar_catalogo.py`: regenera el inventario y la cola de enlaces seleccionados aún no guardados. La cola final está vacía.
3. `descargar_hcdn.py --cola cola_electoral_hcdn.json --max-pedidos 100 --intervalo 12`: descarga secuencialmente sin volver a pedir archivos existentes.
4. `analizar_descargas.py`: valida hashes y regenera índice/controles. Las cifras de páginas del PDF pueden superar las del catálogo por reversos y hojas adicionales.

Las rutas de argumentos relativas se resuelven desde el directorio de ejecución; ejecutar desde la raíz del proyecto y anteponer `transcripciones/1936/` a scripts y archivos de cola. **No ejecutar simultáneamente dos clientes contra la HCDN.** No se modificaron atlas, cifras publicadas ni transcripciones anteriores, ni se hizo commit o publicación.
