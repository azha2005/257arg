# Ciudad de Buenos Aires, representantes de 1829

Recortes aportados por Fede (amigo del usuario), 18-nov-2026. Fuente indicada: Hemeroteca Digital de la Biblioteca Nacional, colección 001347775 («tiempo», año 1829), diario del **28 de julio de 1829**. La fecha del comicio no figura en los recortes: no se afirma acá.

- `parroquias_1829.csv`: «Resultado del escrutinio de representantes por la Ciudad», ocho parroquias, «Lista de los llamados unitarios» y «Lista de los llamados federales». Las filas suman exacto los totales impresos (2.775 y 527).
- `candidatos_1829.csv`: votos de cada candidato. Los cuatro primeros de la lista unitaria (Zavaleta, Lezica, Pinto, Insiarte) también iban en la federal; por eso tienen 3.302 = 2.775 + 527 (nota «N. B.» del diario). Insiarte, 3.291: cifra gastada, dudosa. Varias cifras de 2.775 están gastadas y se leen por el patrón de la columna.
- La lista federal se publica bajo «Listas de federales», en plural. Díaz Vélez, Gelly, Cernadas y Lozano sacan cerca de la mitad (263-269): no se infiere de ahí cuántas listas federales hubo.
- «Hubo también algunos votos divergentes, que figuran poco y como aislados en el escrutinio»: no tienen cifra.
- Los 24 de la lista unitaria superan a todos los federales: la ciudad elige la lista unitaria entera (cuatro de ellos compartidos).

Leído a ojo, sin OCR. Imágenes en `img/`.

## Geometría (estimación)

Revisada el 18-nov-2026 a pedido del usuario; detalle en `mapas/mapa1829/LEEME_1829.md`.

- `iglesias_1829_confirmadas.csv`: las ocho iglesias, con la dirección normalizada por USIG (GCBA) y el edificio en OpenStreetMap. San Nicolás, en Corrientes y Carlos Pellegrini (templo de 1829).
- `limites_1769.csv`: reglas por calle según Briand (Piedad, San Nicolás, Monserrat, Concepción documentadas; Catedral/Colegio por Rivadavia, estimación). `calles_1769_osm.geojson`: ejes actuales de esas calles (OpenStreetMap, ODbL).
- `genealogia_1864_1829.csv`: asignación base de cada parroquia de 1864, que vale donde las reglas de 1769 no llegan (al norte de Paraguay y al sudeste).

Fechas: Pilar se hizo parroquia en 1829 (sin día; no figura en el escrutinio de julio); San Miguel y San Ignacio (Catedral al Sud) en 1830; Balvanera entre 1831 y 1834. Fuente: Pablo Briand, «Historia de los curatos de Buenos Aires» (apellidositalianos.com.ar, que cita a Salvia, Torres Revello y Bruno); fuente secundaria.

**HGIS de las Indias** (`hgis_parroquias_ciudad.csv`): el *Places gazetteer of Spanish America, 1701-1808* (Stangl, Harvard Dataverse, doi:10.7910/DVN/FUSJD3) trae los «barrios» parroquiales de Buenos Aires como puntos (Concepción, Monserrat, Piedad, San Nicolás y Socorro desde 1769/1783, San Telmo desde 1806), no polígonos; no tiene el Colegio. Ya no se usa en el mapa: su San Nicolás es la iglesia actual de Santa Fe 1352 (1935), no la de 1829. Para límites de época hacen falta Salvia, «La primera división parroquial…» (*Teología* 78) o Torres Revello, *Las divisiones parroquiales en Buenos Aires en el siglo XVIII*.

Mapa: `mapas/mapa1829/` (ver su LEEME).
