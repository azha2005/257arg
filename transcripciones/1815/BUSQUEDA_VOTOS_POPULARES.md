# Búsqueda de votos populares 1810-1821 en fuentes en línea (19-nov-2026)

Pedido del usuario: buscar en todos los tomos en línea dónde puede haber votos populares y cargar lo que aparezca, con
prioridad para el voto popular y lo más desagregado posible (ciudad de 1815 por parroquia). Todo lo cargado fue leído a ojo
sobre la imagen escaneada, no sobre el OCR (que falla en varias cifras: ver la columna `nota`).

## Con datos (cargados)

| Fuente (Internet Archive) | Qué trae | Archivo |
|---|---|---|
| DHA t. VIII, *Sesiones de la Junta Electoral* (`sesionesdelajunt00buen`) | actas primarias de campaña de julio-agosto de 1815 con votos por candidato; escrutinio de la ciudad (16-ago); boletas de los 23 electores; diciembre de 1815 (San Pedro, Baradero, Luján, San Vicente, Chascomús); credenciales de diciembre de 1816 | `mesas_1815.csv`, `votos_mesa_1815.csv`, `escrutinio_ciudad_1815.csv`, `boletas.py`, `otras_votaciones_1815.csv` |
| G. F. Rodríguez, *Historia de Alvear*, t. II, 1913, pp. 469-472 (`tomo-segundo-historia-de-alvear-…-1913`) | **votantes por departamento de la ciudad, 19 de abril de 1815** (186, 97, 106 y 265, de los registros originales de los papeles de Carranza), presidentes, sedes y nombres de votantes; los 12 electos | `ciudad_departamentos_1815.csv` |
| *Gaceta de Buenos Aires* 9-dic-1815 (t. IV, `gacetadebuenosai04acad`, pp. 131-132) y *El Censor* (Biblioteca de Mayo t. VIII) | electores del Cabildo votados 28-30 de noviembre de 1815, 12 con votos | `listas_ciudad_1815_1821.csv` |
| *Gaceta* 17-feb-1816 (`gazetadebuenosay00unkn_56`, p. 174) | asamblea del 13 de febrero en San Ignacio: comisión reformadora del Estatuto (5) y de Vigilancia (3), con votos | ídem |
| *Gaceta* 7-dic-1816 (t. IV, p. 346) | electores del Cabildo para 1817, 12 con votos | ídem |
| *Gaceta* 6-dic-1817 (t. V, `gacetadebuenosai05acad`, p. 202) | electores capitulares para 1818, 12 con votos (1.151 a 1.310) | ídem |
| *Gaceta* 20-dic-1820 (`gazetadebuenosay00unk_3fi`, p. 150) | electores del bando del 9 de diciembre, 12 con votos, «472 sufragios» | ídem |
| *Gaceta* agosto de 1821 (t. VI, `gacetadebuenosai06acad`, p. 321) | 12 electos para aumentar la representación, con votos | ídem |

## Sin desagregación por parroquia ni por departamento

- **Agosto de 1815 (Congreso)**: el t. VIII (p. LXIII) dice que no se conservan las listas de agosto y que el acta del 16
  solo da el cómputo de la ciudad entera. La ciudad no votaba por parroquia sino en cuatro departamentos (bando del 12 de
  agosto); el desglose más bajo que existe para 1815 es el de abril (votantes por departamento, sin votos por candidato).
- Los registros originales de abril (nombres de cada votante) estaban en los papeles de Adolfo P. Carranza; Rodríguez
  publica solo una parte de los nombres. Buscar el original (Museo Histórico Nacional o AGN) queda pendiente.
- El texto completo del bando del 12 de agosto (Registro Nacional I, n.º 807) no está en Internet Archive; la búsqueda en
  Google Books quedó cortada por exceso de pedidos (HTTP 429).

## Sin datos o ausentes

- Ausentes de Internet Archive: *Gaceta* t. II-III (1811-1813), *Acuerdos del Extinguido Cabildo* serie IV, Ravignani
  (*Asambleas constituyentes*), la elección de septiembre de 1811 (Chiclana).
- Revisados sin votos: *El Redactor del Congreso*, Registro Oficial de 1821, *Archivo de San Martín* (12 vol.), *Revista del
  Archivo*, Carranza 2.ª serie t. 5, *Acuerdos* serie III (t. V-VII), Biblioteca de Mayo (I-XIX).
- 1.328 números sueltos de la *Gaceta* en Internet Archive pasados por un detector de listas: ninguna lista nueva fuera de
  las de arriba.
