# Senado con el sistema de EE. UU. (4-nov-2026)

Pedido del usuario: dos senadores por provincia (48), elegidos de a uno por mayoría simple, con mandatos de
seis años y tres clases escalonadas (16 bancas por turno). Sin banca de minoría.

- `python analisis/senado_eeuu/tablas.py`: lee las tablas de senadores y diputados de 2021, 2023 y 2025 de los
  artículos de la Wikipedia (`datos/wikileg/wleg<año>.txt`, escrutinio definitivo) → `tablas.json`.
- `python analisis/senado_eeuu/calcular.py`: bloques, ganadores y totales → `resultado.json`.

## Método
- Cada provincia conserva su turno real de senadores (2021, 2023 o 2025) y suma otro, para que cada clase
  tenga 16. En el turno real se usa su elección de senadores; en el agregado, que no eligió senadores, su
  elección de **diputados nacionales** de ese año (aproximación).
- Dos rotaciones del turno agregado: A = el siguiente (2021→2023→2025→2021), B = el anterior.
- El Senado real de comparación son las 72 bancas que salieron de esas tres elecciones (2 + 1 por provincia),
  contadas por la lista con que se eligieron, no por el bloque en que se sientan hoy.
- Bloques: Peronismo (FdT, UxP, Fuerza Patria y los PJ provinciales de 2025, Frente Cívico por Santiago),
  La Libertad Avanza (con sus alianzas provinciales; Jujuy 2023 «Partido Renovador Federal», como lo rotula la
  Wikipedia), Juntos por el Cambio (Cambia Mendoza, ECO + Vamos Corrientes 2021, Juntos por Entre Ríos, Unión
  por San Luis…), Provincias Unidas / peronismo federal (Hacemos, Vamos Corrientes 2025) y Provinciales (FRC,
  MPN, Por Santa Cruz).

## Bloques actuales
Pedido del usuario: contar con los bloques de hoy (senado.gob.ar, «agrupados por bloques» y «listado por
provincia», consultados el 4-nov-2026), no con la lista por la que entró cada uno.
- Turno real (elección de senadores): la banca va al bloque de quien encabezó la lista ganadora (`CABEZA`):
  Chaco 2025 → Godoy (LLA), Chubut 2021 → Cristina (Frente PRO, la banca de Torres), La Pampa 2021 →
  Kroneberger (UCR), Córdoba 2021 → Juez (LLA), Catamarca 2021 → Corpacci (Justicialista), Tucumán 2021 →
  Manzur (Justicialista), Jujuy 2023 → Atauche (LLA).
- Turno agregado (diputados): la fuerza ganadora va al bloque donde se sientan hoy los senadores de esa fuerza
  en la provincia: peronismo de Corrientes → Provincias Unidas (Espínola), de San Luis → Justicia Social
  Federal (Salino), Tucumán Primero → Convicción Federal (Jaldo), Vamos Corrientes → UCR, JxC de Capital,
  Chubut, Entre Ríos y Misiones → Frente PRO, de Córdoba → LLA, el resto de JxC → UCR. MPN y Juntos Somos Río
  Negro ganan en 2021 pero hoy no tienen senadores.

## Resultado
| Bloque actual | Senado hoy (72) | EE. UU. A (48) | EE. UU. B (48) |
|---|---|---|---|
| Justicialista | 22 | 17 | 16 |
| La Libertad Avanza | 21 | 17 | 15 |
| UCR | 10 | 4 | 8 |
| Frente PRO | 3 | 3 | 3 |
| Convicción Federal | 3 | 0 | 1 |
| Frente Cívico por Santiago | 2 | 2 | 2 |
| Provincias Unidas | 2 | 1 | 0 |
| Movimiento por Misiones | 2 | 1 | 1 |
| Movere Santa Cruz | 2 | 1 | 1 |
| Justicia Social Federal | 1 | 0 | 1 |
| Despierta Chubut, Independencia, La Neuquinidad, Primero los Salteños | 1 c/u | 0 | 0 |
| MPN / JSRN (sin bloque hoy) | 0 | 1 + 1 | 0 |

Ganadores muy parejos (margen menor a un punto): Chaco 2025, San Juan 2023, Río Negro 2025, Chubut 2025,
Buenos Aires 2025 (diputados), La Rioja 2025, Santa Cruz 2025, San Luis 2021. El provisorio de San Juan 2023
daba ganador a LLA; el definitivo, a UxP.

## Porcentajes y comparación (13-nov-2026, pedido del usuario)
`figuras.py` (venv de Mosaic) pone el % de bancas en la leyenda de cada rotación (sobre 48, redondeo a la
mitad hacia arriba: 3/48 = 6,3 %) y genera `img/comparacion.png`: % de bancas por bloque actual en el Senado
real (72) contra las rotaciones A y B (48). Los cuatro monobloques de una banca sin lugar en A ni B (Despierta
Chubut, Independencia, La Neuquinidad, Primero los Salteños) van juntos en «Otros».
Después (mismo día, pedido del usuario): cada figura de rotación lleva debajo del hemiciclo proyectado (48) el
del Senado real de hoy (72, 5 filas), ambos con bancas y % en la leyenda. Colores nuevos para los monobloques:
La Neuquinidad #4db6ac, Despierta Chubut #8d6e63, Primero los Salteños #c2185b, Independencia #3949ab.

## Por interbloque, estética Ink (13-nov-2026, pedido del usuario)
`figuras.py` rehecho: cuenta por **interbloque** según el infobox de «Senado de la Nación Argentina» en la
Wikipedia (13-nov-2026): Popular 25 = Justicialista 22 + Frente Cívico por Santiago 2 + Justicia Social Federal 1;
Impulso País 7 = Frente PRO 3 + Provincias Unidas 2 + Despierta Chubut 1 + Independencia 1; LLA 21, UCR 10,
Convicción Federal 3, Movimiento por Misiones 2, Movere por Santa Cruz 2, Primero los Salteños 1, La Neuquinidad 1.
Cada figura: hemiciclo EE. UU. (48) junto al real (72), una tabla (bancas, %, diferencia en puntos) en lugar
de las leyendas y los tres mapas. Estética Ink del índice (papel #fdfdfb, tinta, reglas finas, acento turquesa);
Segoe UI porque Epilogue no está instalada. `comparacion.png` ya no se genera (la tabla la reemplaza).
| Interbloque | Hoy (72) | A (48) | B (48) |
|---|---|---|---|
| Popular | 25 (34,7 %) | 19 (39,6 %) | 19 (39,6 %) |
| La Libertad Avanza | 21 (29,2 %) | 17 (35,4 %) | 15 (31,3 %) |
| UCR | 10 (13,9 %) | 4 (8,3 %) | 8 (16,7 %) |
| Impulso País | 7 (9,7 %) | 4 (8,3 %) | 3 (6,3 %) |

## Senado con el sistema de España (13-nov-2026, pedido del usuario)
`python analisis/senado_eeuu/espana.py` → `resultado_espana.json`; `figuras.py` → `img/espana_<año>.png`.
4 senadores por provincia (96, mayoría 49), todos el mismo día, voto limitado a 3: con voto de lista, 3 al primero
y 1 al segundo. Como en España se vota junto con el Congreso, se usa la elección de diputados nacionales (2023 y
2025, las 24 provincias). Sin los senadores que designan los parlamentos autonómicos. Fuerzas → bloque actual con
las reglas de `calcular.py` (p. ej. UxP de Corrientes → Provincias Unidas por Espínola), más Frente Unidos Podemos
(PJ de Chubut) → Justicialista y Despierta Chubut; de ahí al interbloque.
| Interbloque | Hoy (72) | España 2023 (96) | España 2025 (96) |
|---|---|---|---|
| Popular | 25 (34,7 %) | 43 (44,8 %) | 32 (33,3 %) |
| La Libertad Avanza | 21 (29,2 %) | 32 (33,3 %) | 52 (54,2 %, mayoría propia) |
| Impulso País | 7 (9,7 %) | 9 (9,4 %) | 3 (3,1 %) |
| UCR | 10 (13,9 %) | 6 (6,3 %) | 3 (3,1 %) |
Primeros muy parejos en 2025: Buenos Aires (0,33), Chubut (0,34), La Rioja (0,44), Santa Cruz (0,47), La Pampa,
Corrientes y Chaco (menos de 2 puntos); en 2023, San Juan (0,26) y Río Negro (1,85).
