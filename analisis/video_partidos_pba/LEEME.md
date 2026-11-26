# Video: los quiebres de los partidos de Buenos Aires (1869-2022)

`partidos_pba_1869_2022.mp4` (1920 × 1080, 30 fps, 61 s). Pedido del usuario, 10-nov-2026.

- `preparar.py` (venv de Mosaic): lee los SHP de `geometria/Base deptos 1869-2022/` (1869, 1895, 1914, 1947, 1960, 1970, 1980, 1991, 2001, 2010 y 2022 INDEC), decodifica los nombres del DBF a mano (los SHP mezclan UTF-8 y cp1252) y escribe `video/src/datos.json`.
- Partido nuevo: unidad que no continúa a ningún partido del censo anterior. Continuador de cada partido viejo = el del mismo nombre o, si no hay, el que le toma más superficie (así los cambios de nombre no cuentan como nuevos). Madre = partidos del censo anterior que le ceden superficie.
- Es lo que dicen los SHP censales, no las leyes de creación: un partido creado entre censos aparece en el censo siguiente, y algunas unidades del SHP de 1869 agrupan partidos (p. ej. Olavarría figura «saliendo» de Tapalqué en 1895).
- Video: `cd video && npx remotion render src/index.ts PartidosPBA ../partidos_pba_1869_2022.mp4`. Estudio: `npx remotion studio`.
