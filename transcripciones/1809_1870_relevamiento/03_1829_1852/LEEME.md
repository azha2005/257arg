# Relevamiento electoral 1829–1852 (`03_1829_1852`)

Relevamiento y transcripción visual de resultados electorales primarios de la etapa 1821–1852 (con exclusión expresa de Buenos Aires Ciudad 1829, ya en `transcripciones/1829/`, y Buenos Aires 1827, ya en `transcripciones/1827/`).

- **Directorio de crudos y renders (`raw_dir`)**: `fuentes/digital_1809_1870/03_1829_1852/` (`1.512` PDFs de BNMM, `4` archivos de IA, `1` tomo de Ravignani, `6` PDFs académicos, `127` PNGs de lectura visual en `renders/` y `png/`).
- **Validación**: `validate_03.py` ejecutado sobre los 5 CSV tras la última edición (`ALL VALIDATION CHECKS PASSED!`, `132` filas de datos totales, UTF-8 sin BOM, 17 columnas exactas, `metodo_lectura=visual_png`, sin conversión de `s/d` o vacíos a `0`, cierres aritméticos verificados).

---

## 1. Archivos CSV generados (`out_dir`)

| Archivo | Filas | Elección / cobertura | Fuente principal verificada en PNG | Notas metodológicas |
|---|---:|---|---|---|
| `academicos_campana_1830_1844.csv` | 36 | Campaña bonaerense 1830–1844: Quilmes (1830, 1837–1839), San Antonio de Areco (1833, 1838, 1844), Azul y Tapalqué (1837–1844), Frontera sur (1838) y 12ª Sección de campaña (1842) | Santilli (2008, *Prohistoria* 12, Cuadro 2), Garavaglia (2005, *Bol. Ravignani* 27), Lanteri (2008, *Prohistoria* 12, Cuadros 1–3) | `s/d` conservado con `votos_num`/`votantes_num` vacíos (Tapalqué 1837/1840; Vecino, Pila, Dolores, Monsalvo y F. Independencia en 1842). `800*` corresponde a Azul y Tandil juntos en 1837. En Areco 1833 la fuente primaria suma `301` pero Garavaglia corrige a `303` en nómina; en 1844 lista nominal `436` vs informe final `442`. |
| `bsas_1835_plebiscito.csv` | 3 | Plebiscito suma del poder público, Ciudad de Buenos Aires (`1835-03-26/28`) | *La Gaceta Mercantil* (`BNA_S001196977_18350330N3543.pdf`, p. 2), confirmado en `18350403N3547` y `18350418N3568` | Total ciudad: `9.316` a favor, `4` en contra, `9.320` votantes totales. Se revisaron visualmente los números del 2 al 11 de abril de 1835 y *El Nacional* (1–6 abr): no se publicó desglose parroquial (la Sala remitió los registros originales al Archivo el 1-abr). Nota manuscrita en `18350407N3550A` p. 2 nombra a los 4 disidentes; la campaña no votó (12.000 es estimación editorial). |
| `bsas_1842_noviembre_ciudad.csv` | 13 | Legislativa provincial Ciudad – 20ª Legislatura (`1842-11-27`) | *La Gaceta Mercantil* (`BNA_S001196977_18421130N5759.pdf`, p. 2; recorte 240 DPI `gm1842_1130_crop_p2_col1_bot.png`) | Testimonio oficial del escrutinio general firmado por Juan Bautista Montaner: 13 candidatos electos entre `5.265` y `5.253` votos (incluye Gaete `5.264` y Vidal `5.264`). Voto múltiple por lista única: no sumar entre candidatos. |
| `bsas_1852_abril_ciudad.csv` | 73 | Legislativa provincial Ciudad (`1852-04-11`) | *El Progreso* (`BNA_S001186807_18520414N009.pdf`, p. 2; recortes 240 DPI `prog1852_0414_crop_p2_col34_top/bot.png`) | Acta oficial completa de escrutinio general: 10 candidatos compartidos (`7.360`–`7.343`), 14 opositores electos (`3.965`–`3.809`), 14 ministeriales no electos (`3.348`–`3.325`) y 35 votos dispersos (`5`–`1`), con diferencia en Marcelo Gamboa (`7.359` en acta vs `7.357` en oficio). No sumar votos entre candidatos. |
| `bsas_1852_mayo_complementaria.csv` | 7 | Legislativa provincial complementaria Ciudad (`1852-05-16`) | *El Progreso* (`BNA_S001186807_18520519N038.pdf`, p. 2; `prog_18520519_p2.png`) | Acta oficial completa: 7 candidatos (`Vicente Ortega 1426`, `Juan María Gutiérrez 1233`, `Cayetano Cazón 1127`, `Mariano Marín 250`, `Luis Boado 101`, `Salustiano Cuenca 63`, `Andrés Ferreyra 50`). No sumar votos entre candidatos. |

**Total relevado en CSV**: `132` filas de datos en `5` archivos.

---

## 2. Fuentes revisadas sin cifras de voto popular primario (y hallazgos indirectos/cualitativos)

Se documentan los resultados negativos verificados en texto e imagen para evitar búsquedas duplicadas:

1. **Buenos Aires – Campaña de julio de 1829**:
   - *El Tiempo* (BNMM `001347775`): la colección termina el `1829-07-28` (`N338`), con el escrutinio de Ciudad ya transcripto en `transcripciones/1829/`.
   - *El Lucero* (BNMM `001186263`): inicia el `1829-09-07`, posterior al Pacto de Barracas (`24-ago`) y la instalación del Senado Consultivo.
   - *La Gaceta Mercantil* (BNMM `001196977`, jul–sep 1829) y *The British Packet* (BNMM `001219212`, `18290801N0154.pdf` p. 1 y números posteriores): registran que la lluvia del 26-jul impidió comicios en varios pueblos y que tras el 29-jul se aguardaban actas de campaña; el proceso quedó desplazado por el Pacto de Barracas sin publicación de escrutinios de campaña.
2. **Buenos Aires 1830–1850 (BNMM e Internet Archive)**:
   - *Diario de Sesiones de la Junta de Representantes 1844* (IA `diariodesesione06reprgoog`, 128 pp.): inspeccionadas visualmente `pp. 8, 9, 73, 122, 123, 127`; solo trae decretos de aprobación de la elección de `1843-12-08` y de las secciones de campaña 4ª, 12ª y 13ª con nómina de electos, sin cifras de votos.
   - *El Lucero* (`001186263`, ventanas mar–may y nov 1830–1833): `18310511N0482` p. 3 publica decretos de aprobación de las secciones de campaña del `17-abr-1831` con electos (Flores, San Isidro, Morón/Matanza/San Fernando/Conchas, Ensenada/Quilmes/Magdalena, Luján/Guardia/Lobos, San Nicolás/San Pedro/Baradero, Arrecifes/Salto/Pergamino/Rojas/Areco), invocando «voto unánime» sin cifras; `18320505N0763` p. 3 y `18330520N1065`/`0523N1068` traen incorporaciones y dictámenes cualitativos sin escrutinios numéricos.
   - *La Gaceta Mercantil* (`001196977`, ventanas 1830, 1833, 1838, 1842, 1844, 1850; cierra el `1852-02-02`): en `18330520N2992` pp. 2–3 aparece el dictamen del 18-may sobre los comicios del 28-abr-1833 por parroquia y 12 secciones de campaña (observaciones cualitativas sobre listas rivales y doble concurrencia en Socorro, sin cifras de votos); en `18380519N4480` p. 2 consta la elección **indirecta** de gobernador de Mendoza del 18-mar-1838 (Sala y Electores: Justo Correas `32`, Nicolás Guiñazú `1`; excluida de CSV por no ser voto popular primario); en 1844 y 1850 las elecciones anuales pasaron a diciembre y los escrutinios de 1850 en abr–may refieren a Francia (`18500403N7911`, `18500530N7959`).
   - *El Nacional* (`001186488`, 1835–1836): sin tablas de escrutinio primario en las ventanas revisadas.
3. **Buenos Aires 1852 – Campaña y junio–noviembre**:
   - *El Progreso* (`001186807`, `18520415N010`–`0417N012` p. 2) publica únicamente las nóminas de diputados electos en las secciones 1ª–10ª de campaña (sin cifras de sufragios); los números de fines de junio de 1852 de *El Progreso* (`0628`, `0630`), *La Prensa Nacional* (`0628`, `0629`) y *El Federal* (`0628`) no traen escrutinios de la complementaria convocada para el 27-jun. Se mantiene en este relevamiento el foco estricto en voto popular primario (se excluyó también la votación interna del Crédito Público en `18520512`).
4. **Otras provincias 1821–1852**:
   - *Registro Oficial de la Provincia de Santa Fe* Tomo I, 1815–1847 (IA `tomo-i-registro-oficial-de-la-provincia-de-santa-fe-1815-al-an-o-1847-santa-fe-1888`, 487 pp.): normas electorales y designaciones por «unanimidad» o «pluralidad», sin cifras primarias de votos.
   - *Registro Oficial del Gobierno de Corrientes* (BNMM `001211097`, años 1834, 1836, 1837 y 1838): decretos de convocatoria (p. ej. `1836-08-25`, p. 23) y sufragios fúnebres en 1837–1838, sin escrutinios numéricos.
   - *Asambleas Constituyentes Argentinas*, Tomo IV (`asa4`, Convención de Santa Fe 1828–1829): descargado desde `bibliotecadigital.gob.ar` (`asambleas-constituyentes-argentinas_t04_1937.1.pdf`, 1.564 pp.; `ravignanidigital.com.ar` devolvió HTTP 403); revisadas pp. 1–255 sin cifras primarias en actas ni poderes.

---

## 3. Pendientes para Wikipedia Library y repositorios físicos (AGN / AHPBA)

- **Bibliografía bajo paywall o edición impresa**:
  - Marcela Ternavasio (2002), *La revolución del voto. Política y elecciones en Buenos Aires, 1810–1852* (Siglo XXI): citada en Lanteri (2008, p. 21 n. 15) con totales provinciales de campaña (1838 = `10.550`, 1839 = `5.750`, 1842 = `11.000`) y actas agregadas.
  - Daniel Santilli (2008), tesis doctoral *Desde abajo y desde arriba... Quilmes 1780–1840* (enlace Ravignani con 404) y *Quilmes: una historia social I* (El Monje Editor).
  - Sol Lanteri (2011), *Un vecindario federal. La construcción del orden rosista en la frontera sur de Buenos Aires (Azul y Tapalqué)* (Prohistoria).
  - Artículos de Jorge Gelman, Juan Carlos Garavaglia, Oreste Cansanello y Ricardo Salvatore en *HAHR* / *Journal of Latin American Studies* / *JSTOR* vía Wikipedia Library.
- **Documentación manuscrita de archivo**:
  - **AGN Sala X**: registros electorales de campaña de Buenos Aires (`X-30-7-7`, `X-30-7-8`, `X-43-10-3`, `X-43-10-4`, `X-20-10-1`) y actas parroquiales del plebiscito de 1835 remitidas por la Sala al Archivo.
  - **AHPBA**: actas originales de la Sala de Representantes y mesas de campaña (p. ej. `48-5-60` citada por Garavaglia para Areco 1844; secciones 1ª–10ª de abril de 1852).
