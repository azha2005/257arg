# Leads digitales para elecciones por departamento (foco 1853-1926)

Relevamiento del 9-nov-2026. Complementa [VIAJE_AGN.md](VIAJE_AGN.md) (lo que hay que ver en papel).
No repite lo ya agotado: Cantón, Lupu-Stokes, La Prensa y La Época en NewspaperARCHIVE, el diario
*Santa Fe* de 1914, los expedientes de 1916 y los inventarios del AGN.

Cada lead lleva su estado:

- **[V]** verificado ese día (se abrió el documento, el catálogo o el anuncio).
- **[M]** de memoria: falta confirmar que exista en línea o que traiga cifras electorales.

## 0. Revisión del 9-nov-2026 (qué trae cada lead de verdad)

Advertencia: el OCR de Internet Archive (`_djvu.txt`) es malo. Los conteos de palabras sirven para
ubicar páginas, no para descartar un tomo: lo que importe se mira en el escaneo.

| Lead | Votos por departamento | Por facción | Veredicto |
|---|---|---|---|
| **Diplomas HCDN en Wayback** | **Sí, en algunos distritos** | Sí, por candidato | **El mejor.** Ver abajo |
| Schmit, Entre Ríos 1870 | **Sí, 14 departamentos** | Urquiza / Ocampo / otros | Listo para transcribir (sin atlas 1870 todavía) |
| Diario de sesiones Diputados 1886 | Parcial (Jujuy agrupado, Capital por lista) | Sí | Complementa el diploma de Jujuy |
| Galimberti | Votantes por partido rural, 1815-1860 | No | Solo participación, anterior a 1853 |
| Sabato | Inscriptos de nueve parroquias, 1878 | No | Capital ya está con Cantón y Jorrat |
| Navajas, Cucchi, Bonaudo, Bragoni, Paz, Quintián | No | No | Cualitativos o fiscales (Quintián); sirven solo por las notas |
| Otros tomos de sesiones (1883-1908) | Solo cifras sueltas en debates de diplomas | A veces | Tucumán 1905 (Elordi/Nougués por sección), Mendoza 1891 (San Rafael, San Carlos) |
| La Vanguardia (CEHTI) | Sin abrir | | Un PDF por mes, p. ej. `https://cehti.org/wp-content/uploads/2021/07/LV-Abril-1916.pdf` (96 MB) |
| Memorias del Interior (ANH) | Sin abrir | | `repositorio.anh.org.ar` no resolvía DNS el 9-nov-2026 |
| `apym.hcdn.gob.ar` directo | | | Sigue en 503 |

### Diplomas de la HCDN en la Wayback Machine

- La CDX (`web.archive.org/cdx/search/cdx?url=apym.hcdn.gob.ar/uploads/expedientes/pdf/*`) lista
  **527 expedientes de 1862 a 1949 archivados con estado 200**. Se bajan con
  `http://web.archive.org/web/<timestamp>id_/<url>`.
- Los números bajos de tipo D de cada año electoral son los **diplomas de los electos**, con el acta de
  la Junta Escrutadora. Son escaneos sin capa de texto.
- **Jujuy 1886 (`14-d-1886`, Padilla) [V]**: el acta trae los votos de cada departamento por candidato,
  en letras y legibles (Tilcara: Padilla 249, Bustamante 117; también Capital, Tumbaya, Humahuaca, Valle
  Grande, Yavi, Santa Catalina, Rinconada, Cochinoca, Perico de San Antonio, Ledesma).
  **Transcripto y mapeado el 12-nov-2026** (`mapas/mapa1886/jujuy_dip_1886.csv`, modo JUJUY del atlas 1886).
- Mismo año, sin abrir por dentro: Capital (`1-d-1886`), Catamarca (`10-d-1886`), Mendoza (`11-d-1886`) y
  San Juan (`13-d-1886`).
- **Santa Fe 1912 (`17-d-1912`, 36 págs.) [V]**: acta de la Junta con diferencias y anulaciones por mesa
  y total por candidato. A primera vista no hay votos por departamento.
- Los de cuatro páginas (1904, 1910, 1930) parecen traer solo el diploma. Los largos (`10-d-1918`
  Catamarca, 52 págs.; `100-d-1918` Mendoza, 54; `112-d-1928` Buenos Aires, 17) son los candidatos a
  traer actas.
- Pendiente: revisar uno por uno los 165 expedientes D/OV/P de los años 1874, 1880, 1886, 1892, 1898,
  1904, 1910, 1912, 1914, 1918, 1920, 1924, 1928 y 1930.
- **OV del siglo XIX [V]**: copias del escrutinio general que la Legislatura provincial mandaba a la
  Cámara (Córdoba `3-ov-1887`, Entre Ríos `4-ov-1887`, Buenos Aires `24-ov-1875`, Córdoba `1-ov-1862`).
  Córdoba 1887 trae solo el total provincial por candidato.

### Presidente: por qué los diplomas de Diputados no alcanzan

- Antes de 1912 los electores se votaban otro día que los diputados (1874, 1880, 1886: diputados en
  febrero y electores en abril), así que los diplomas de Diputados no traen la elección de electores.
- Desde 1916 sí se votan el mismo día, pero el acta da el **total provincial** por candidato a elector.
  Entre Ríos 1928 (`10-d-1928`, junta escrutadora): Aguirre 56.908, Osinalde y los antipersonalistas
  42.725, PS 834, en blanco 5.128. Es lo que ya trae la Wikipedia.
- El Senado no tiene expedientes digitalizados en línea (guía de archivos del Congreso de la BCN, 2025).

### Adónde iban las actas de la elección de electores (leído en el texto de las leyes)

- **Ley 140 de 1857** (Wikisource, `Ley_140_del_Régimen_Electoral_Nacional`):
  - Art. 35-36: cada mesa labra un acta final con todos los votados.
  - Art. 37: un ejemplar del acta, con un registro original, va al **presidente de la Legislatura
    provincial**. Art. 38: el otro, al **archivo de la Municipalidad**.
  - Art. 39 y 41: un mes después, la **Legislatura** hace el escrutinio general y proclama.
  - Art. 42: las dudas y protestas sobre electores las resuelve el **Senado**; la Legislatura puede mandar
    un informe «acompañado de las actas y Registros originales».
  - Art. 43: el acta del escrutinio general va a los electos como diploma y «a la Cámara nacional
    correspondiente» (para electores, el Senado).
  - Art. 56: las listas del colegio electoral van dos a la Legislatura y dos al presidente del Senado.
- **Ley de 16 de octubre de 1877** (citada en el acta de Córdoba 1887, `3-ov-1887`, art. 37): el
  escrutinio lo hace una junta con el presidente de la Legislatura, el del Superior Tribunal y el juez de
  sección. No leí su texto.
- **Ley 4161 de 1902** (texto sancionado en `diariodesesione02provgoog`, págs. 1037-1043, leído en el
  escaneo):
  - Art. 45: lo que va a Diputados y, si hay electores, al Senado es una copia del **padrón cívico** de
    cada sección, no actas de votación. (El OCR hacía pensar otra cosa.)
  - Art. 82, inc. 3: la junta cuenta los votos **por circunscripción**; para electores, dos por
    circunscripción y cuatro por el distrito.
  - Inc. 5 y 6: el acta del escrutinio y el paquete sellado con los antecedentes van «a la cámara de
    diputados ó al congreso, según el caso». Para electores, al Congreso.
- Consecuencia: hasta 1902 las actas de mesa de la elección de electores quedaron en las **legislaturas
  provinciales** y en las **municipalidades**. Al Senado llegaban el acta del escrutinio general, las
  protestas (a veces con actas originales) y las listas de los colegios. Desde 1902 el paquete completo
  iba al Congreso.

### Correcciones a la tabla de diarios de sesiones

- `diariodesesione20/42/44/46/48senagoog` son del **Senado uruguayo** (Montevideo): descartar.
- `diariodesesiones1862arge` es en realidad del Senado de 1867, y `diariodesesiones1886arge` es de
  Diputados de 1886 (el catálogo los cruza).

## 1. Lo que más rinde

### Galimberti, Buenos Aires 1815-1862 [V]

- Vicente Agustín Galimberti, «La participación electoral en Buenos Aires: una aproximación cuantitativa,
  1815-1862», *Anuario IEHS* 36(1), 2021, pp. 33-60. DOI 10.37894/ai.v36i1.982.
  <https://ojs2.fch.unicen.edu.ar/ojs-3.1.0/index.php/anuario-ies/article/download/982/862>
- Reconstruye votantes por partido rural y por ciudad en 16 elecciones, con apéndice (dos cuadros por
  sección electoral de campaña). Parte de 701 registros de partidos rurales y 59 de ciudad, sobre
  70 llamados generales entre enero de 1815 y julio de 1862.
- Son cantidades de votantes (participación), no necesariamente votos por lista.
- La nota 10 da las signaturas: AGN Sala IX 19-6-8 y una larga lista de Sala X (3-9-12, 3-9-17, 3-10-1,
  8-4-5, 8-10-3, 11-5-6, ... 44-5-26); Archivo Histórico de la Provincia, fondo Sala de Representantes
  (cajas 1, 6, 9, 11, 18, 20, 21, 23, 24, 25, 26, 29, 30); Archivo Zeballos de Luján (Juzgado de Paz) y
  Archivo Municipal de San Isidro (cajas 45-47). Copiar la lista completa del PDF antes del viaje.
- Tesis doctoral con más detalle: «Las prácticas electorales en la campaña de Buenos Aires y la
  incorporación de la población rural al sistema político provincial (1813-1862)», UNLu, 2019.
- El mismo artículo remite a estudios locales con cifras: Garavaglia (Areco, 1825-1844), Santilli
  (Quilmes, 1824-1839), Lanteri (Azul y Tapalqué, 1837-1844), Ternavasio (1821-1842), Sabato (ciudad,
  1862-1880) y Tío Vallejo (Tucumán).

### Diarios de sesiones en Internet Archive [V en catálogo, tomos sin abrir]

La nota de memoria decía que solo había 1862, 1886 y 1901. La búsqueda por título devuelve 29 ítems,
la mayoría escaneos de Google de 1883 a 1908. Falta identificar cuáles son del Congreso y cuáles de la
Legislatura bonaerense. Se abren en `https://archive.org/details/<identificador>`.

| Identificador | Año del registro | Nota |
|---|---|---|
| `diariodesesiones1862arge` | 1862 | Senado nacional |
| `diariodesesiones1886arge` | 1886 | Diputados, tomo 1 |
| `diariodesesione00nacigoog` | 1908 | |
| `diariodesesione01nacigoog` | 1908 | vol. 2 |
| `diariodesesione02nacigoog` | 1907 | vol. 2 |
| `diariodesesione03nacigoog` | 1906 | vol. 3 |
| `diariodesesione04nacigoog` | 1901 | vol. 2 |
| `diariodesesione05nacigoog` | 1888 | Cámara de Senadores |
| `diariodesesione00dipugoog` | 1905 | |
| `diariodesesione01dipugoog` | 1891 | |
| `diariodesesione00provgoog` | 1901 | vol. 1 |
| `diariodesesione01provgoog` | 1886 | vol. 2 |
| `diariodesesione02provgoog` | 1903 | vol. 2 |
| `diariodesesione03provgoog` | 1902 | |
| `diariodesesione04provgoog` | 1883 | |
| `diariodesesione05provgoog` | 1905 | |
| `diariodesesione01unkngoog` | 1888 | vol. 41 |
| `diariodesesione02unkngoog` | 1902 | |
| `diariodesesione05reprgoog` | 1908 | |
| `diariodesesione06reprgoog` | 1844 | Junta de Representantes de Buenos Aires |
| `diariodesesione20senagoog` | 1885 | |
| `diariodesesione42senagoog` | 1887 | |
| `diariodesesione44senagoog` | 1888 | |
| `diariodesesione46senagoog` | 1885 | |
| `diariodesesione48senagoog` | 1884 | vol. 21 |
| `bub_gb_I1xOAAAAYAAJ` | 1860 | Convención del Estado de Buenos Aires |
| `bub_gb_XfVFAQAAIAAJ` | s/f | Senado de la provincia de Buenos Aires |

Qué buscar: debates de aprobación de diplomas y dictámenes de la Comisión de Poderes, que a veces
reproducen el acta de la junta con cifras por departamento.

### Expedientes de la Cámara de Diputados fuera de 1916 y 1936 [V por índice de búsqueda]

- Mismo patrón que los ya usados: `https://apym.hcdn.gob.ar/uploads/expedientes/pdf/<n>-<tipo>-<año>.pdf`.
- Aparecen indexados `54-d-1930`, `38-d-1942`, `34-ov-1942` y `43-d-1916`.
- El sitio devolvió 503 el 9-nov-2026: no se pudo ver si tiene buscador por año.
- Pendiente: barrido por año y tipo (D, OV, P) de 1862 a 1942, con la Wayback Machine para los 404
  (como el 9-D-1916 de La Rioja).

### La Vanguardia 1894-1930 [V el anuncio, visor sin abrir]

- Digitalización completa (120 tomos) del CEHTI de Rosario: <https://cehti.org/la-vanguardia/>.
  Anuncio: <https://www.socialhistoryportal.org/node/311428>.
- Publicaba escrutinios detallados de Capital y de las provincias donde competía el Partido Socialista.

### Memorias del Ministerio del Interior, décadas de 1860 a 1890 [V que existen los PDF]

- Repositorio de la Academia Nacional de la Historia: <https://repositorio.anh.org.ar/>. Confirmados
  1869 (Departamento del Interior) y 1894.
- No se verificó si traen cuadros electorales (anexos de elecciones e intervenciones).
- Las de 1912 en adelante no aparecieron en línea. Hay registro de catálogo de la de 1919-1920.

### Dossier de historiapolitica.com sobre 1862-1880 [V]

<https://historiapolitica.com/dossiers/dossier-participacion-y-movilizacion-electoral-en-argentina-de-la-unificacion-nacional-a-la-consolidacion-del-estado-1862-1880/>

Sirven sobre todo por las notas al pie (legajos provinciales y diarios locales) de las provincias que
hoy van en color sólido en 1868-1886.

| Autor | Provincia y período | PDF en `historiapolitica.com/datos/biblioteca/` |
|---|---|---|
| Hilda Sabato | Buenos Aires ciudad, 1860-1880 | `participacionelectoral_sabato.pdf` |
| Marta Bonaudo | Santa Fe | `participacionelectoral_bonaudo.pdf` |
| Beatriz Bragoni | Mendoza, 1854-1881 | `participacionelectoral_bragoni.pdf` |
| Gustavo Paz | Jujuy, 1853-1875 | `participacionelectoral_paz.pdf` |
| María José Navajas | Tucumán, segunda mitad del XIX | `participacionelectoral_navajas.pdf` |
| Laura Cucchi | Córdoba, 1877-1880 | `participacionelectoral_cucchi.pdf` |
| Roberto Schmit | Entre Ríos, década de 1860 (registros cívicos y actas) | `espacioslegschmit.pdf` |
| Juan Ignacio Quintián | Salta, 1850-1864 (actas de la ciudad) | `espacioslegquintian.pdf` |

## 2. Series oficiales provinciales

Hasta 1912 el escrutinio de electores y diputados pasaba por la Legislatura o por una junta provincial
**[M, verificar ley por ley: 140 de 1857, 75 de 1863, 623 de 1873, 893 de 1877]**. Por eso las cifras
por departamento suelen estar en el Registro Oficial y en las actas legislativas de cada provincia, en
el diario con el contrato de impresión oficial y en el archivo del Juzgado Federal, no en papeles
nacionales.

- **Buenos Aires [V en catálogo de Internet Archive]**: Registro Oficial desde 1821
  (`registrooficial00triggoog`, `registrooficiall00arge`, `registrooficial00provgoog` a `03provgoog`);
  Anuario Estadístico de la década de 1880 (`anuarioestadsti04estagoog`, `05`, `06`, `09`); Registro
  Estadístico, tomo I de 1867 (`registro-estadistico-de-buenos-aires-tomo-primero-1867`). Falta mirar
  si traen inscriptos y votantes por partido.
- **Córdoba**: Compilación de leyes, decretos y acuerdos en Internet Archive, tomo 25
  (`compilacindeley01pbgoog`, 1898) y tomos 30-31 (`compilacindeley00pbgoog`, 1903) **[V]**. El Archivo
  Histórico provincial digitaliza el Registro Oficial 1829-1973, sin acceso en línea confirmado.
- **Santa Fe**: Registro Oficial, tomo I, 1815-1847
  (`tomo-i-registro-oficial-de-la-provincia-de-santa-fe-1815-al-an-o-1847-santa-fe-1888`) **[V]**. Los
  tomos posteriores hay que buscarlos.
- **Tucumán**: *Compilación ordenada de leyes, decretos y mensajes del período constitucional* (Cordeiro
  y Viale, 1852-1916, ley 1281). Incluye decretos que aprueban elecciones. Sin copia digital hallada;
  catalogada en CRL y en Berkeley.
- **Registro Nacional 1851-1900 [V]**: unos 16 tomos en Internet Archive (`registronacional1857arge`,
  `1870`, `1882`, `1885`, `1892`, `1895`, `1896`, `1898`, `1900`, y los `registronaciona0Nargegoog`).
  Rinde poco: convocatorias y secciones electorales, casi nunca votos.
- **Memorias de los ministerios de Gobierno y mensajes de gobernadores [M]**: Buenos Aires, Santa Fe,
  Córdoba y Entre Ríos. La búsqueda por título en Internet Archive no devolvió nada.

## 3. Prensa

- ***The Standard* (1861-1959) [V]**: digitalizado en el repositorio de la Universidad de San Andrés
  (<https://repositorio.udesa.edu.ar/>), sin búsqueda de texto. El *British Packet* (1826-1859) en el
  mismo repositorio queda **[M]**.
- **Readex, Latin American Newspapers, series 1 y 2 [V en guías de bibliotecas]**: La Prensa 1869-1922,
  La Nación, La Vanguardia y La Razón. Solo institucional (bibliotecas con convenio CRL); no está en la
  Wikipedia Library.
- **Mendoza [V las notas, sin visor público]**: *Los Andes* firmó en diciembre de 2024 un convenio con
  el gobierno y la UNCuyo para digitalizar todo el archivo desde 1883 con acceso universal; la
  Biblioteca San Martín digitaliza diarios desde 1880. Volver a mirar.
- **NewspaperARCHIVE (ya con acceso)**: La Prensa llega a 1928. Idea sin explorar: barrido de las
  elecciones de diputados y electores de 1872 a 1910, no solo de 1914-1916.
- **Catálogo de la hemeroteca de la UNLP** (PDF en `biblio.unlp.edu.ar`): lista títulos provinciales y
  marca cuáles están microfilmados o digitalizados. Sirve como guía de existencias.
- **Sin resultado el 9-nov-2026**: hemerotecas digitales de Córdoba, Tucumán, Corrientes y Entre Ríos,
  *La Capital* de Rosario en línea y la hemeroteca digital de la Biblioteca Nacional.
- **[M] Para probar**: colecciones digitales del Instituto Iberoamericano de Berlín, *Caras y Caretas* en
  la Hemeroteca Digital de la BNE, *Los Principios* y *La Voz del Interior* (Córdoba), *El Orden*
  (Tucumán), *El Día* (La Plata), *La Nueva Provincia* (Bahía Blanca).

## 4. Publicaciones de época y bibliografía con cuadros [M]

- **Revista Argentina de Ciencias Políticas (1910-1928)**: crónicas electorales por elección. No está en
  Internet Archive por título. Probar HathiTrust (fuera de EE. UU. suele restringir lo posterior a 1900).
- **Anuario Socialista y Almanaque del Trabajo**: estadística electoral del PS; posiblemente en
  AméricaLee (CeDInCI).
- **Marcela Ferrari, *Resultados electorales y sistema político en la provincia de Buenos Aires
  (1913-1934)***: La Plata, Archivo Histórico Dr. Ricardo Levene, 2009/2010; tesis de maestría UNMdP,
  1997. Existencia verificada por citas; sin PDF. Probablemente tablas por partido.
- **Richard Walter**, *The Province of Buenos Aires and Argentine Politics, 1912-1943*: apéndices
  electorales. **Leonardo Fuentes** (IEHS-UNICEN): Ayacucho, Azul, Lobería y Tandil, 1910-1943.
- **Tesis y libros con cuadros departamentales**: Chaves, Vidal y Moyano (Córdoba); Solís Carnicer y
  Buchbinder (Corrientes); Lacoste (Mendoza); Hirsch (Buenos Aires, 1880-1890); Gallo, Carrizo, Mauro y
  Cortesi (Santa Fe); Fleitas y Kindgard (Jujuy); Navajas (Tucumán, tesis de El Colegio de México).
  Buscar en CONICET Digital, SEDICI, Memoria Académica, RDU-UNC, RepHipUNR y los repositorios de UTDT y
  UdeSA.
- **Asambleas Constituyentes Argentinas** (Ravignani, sitio Ravignani Digital) y actas del Congreso de
  Paraná (1854-1861), para la Confederación.
- **Anuarios estadísticos provinciales** (Tucumán desde 1895, Córdoba, Santa Fe, Mendoza): contenido
  electoral sin verificar.
- **Pedir las planillas a los autores**: varios armaron bases que nunca publicaron.

## 5. Datasets

- No apareció ningún dataset público por departamento anterior a 1912 (ICPSR, Dataverse, CONICET). Para
  ese tramo hay que compilar.
- El sistema de resultados históricos de la DINE (<https://resultados.mininterior.gob.ar/>) cubre solo
  los provisorios recientes.
- CONICET, datos de investigación 11336/276740: resultados presidenciales de 2019 (De Grande, Pedicino y
  Bouret, CC BY 2.5 AR). No es histórico.

## Pendientes de verificación inmediata

1. Abrir los tomos `nacigoog`, `dipugoog` y `provgoog` y anotar cámara, año y si traen actas de juntas.
2. Copiar el apéndice y la nota 10 de Galimberti; sumar las signaturas a [VIAJE_AGN.md](VIAJE_AGN.md).
3. Reintentar `apym.hcdn.gob.ar` y armar el índice de expedientes por año.
4. Mirar los índices del Anuario Estadístico y del Registro Oficial bonaerenses por «elecciones» y
   «registro cívico».
5. Probar el visor de *La Vanguardia* con una elección ya conocida (abril de 1916).
