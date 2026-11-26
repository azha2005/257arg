# Pósters del relevamiento 1809-1870

Pedido del usuario (26-nov-2026): mapear lo mapeable de `transcripciones/1809_1870_relevamiento/` en el estilo del póster de 1827
(`mapas/mapa1827/atlas_1827_poster.html`, plantilla de los atlas nacionales). Primero la lista A (diez elecciones con cifras
por unidad), después el bloque B.

Código compartido:
- `comun/poster_historico.py`: generaliza `mapas/mapa1827/poster_1827.py`. Unidades en lon/lat, modos en el formato de la
  plantilla, recuadros, claves de estados (sin dato, sin elección, rayados), panel de barras en la columna izquierda (`side`,
  uno o varios bloques), selector de año en lugar de pestañas (`selector=`), caja del año por modo (`year`).
- `comun/geo1869.py`: departamentos del censo de 1869, parroquias de 1864 y de 1829, partidos bonaerenses agrupados
  (`ba_unidades`), nombres de época a partidos de 1869 (`partido_1869`, tabla `comun/alias_partidos_bsas.csv` con criterio) y
  asignación por vecindad de partidos posteriores (`vecindad`, como en 1827).

Se corren con el venv de Mosaic:
`"C:/Users/JC/Desktop/Escritorio 26/mosaic_python-main/.venv/Scripts/python.exe" mapas/<carpeta>/build_<clave>.py`.
Cada uno escribe `atlas_*.html`, `dataset_*.json` y `CONTROL_*.json` (cierres contra los totales impresos).

## Lista A

| Póster | Elección | Qué muestra | Reservas |
|---|---|---|---|
| `mapa1870er/atlas_1870er.html` | Entre Ríos, diputados nacionales 1870 (Schmit) | GANÓ, participación (votantes/Registro Cívico), inscriptos/ciudadanos | 13 de 14 departamentos: Nogoyá no figura (beige). Concordia tiene más votantes (1.006) que inscriptos (1.002): gris en PART. Registro impreso 10.890, filas 10.870 |
| `mapa1870lr/atlas_1870lr.html` | La Rioja, diputados nacionales 1-ene-1870 (acta 6-D-1870) | Fórmula ganadora (Luna y S. de la Vega / Granillo y Barros), votantes al menos | Fórmulas inferidas por coincidencia de votos; % sobre nombres votados (dos por boleta). Costa Alta y Villa Argentina sin fila (beige) |
| `mapa1859cba/atlas_1859cba.html` | Córdoba, primaria presidencial sep-1859 | Bando vencedor y sus votos | El cuadro solo da los votos del vencedor: sin %. Santa Rosa, «2° idem» y Chañar identificados por estimación (rayados; `identificacion_deptos_1859.csv`). Contrarios: 3.584 impreso, 3.358 suma. Minas, San Justo y Unión beige |
| `mapa1856/atlas_1856.html` | Ciudad, representantes 30-mar-1856 (El Nacional) | Lista Blanca contra Amarilla: todas las mesas y solo las regulares | Balvanera rectificada (194/267): las regulares suman 860 a 1.297, el subtotal impreso 933 a 1.224. Colegio = Catedral al Sur (genealogía de 1829), Santa Lucía = Barracas al Norte (estimado). Catedral al Norte sin cifras |
| `mapa1853/atlas_1853.html` | Buenos Aires, Sala de Representantes 8-sep-1853 | Parte de los votos del electo en cada sección; ciudad con la Lista del Pueblo | Sin bandos en la campaña. 8.ª y 11.ª sin cifras (rayadas), 13.ª vacante, 14.ª no elegía. Composición: La Tribuna + Galimberti (`secciones_1853.csv`). Partidos posteriores por vecindad (rayados); fuera de la frontera aproximada, en gris |
| `mapa1866/atlas_1866_marzo.html` | Ciudad, provinciales 25-mar-1866 | Exceso de votos del club ganador por parroquia | Solo excesos, no votos (706 impreso, filas 704; 592). Barracas al Norte y San Miguel beige. Las cifras por candidato de la ciudad son un recuento parcial: no se usan |
| `mapa1866/atlas_1866_julio.html` | Convención Constituyente 22-jul-1866 | Club Libertad contra disidentes por parroquia y partido | Impreso 1.869 a 231, filas 1.860 a 204. Belgrano «mista» sin cifras, San Nicolás 17 a 17 (empate), diez sin elección |
| `mapa1823/atlas_1823.html` | Ciudad, 3.ª Legislatura ene-1823 (El Argos 7) | Votantes al menos (electo más votado) y dispersión entre los doce | Solo electos: sin listas ni %. Cinco electos no cierran entre parroquias y total impreso (Alagón +14, Lezica +10, Rodríguez +30, Arroyo −1, Aguirre −50) |
| `mapa1868ba/atlas_1868ba.html` | Campaña de Buenos Aires, diputados nacionales 1-ene-1868 | Lista votada (unánime) y votos por partido | Doce partidos con cifras (Azul y San Isidro con variantes), seis sin elección, Arrecifes sin resultado. Grafías de Romero normalizadas |
| `mapaBA1815_1860/atlas_ba1815_1860.html` | Votantes de la campaña 1815-1860 (Galimberti, cuadros 1, 7 y 8) | Votantes por partido, con selector de año | Celdas unificadas rayadas; rangos de la sección XII por el orden del cuadro; sin datos beige, sin elecciones gris rayado. Cada año cierra exacto con su total impreso |

## Bloque B

| Póster | Elección | Qué muestra | Reservas |
|---|---|---|---|
| `mapa1862_1870dip/atlas_1862_1870dip.html` | Diputados nacionales por provincia, 1862-1870 (escrutinios HCDN) | Votantes, al menos (votos del propietario más votado), con selector de año | Voto por nombres, sin listas ni %. Si hay varias elecciones en el año pinta la no anulada con más votos; las demás van en la ficha. Solo anulada: rayado. Entre Ríos y La Rioja 1870 de sus cuadros por departamento |
| `mapa1824/atlas_1824.html` | Buenos Aires, Congreso Nacional 28-mar-1824 (El Argos 21, 22 y 34) | Lista preponderante en cada mesa, sin cifras; hemiciclo de las 37 mesas | Cualitativo. Aspecto del póster de 1827 (pedido del usuario): frontera de 1822 del mapa escolar georreferenciado (`geo1869.frontera_bsas("1822")`), afuera en gris con línea punteada, recuadros de alrededores y de las parroquias de 1829. Cada mesa lleva sus partidos de 1869; los posteriores, al sur del Salado a Monsalvo y los demás por vecindad dentro de su sección de 1827 (`asignacion_1869_1824.csv`). Pilar, Capilla del Señor y Fortín de Areco anuladas (rayadas). Torta con el más votado de cada lista y sus totales debajo (Agüero 2.247, Moreno 2.031); los nueve electos son de la primera. Las rendijas del SHP de 1869 entre partidos se rellenan (`geo1869.tapar_rendijas`) para que el contorno y la frontera no salgan punteados |
| `mapaBArecortes/atlas_ba_recortes.html` | Siete recortes regionales de la campaña (1838, 1842, 1857, 1860, 1855-63, 1870 x 2), selector «Elección» | Votos por partido o por candidato, según el recorte | Cada recorte cierra con su suma; lo que el cuadro da unido va rayado; partidos sin polígono de 1869 en la lista de la izquierda |
| `mapa1868/atlas_1868.html` (ampliado) | Presidencial 1868, primaria | Ciudad con los 28 candidatos, dos parroquias sin escrutinio, Mendoza Capital, San Luis por sección y modo PRENSA | Sigue con el visor del atlas de 1874 (no es póster nuevo). Ver `mapa1868/LEEME_1868.md` |

No mapeado: **primaria de 1812 en cuatro secciones de la ciudad** (`01_1809_1820/asamblea_18120331_secciones_ba.csv`). No hay límites de esas secciones; dibujarlos sería inventarlos. Cada sección tiene sus cédulas (263, 236, 231 y 126; 856 en total) y los votos de los dos electores. Córdoba 1870 (electos sin cifras) tampoco: no hay qué pintar por departamento.

## Agregados del 26-nov-2026 (pedidos del usuario)

- **Totales debajo de la torta** en todos los pósters: `comun/poster_historico.py` los arma con las cifras de la torta (hasta tres filas; con más, una fila con la suma). 1866 marzo lleva las sumas de excesos (706 y 592), rotuladas como excesos; 1823 y 1862-1870 una sola fila con el piso de votantes. Un modo los apaga con `piefoot=False`.
- **Frontera que se mueve, ciudad pintada y totales (1815-1860)**: cada año muestra la línea del mapa escolar más cercana anterior a la elección (1779 en 1815, 1818 en 1821, 1822 en 1823, 1825, 1826 en 1828-1833 y 1833 desde 1835), punteada y con lo de afuera aclarado; `geo1869.frontera_bsas(linea)` arma las seis líneas, cada una conteniendo a la anterior. La ciudad se pinta con sus votantes del cuadro 1 en la misma escala, y el subtítulo da los totales de campaña y ciudad.
- **Sin islotes**: `poster_historico.sin_islotes` quita islas sueltas de menos de ~120 km² (Delta, islas de Patagones al sur de Bahía Blanca) de las unidades y del contorno, y `geo1869.linea_frontera` saca de la línea punteada los tramos que van por la costa; dejaban garabatos y guiones sueltos.
- **GIF año por año** de los votantes de la campaña 1815-1860: `mapaBA1815_1860/votantes_campana_1815_1860.gif` (16 cuadros, 960 px, 1,4 s por año), con `python mapas/mapaBA1815_1860/gif_ba1815_1860.py` después del build. Son votantes, no participación: Galimberti no da padrón por partido.
- **Guiño en 1856**: la caja del año lleva la bandera del Estado de Buenos Aires de 1852-1861 (Commons, Samhanin, CC BY-SA 3.0; `logos/Bandera_Estado_de_Buenos_Aires_1852-1861.png`, anotada en `logos/LICENCIAS.md`). Al pasar el cursor por el título, el año se aclara y se ve la bandera entera. Opción `bandera=` de `poster_historico.construir`.

Sin catálogo del sitio, PNG ni commit.
