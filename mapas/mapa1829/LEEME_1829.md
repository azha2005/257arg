# Ciudad de Buenos Aires: 1829 por parroquia y cuatro distritos de 186_

`atlas_1829.html`, estilo del atlas de 1827 (CSS tomado de `mapas/mapa1827/build_1827.py`), con dos vistas:

- **1829, por parroquia** (`#1829`): representantes por la ciudad, escrutinio del 28-jul-1829. Color = % de la lista de los llamados unitarios sobre las dos listas (gana en las ocho; Piedad 55,4 %, Monserrat 60,5 %, el resto 86-98 %). Hemiciclo de los 24 más votados, todos de la lista unitaria; con borde rojo los cuatro que iban también en la federal. Puntos blancos: iglesias parroquiales. Punteado: límites de las parroquias de 1864, como referencia.
- **186_, cuatro distritos** (`#distritos`): senadores y diputados provinciales, solo listas triunfantes. Color por distrito (no hay resultado que mapear), Concepción rayada (no formó mesa). Rótulo «hasta N votos» = el electo más votado del distrito. Usa las parroquias de 1864 tal cual.

```
"C:/Users/JC/Desktop/Escritorio 26/mosaic_python-main/.venv/Scripts/python.exe" mapas/mapa1829/build_1829.py
```

`?tema=claro` u `?tema=oscuro` en la URL fija el tema (para las capturas). PNG en `img/` (`ciudad_1829.png`, `ciudad_distritos.png`), con Edge sin cabeza:

```
msedge.exe --headless=new --hide-scrollbars --window-size=1500,1180 --virtual-time-budget=6000 --screenshot=img/ciudad_1829.png "file:///.../atlas_1829.html?tema=claro#1829"
msedge.exe --headless=new --hide-scrollbars --window-size=1500,1480 --virtual-time-budget=6000 --screenshot=img/ciudad_distritos.png "file:///.../atlas_1829.html?tema=claro#distritos"
```

Salidas: `atlas_1829.html`, `CONTROL_1829.json` (votos, %, km², superficie tomada de cada parroquia de 1864 e iglesias) y `parroquias_1829_estimadas.geojson`.

## Parroquias de 1829 (18-nov-2026, pedido del usuario)

No se modifica la capa de 1864: se corrigen sus límites solo para 1829, y solo después de confirmar dónde está cada iglesia.

1. **Iglesias confirmadas** (`transcripciones/1829/iglesias_1829_confirmadas.csv`): dirección normalizada con el servicio de USIG del GCBA y edificio en OpenStreetMap; las dos fuentes coinciden a menos de 50 m. San Nicolás es el templo de 1829 en Corrientes y Carlos Pellegrini (sitio del Obelisco, demolido en 1931), no el de Santa Fe 1352, que es el que trae el HGIS de las Indias.
2. **Límites de 1769 sobre las calles actuales** (`transcripciones/1829/limites_1769.csv`; ejes de OpenStreetMap en `calles_1769_osm.geojson`, de `calles_osm.py`): Piedad entre Hipólito Yrigoyen y Paraguay al oeste de Uruguay; San Nicolás entre Hipólito Yrigoyen, Paraguay, Uruguay y Maipú-Chacabuco; Monserrat al sur de Hipólito Yrigoyen y al oeste de Piedras, salvo lo que queda al sur de México y al este de San José, que es Concepción. Fuente: Briand (secundaria).
3. **Estimaciones**: Catedral y Colegio se dividen por Rivadavia (la división de 1830 fue en «al Norte» y «al Sud»; la Catedral da sobre Rivadavia y San Ignacio queda al sur); el Colegio se queda además con lo que está al sur de Hipólito Yrigoyen, al este de Piedras y al norte de México. Al norte de Paraguay y al sur de México al este de Piedras sigue la asignación de las parroquias de 1864 (`genealogia_1864_1829.csv`); al norte de Paraguay, lo que la base daba a San Nicolás o Piedad pasa al Socorro.
4. **Control**: el build exige que cada iglesia caiga en su parroquia (`assert`) y lo anota en `CONTROL_1829.json`.

Reservas: Piedad sigue a Paraguay hacia el noroeste, como dice la fuente («hasta la zona de chacras»), y se lleva parte del Pilar de 1864. Monserrat y Concepción quedan muy grandes porque se llevan los arrabales del oeste y del sur. La lectura de «la proyección de estas dos al Sur y al Oeste» (Monserrat) es nuestra. Las calles son las de hoy: en el casco coinciden con las de 1829, no así hacia las afueras. No se verificó si la elección de 1829 quedó firme: el mapa habla de «los 24 más votados». La fecha del recorte de los cuatro distritos sigue sin confirmar.

Local: sin catálogo del sitio ni commit.
