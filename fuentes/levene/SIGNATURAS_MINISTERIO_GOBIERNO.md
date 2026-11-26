# Archivo Levene: fondo Ministerio de Gobierno, expedientes electorales

Revisión del 10-nov-2026 de los índices mecanografiados del fondo (PDF comprados a la Asociación Amigos del AHPBA, en `Descargas`: `C. 2b - 1868`, `C. 2c - 1868`, `C. 2d - 1869`, `C. 2e - 1869`, `C.5 - 1874-75`). Son escaneos sin texto. Se pasó OCR (Tesseract) a las 232 hojas, se buscaron palabras de elecciones y cada fila elegida se leyó a ojo en la imagen.

Columnas del índice: año, legajo, expediente, fojas, tema (04 = elecciones), lugar (código de partido; 500 = general o Capital). Signatura para pedir: **año, legajo, expediente**.

Por indicación de H. Bustingorry (Investigación y Referencia, correo del 10-nov-2026), se manda la signatura y el Archivo da turno en la Sala de Investigadores.

## Barrido completo 1864-1901 (11-nov-2026)

Se bajaron todos los índices del sitio (1864-1910, 4.243 hojas) a `levene/indices/` y se transcribieron con Gemini 3.8 Flash (CLI `agy`, `levene/ocr/gemini_ocr.py`, lotes de 5 hojas, 16-24 procesos). Se cortó a pedido del usuario por cuota: **quedan sin transcribir 1902-1910** (1.065 hojas; relanzar `python gemini_ocr.py --n 16`, saltea lo hecho). `juntar.py` arma `ocr/indice_completo.csv` (57.685 filas), `electorales.csv` (tema 04 o palabras de elecciones, 4.634) y `nacionales_actas.csv`. Las filas de abajo con ✓ se cotejaron con la imagen; las demás son lectura de Gemini.

### Presidenciales (voto popular de electores)

| Año | Leg. | Exp. | Fojas | Asunto | Hoja (tomo, pág. PDF) |
|---|---|---|---|---|---|
| 1868 | 12-16 | 967/0 … 969/1 | 442 | Remisión de actas y registros de las elecciones de electores (serie de 7, ver abajo) ✓ | 1868B, 41 |
| 1880 | 7 | 363/0 | 30 | Pres. del comicio de Azul. Eleva las actas de elecciones para Pres. y Vice de la República ✓ | 1880-1881, 22 |
| 1880 | 7 | 390/0 | 3 | J.P. de Maipú. Adjunta el acta del escrutinio de electores para Pres. y Vice | 1880-1881, 24 |
| 1880-1883 | 23 | 1757/0 | **500** | Varios partidos de la Provincia. Remiten las actas de las elecciones de los años 1880 y 1883 ✓ | 1880-1881, 100 |
| 1886 | 5 | 409/0 | 127 | Mrio. Gob. Sobre elecciones de Presidente y Vice-Pres. de la República (tema 13) ✓ | 1886, 23 |
| 1892 | 6 | 417/2 | 30 | Junta de elecciones nac. Sobre elección de electores para presidente y vice | 1892A, 30 |
| 1892 | 4 | 268/0 | 2 | Mrio. Int. Remite ejemplares de la ley y registros para la elección de Presidente y Vice | 1892A, 22 |

1874 y 1898: nada más que mesas, insaculaciones y registro cívico. 1904 y 1910: sin transcribir.

### Diputados nacionales

| Año | Leg. | Exp. | Fojas | Asunto | Hoja |
|---|---|---|---|---|---|
| 1873 | 1 | 3/0 | 4 | Mrio. Gob. Escrutinio de las elecciones de Dip. al Congreso | 1872-1873, 63 |
| 1880 | 3 | 119/0 | 307 | Mrio. Gob. Adjunta los antecedentes de elecciones de dip. nacionales | 1880-1881, 8 |
| 1888 | 4 | 254/0 | 1 | J.P. de Mar Chiquita. No se efectuó elección de dip. nacionales por falta de escrutadores | 1888, 20 |
| 1890 | 8 | 655/0 | 3 | Junta Electoral. Sobre escrutinio de las elecciones para Diputados al Congreso | 1890A, 50 |
| 1894 | 5 | 457/0 | 3 | Junta electoral. Sobre remisión de registros de elecciones dip. nacionales | 1894, 30 |
| 1894 | 4 | 340/0, 341/0 | 114, 92 | Oficial Mayor. Telegramas y acuses de recibo de registros de elecciones | 1894, 23 |
| 1894 | 6 | 532/0 | 68 | Acuse de recibo de reg. electorales de varios distritos | 1894, 34 |
| 1900 | 7 | 811/0 | 221 | Telegramas de las elecciones de dip. al Congreso | 1900, 51 |
| 1900 | 8 | 879/0, 880/0 | 70, 75 | Comicios. Partes referentes a las elecciones del 25 de marzo | 1900, 56 |

### Legislatura y convención provinciales (expedientes grandes)

1864 leg. 9 exp. 802/0 (110 fs.); 1866 leg. 9 exp. 733/0 (65, «recopila actas y registro de elecciones»); 1867 leg. 5 exp. 366/0 (38, resultado de dip. y sen.); 1868 leg. 8 exp. 721/0 (63, elecciones e impugnación); 1869 leg. 10 exp. 707/0 (110, resultado por la Capital); 1870 leg. 5 exp. 310/0 (158, convención); 1870 leg. 9 exp. 608/0 (46, registro de elecciones para senadores); 1871 leg. 10 exp. 634/0 (34, convencionales); 1872 leg. 9 exp. 538/0 (97); 1873 leg. 6 exp. 249/0 (90, ciudad y campaña) y leg. 11 exp. 510/0 (57); 1876 leg. 7 exp. 319/0 (201) y leg. 8 exp. 320/0 (180, «regs.»); 1886 leg. 18 exp. 1277/0 (297, gobernador); 1900 leg. 8 exp. 892/0 (33, policía, dip. y sen. y dobles comicios).

### Padrones

1872 leg. 20-21 exp. 1059/0, 1060/0, 1061/0 (142, 345 y 200 fs., padrones electorales de campaña y provincia); 1879 leg. 27 exp. 1054/0 (993 fs., organización del padrón electoral de la provincia); 1880 leg. 1 exp. 25/0 (245 fs., continuación del registro cívico nacional de la ley de 1877). Más decenas de registros cívicos nacionales por parroquia y partido (ver `nacionales_actas.csv`).

## Índices de la Legislatura (11-nov-2026)

Índice de la Cámara de Diputados 1853-1882 y de la Cámara de Senadores 1854-1882 (vol. V, partes 1 y 2, y anexo con la correspondencia legajo-año), bajados a `levene/legislatura/` y pasados por Tesseract (libro impreso, se lee bien). `lista_electorales.py` arma `legislatura_electorales.csv` (63 entradas, lista de trabajo; el año del Senado sale del N.º de legajo y puede fallar).
- Senado, C. 50 - A. 5 - N.º 54 (1881), legajos 3 y 4, N.º 123 (7-feb-1881): la Cámara de Diputados de la Nación pide las actas de la elección de diputados nacionales del 19-sep-1880. Visto en la imagen (vol. V-2, pág. PDF 71). Indica que las actas nacionales pasaban por la Legislatura.
- Diputados: actas y registros de elecciones provinciales de la ciudad y de las secciones de campaña casi todos los años, también en el Estado de Buenos Aires (1853 N.º 136 y 139; 1855 N.º 93-95; 1858 N.º 69; 1860 N.º 51-53; 1864 N.º 84-89; 1868 N.º 147-150 y 162; 1873 N.º 212).
- Senado: elecciones provinciales por partido del 31 de marzo (N.º 47, 1878-79; Barracas al Sud, Quilmes, Morón, San Isidro, San Pedro, etc.) y de 1874 (N.º 35: 5.ª a 8.ª secciones; Tordillo, Rauch, Mar Chiquita).

### Estado de Buenos Aires 1853-1861, cotejado con la imagen (11-nov-2026)

Ubicación tal como la trae cada índice; año del Senado confirmado con el encabezado «AÑO» de la hoja y con el anexo.
- Dip. 1853, C. 48 - A. 5 - Legajo 70: N.º 136 (13-jun, registros de Monserrat), 136 1/3 (15-sep, acta y registros 8.ª sección), 136 2/3 (22-sep), 139 1/3 (29-oct, Balvanera, no se formó la mesa), 139 2/3 (30-oct, acta y escrutinio de la ciudad, Socorro).
- Dip. 1855, C. 48 - A. 5 - Legajo 74: N.º 93 (10-jun) y 94 (22-jul), actas de la ciudad; 95 (26-jul), 9.ª sección.
- Dip. 1858, C. 50 - A. 1 - Legajo 81: N.º 69 (28-mar), actas y registros de la ciudad.
- Dip. 1860, C. 50 - A. 1 - Legajo 84: N.º 51 (ciudad, 3-jun), 52 (7.ª sección), 54 (escrutinio de la ciudad). El 53 no es electoral.
- Dip. 1861, C. 50 - A. 1 - Legajo 85: N.º 43 (2.ª sección, 2-jun), 44 (registros del Pilar).
- Sen. 1859, C. 50 - A. 4 - N.º 13 (el anexo dice 50-3-13): N.º 41 (14-abr, comisionados del escrutinio de Azul).
- Sen. 1860, C. 50 - A. 4 - N.º 14: N.º 12 (27-may, acta 2.ª sección).
- Sen. 1861, C. 50 - A. 4 - N.º 15: N.º 18 (6-jun, acta de la elección del 2 de junio en la capital).
- Sen. 1881: el índice dice **C. 52 - A. 1 - N.º 54** (ubicación actual según el anexo; antes 50-5-54).

Recortes de cada entrada: Ministerio de Gobierno en `ocr/recortes/mg_NN.png` (`ocr/recortes_electores.py`, 200 dpi, con la fila de títulos de columnas; 1892 417/2 y 1880 119/0 con la posición fijada a mano porque el OCR los confunde con 417/1 y 112/0), Legislatura en `legislatura/recortes/` (`recortes.py`). Todo junto en `legislatura/recortes/Indices_AHPBA_recortes.pdf` (26 páginas: 14 del Ministerio, 12 de la Legislatura).

Borrador en Gmail, 11-nov-2026, sin enviar: uno solo, fuera del hilo (Gmail no deja adjuntar a respuestas por esta vía), con la lista completa y el PDF. El borrador del hilo se borró a pedido del usuario.

## Prioridad 1: voto popular de electores de presidente (12-abr-1868)

| Año | Leg. | Exp. | Fojas | Asunto (del índice) |
|---|---|---|---|---|
| 1868 | 12 | 967/0 | 187 | Mrio. Gob. Sobre remisión de acta y reg. de las elec. de Electores |
| 1868 | 13 | 967/1 | 38 | Ídem |
| 1868 | 13 | 968/0 | 9 | Ídem |
| 1868 | 14 | 968/1 | 54 | Ídem |
| 1868 | 15 | 968/2 | 44 | Ídem |
| 1868 | 15 | 969/0 | 32 | Ídem |
| 1868 | 16 | 969/1 | 78 | Ídem |

Total 442 fojas, al final del índice de 1868 (hoja sin número, en `C. 2c`, p. PDF 41). «Reg.» = registro de votos: con voto no secreto, es la lista de votantes con su voto, por mesa o parroquia. Es lo que se busca.

## Prioridad 2: diputados nacionales y legislatura provincial

| Año | Leg. | Exp. | Fojas | Asunto |
|---|---|---|---|---|
| 1868 | 2 | 181/0 | 6 | Cám. Sen. Informa sobre elecciones de 6 Dip. Nacionales |
| 1868 | 11 | 953/0 | 31 | Mrio. Gob. Sobre decreto referente a las elec. de Diputados |
| 1868 | 6 | 525/0 | 52 | Pol. Remite actas y registros de elec. prov. de sen. y dip. por la Capital |
| 1868 | 6 | 560/0 | 11 | J.P. de Dolores. Remite acta y registro de elecciones provinciales |
| 1869 | 11 | 823/0 | 45 | Mrio. Gob. Acompaña registro de elección de senador por la Capital |
| 1869 | 14 | 1016/0 | 19 | Mrio. Gob. Convoca a elecciones de dip. nacionales |
| 1874 | 7 | 394/0 | 200 | Exp. sobre las elecciones de Diputados y Senadores provinciales (lugar 118) |
| 1874 | 8 | 395/0 | 280 | Actas de elecciones para Diputados y Senadores de la capital y provincia (fichas por partido: 500, 044, 068, 036, 078, 004, 014, 095, 066) |
| 1874 | 11 | 531/0 | 17 | Cám. Dip. de la Nación. Sobre las elecciones del 1.º de febrero de 1874 |
| 1874 | 9 | 404/0 | 7 | Comisarios de la ciudad. Sobre el orden en las elecciones |
| 1875 | 6 | 224/0 | 189 | Mrio. Gob. Sobre elecciones de Diputados y Senadores |
| 1875 | 13 | 507/0 | 4 | Mrio. Gob. Adjunta decretos sobre elecciones de sen. y dip. provinciales |
| 1875 | 10 | 413/0 | 5 | Cám. Sen. Eleva acta sobre la elección de dip. al Congreso |
| 1875 | 4 | 154/0 | 3 | P.E. Bs. As. Convoca a elecciones para diputados nacionales |

## 1874 presidencial: no hay actas ni registros en el índice

Solo logística: leg. 5, exp. 272/0 (Cám. Sen., copia del acta de insaculación para las elecciones de presidente y vice, 7 fs.), leg. 10, exp. 476/0 (nómina de las mesas receptoras, 10 fs.), leg. 11, exp. 516/0 (Colegio electoral, organización, 26 fs.), leg. 1, exp. 10/0 (insaculación de mesas escrutadoras de elecciones nacionales).

## No se anotan

Decenas de «J.P. de X. Remite acta y registro de elecciones municipales» (1868-1869), reelecciones de jueces de paz y empadronamiento. Están en el OCR si hacen falta.

## Lo que no cubren estos índices

Los índices a la venta van de 1864-1866 a 1910: no tienen 1862 ni el Estado de Buenos Aires (1852-1861). Solo se bajaron 1868, 1869 y 1874-75. Para las otras presidenciales faltan 1880-1881, 1886, 1892 (A y B), 1898, 1904 y 1910.
