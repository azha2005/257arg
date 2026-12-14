# Extracción CRL *La Nación* 19–25 de abril de 1916 (Electores de presidente, 2 de abril de 1916)

- **Fuente revisada**: `e:\dataeleccproyecto\_local\crl1916\LN\`, 7 números tardíos (`LN_1916-04-19` a `1916-04-25`), **148 TIFFs** en total (`20 + 20 + 18 + 26 + 22 + 20 + 22`).
- **OCR completo**: 148 `.txt` generados con Tesseract 5.5.0 en `_local/crl1916/ocr/ln-19a25/` y hojas de contacto visuales revisadas para las 148 páginas (asegurando que no quedaran cuadros sin detectar).
- **Lectura visual**: Cada tabla, despacho y párrafo relevante fue recortado a PNG en `_local/crl1916/crops/ln-19a25/` y leído dígito por dígito a ojo.

---

## 1. Resumen de hallazgos respecto a los 85 polígonos grises y mejoras pedidas

1. **¿Aparece algún cuadro departamental completo nuevo de los 85 grises?**
   - **No.** En la semana del 19 al 25 de abril de 1916, *La Nación* ya había cerrado la publicación de los escrutinios departamentales primarios del 2 de abril y cubre exclusivamente:
     1. Los escrutinios de las **elecciones complementarias** del **16 de abril** (Buenos Aires, Santa Fe, Entre Ríos, Santiago del Estero, Córdoba, Jujuy, San Luis) y del **23 de abril** (Corrientes).
     2. Las **proclamaciones finales provinciales** y totales de candidatos a electores y diputados nacionales.
     3. Crónicas, informes oficiales, denuncias de fraude y debates políticos sobre los colegios electorales (en especial Santiago del Estero, Santa Fe y Corrientes).
2. **Aportes departamentales parciales volcados a `ln_19a25.csv` (8 filas, TODAS parciales de mesas complementarias del 16-abr)**:
   - **Entre Ríos (7 departamentos, 25 mesas complementarias)**:
     - `Paraná` (mejora potencial de la fila existente `4.626 / 3.887 / 147`, cuya reserva ya mencionaba la convocatoria en María Grande y Hernandarias): 3 mesas de Paraná-Campaña (`Villa Hernandarias m.1` 33 UCR / 45 PDP; `m.2` 36 UCR / 35 PDP; `María Grande m.6` 22 UCR / 24 PDP) = **+91 UCR / +104 PDP**.
     - `Gualeguaychu` (14 mesas: Urdinarrain m.1,2,4; Ciudad m.1,3,4; Ciudad sur; Suburbios sur m.1,2; Suburbios norte m.1,2; Suburbios m.3/5a.; Ceibas Ibicuy; Pehuajó sur) = **768 UCR / 688 PDP / 2 PS**.
     - `Villaguay` (2 mesas: Mojones norte y Lucas sur) = **78 UCR / 35 PDP**.
     - `Nogoya` (1 mesa: Chiqueros) = **88 UCR / 80 PDP**.
     - `Feliciano` (2 mesas: Basualdo y Chañar) = **154 UCR / 171 PDP**.
     - `Tala` (2 mesas: Sauce sur y Raíces) = **72 UCR / 99 PDP**.
     - `Concordia` (`LN_1916-04-23`, p. 12: Villa Federal) = **57 UCR / 20 PDP** (y 1 en blanco).
   - **Jujuy (1 departamento, 2 mesas complementarias)**:
     - `Ledesma` (`LN_1916-04-19`, p. 9: `El Yuto` 2 UCR / 18 CON; `San Lorenzo` 1 UCR / 12 CON) = **+3 UCR / +30 CON** sobre la fila base de Ledesma (`236 / 353`).
3. **Aportes de concurrencia sin desglose partidario (no incluidos en CSV)**:
   - **Corrientes (12 departamentos en complementarias del 23 de abril, `LN_1916-04-25`, p. 10)**: cifras de votantes de la Jefatura de Policía (el escrutinio de la Junta aún no se realizaba): *Bella Vista 289, Concepción 167, Curuzú-Cuatiá 80, Esquina 195, Empedrado 118, Goya 418, La Cruz 114, Mercedes 83, Santo Tomé 115, San Luis 322, Lavalle 165, San Roque 76* (el despacho dice «2132 ciudadanos», la suma literal de los 12 parciales da 2.142). No aparece **San Cosme** ni resultado partidario de **Goya**.
   - **Santa Fe — Vera (5 mesas complementarias del 16 de abril, `LN_1916-04-19`, p. 9)**: cifras de sufragantes sin apertura completa de las 4 fuerzas: *Cañada Ombú 198, Colmena dos mesas 111 y 10, Margarita 48, Jobson 28* (el despacho dice «total de 403 sufragantes», la suma literal es 395; agrega que según los disidentes 353 votantes borraron a Araya y Ferrarotti votando solo por Mosca y Cepeda).
   - **Santa Fe — General Obligado**: sin cuadro directo en estas 7 ediciones; aparece extensamente en prosa por denuncias penales de fraude en *Guillermina, Villa Ana, El Toba, Intiyaco, Tartagal, Florencia y Villa Ocampo* (`LN_1916-04-19` p. 9; `04-20` p. 9; `04-24` p. 9; `04-25` p. 10).

---

## 2. Totales provinciales, proclamaciones y balances en prosa registrados (con recorte verificado)

### Jujuy (`LN_1916-04-19`, p. 9 — `LN_1916-04-19_p0009_jujuy.png`, `_jujuy_3x.png`)
- **Despacho** (`Jujuy, 18`): Escrutinio de las 2 mesas complementarias de Ledesma (`El Yuto` y `San Lorenzo`) y proclamación final de la Junta:
  - **Diputado**: Ángel E. Puch (provincialista) 5.641 [o 5.341? dígito poco nítido, cf. 61 % citado abajo], Dr. Ernesto Claros (radical) 3.503.
  - **Electores provincialistas**: Napoleón Álvarez Soto **5.336**, Manuel Iturbe **5.335**, Alberto Zabala / Leopoldo Bárcena / Vicente Cabrera / Sergio F. Alvarado **5.334**. *(Nota: `wiki_provincias_1916.json` trae 5.265).*
  - **Electores radicales**: Mateo Córdova / Delfín Carrillo / Juan A. Padilla **3.505**, Froilán Calvetti / Serapio Pinto / Mario Romano **3.504**. *(Nota: `wiki_provincias_1916.json` trae 3.501).*
  - Proclamados los 6 provincialistas + 2 radicales (Córdova y Carrillo por sorteo entre los 3 de 3.505). Protesta radical agregada al acta sin invalidar. Sin desglose para **Capital** ni **San Antonio**.

### Santa Fe (`LN_1916-04-19` p. 9; `04-20` p. 9; `04-23` p. 12; `04-24` p. 9; `04-25` p. 10)
- `LN_1916-04-20`, p. 9 (`_sf_ba_sj.png`, `_er_sl_cba.png`): Tras escrutar las 8 urnas complementarias (anulando la 1.ª de Colmena con «siete votos», quedan 7 mesas combinadas de Rosario, Constitución y Vera = electores Disidentes 151, Oficialistas 364, Demócratas 176, Socialistas 17), el **total provincial definitivo de electores** resulta:
  - **Radicales disidentes**: **28.267** (lista completa Boldán 28.659 a Acosta 27.396 según recuento nominal, aunque el cuadro resumen oficial dice **28.267**; verifica a ojo en `sf_ba_sj.png`).
  - **Radicales oficialistas**: **24.454**
  - **Demócratas**: **22.337**
  - **Socialistas**: **1.963**
- Prosa continua (`04-20` p. 9, `04-23` p. 12, `04-24` p. 9, `04-25` p. 10): Debate sobre los 19 electores disidentes (fórmula Irigoyen–Luna), acusación criminal de Martínez Zuviría por los comicios de General Obligado (*Guillermina, Villa Ana, El Toba, Intiyaco, Tartagal, Florencia, Villa Ocampo*) y defensa gubernista alegando pases en el padrón nacional.

### Santiago del Estero (`LN_1916-04-20` p. 9; `04-21` p. 8; `04-22` p. 16; `04-25` p. 10)
- `LN_1916-04-20`, p. 9 (`_santiago_top.png`, `_santiago_bot.png`, `_sgo_figueroa_zoom.png`) — `Santiago del Estero, 19`:
  - **Electores** (tras escrutar las complementarias de **Diaspa** [San Martín], **Malbrán** [Aguirre] y **Clodomira** [Figueroa]): **Radicales 15.100**, **Unión Democrática 15.089** (mayoría de 11 votos; el vocal Baltasar Ábalos votó en disidencia por la nulidad de Diaspa).
  - **Diputados**: D. J. Beltrán (U. D.) 15.142, O. Cordero (R.) 14.710, S. E. Corvalán (R.) 14.700, Olmedo (U. D.) 14.547.
  - **Informe del gobernador Álvarez** al ministro del Interior: relata los incidentes en *Diaspa* (San Martín), *Malbrán* (Aguirre) y *Clodomira* (Figueroa), **sin cifras de votos por departamento o mesa**.
- `LN_1916-04-21`, p. 8 (`_er_sgo.png`) — `Santiago del Estero, 20`: Proclamación definitiva con leve rectificación: **+2 votos a los electores radicales (15.102)** y **+1 voto a los de la Unión Democrática (15.090)**. Progresistas y socialistas sin variación.
- `LN_1916-04-22`, p. 16 (`_ecos_sgo.png`): Editorial «Ecos del Día: Las elecciones de Santiago del Estero» comentando el margen de 11 votos (sin cifras nuevas).

### Entre Ríos (`LN_1916-04-20` p. 8–9; `04-21` p. 8; `04-22` p. 16–17; `04-23` p. 12; `04-24` p. 9)
- `LN_1916-04-20`, p. 8 (`_provincias.png`): Nota breve señalando baja participación en las complementarias (<50 % del 2 de abril).
- `LN_1916-04-20`, p. 9 (`_er_4x_a.png`, `_er_4x_b.png`): Detalle de **24 mesas complementarias** en 6 departamentos (volcadas a `ln_19a25.csv`) más **totales generales provinciales provisionales** (faltando 1 urna de Villa Federal, Concordia):
  - **Electores**: **Demócratas 21.730**, **Radicales 26.338** (o 26.333, último dígito poco nítido; `26.338 + 57` de Villa Federal = `26.395` / `21.730 + 20 = 21.750`), **Socialistas 626**.
  - **Diputados**: Damián P. Garat (D) 21.750, Juan V. Atencio (R) 26.341, Carlos A. Rossi (S) 639.
- `LN_1916-04-23`, p. 12 (`_villafederal_zoom.png`): Escrutinio de la urna faltante de **Villa Federal (Concordia)**: radicales **57**, demócratas **20**, en blanco **1**; y proclamación de los 22 electores (15 radicales + 7 demócratas) y diputado Juan V. Atencio.

### Buenos Aires (`LN_1916-04-20`, p. 9 — `_santiago_top.png`, `_santiago_bot.png`)
- **22 partidos / 33 mesas complementarias** del 16 de abril + **totales generales provinciales de electores**: **Conservadores 91.816**, **Radicales 85.375**, **Socialistas 7.153**, **Socialista argentino 348**. *(No se vuelca al CSV porque la provincia de Buenos Aires está 100 % cubierta en `datos_1916p.py`).*

### Córdoba (`LN_1916-04-22`, p. 17 — `LN_1916-04-22_p0017_cordoba.png`)
- `Córdoba, 21`: Escrutinio definitivo tras las complementarias del 16 de abril, solo totales provinciales (sin apertura departamental):
  - **Electores**: **Radicales 46.367** (Duffy) a **46.341** (Palacio); **Demócratas 21.249** (Echegoyen) a **18.938** (A. Funes); **Socialistas 623**.
  - **Diputados**: Radicales 46.361..46.049; Demócratas 20.942..17.076; Socialistas 627..605.

### San Luis (`LN_1916-04-23` p. 12 — `_c4_top.png`; `LN_1916-04-24` p. 9 — `_sanluis_zoom.png`)
- `San Luis, 22` (`04-23` p. 12): Se anula la mesa complementaria de **Paso Grande** (Libertador Gral. San Martín) por diferencias entre actas y urnas; en las **8 mesas restantes** votaron **811 ciudadanos** (sin desglose partidario por mesa/depto). Totales provinciales definitivos:
  - **Electores**: **Demócratas 6.642**, **Unión Popular 6.082**, **Radicales 3.030**.
  - **Diputados**: Demócratas Garro 6.617, Arancibia 6.593; Populares Pastor 6.140, Mora 6.106; Radicales Quiroga 3.008, Taboada 2.987.
- `San Luis, 23` (`04-24` p. 9): Proclamación de los electores: Demócratas (Landaburu, Daract, Taboada y Mora **6.642**, Lucero **6.640**, Poblet **6.617**, Páez Rivarola **6.616**); Populares (Moyano y Green **6.080**, Suárez **6.079**). La Unión Popular protestó la elección. *(Nota: en `laprensa_departamentos.csv`, `Unión Popular` mapea a `CON` y `Demócratas` a `PDP`).*

### Corrientes (`LN_1916-04-20` p. 10; `04-21` p. 8; `04-22` p. 17; `04-23` p. 12; `04-24` p. 9; `04-25` p. 10)
- Extensa cobertura sobre el conflicto de poderes, la intervención federal (Saénz Valiente), la abstención liberal, la participación autonomista y la alianza vidalista-radical en **Goya** (`04-23` p. 12).
- `LN_1916-04-24`, p. 9 (`_santa_fe_sl.png`): En las complementarias del 23 de abril (25 mesas convocadas), no funcionó la mesa 13 de **Monte Caseros** por falta de presidente.
- `LN_1916-04-25`, p. 10 (`_corrientes_zoom.png`): Parte policial de concurrentes en 12 departamentos (detallado en §1.3), sin escrutinio partidario todavía.

### Otras provincias (verificación negativa para 2-abr presidente)
- **La Rioja (`LN_1916-04-24` p. 9; `LN_1916-04-25` p. 9 — `_rioja.png`)**: Entrega de diplomas a los diputados nacionales electos (Félix de la Colina y José M. Jaramillo) y escrutinio de **elecciones provinciales de diputados del 16 de abril** (Capital, Gral. Ocampo, San Martín, Vélez Sársfield, Chilecito, Lavalle, Castro Barros — **descartado, no son electores de presidente**).
- **Salta (`LN_1916-04-19` p. 8; `04-21` p. 7; `04-22` p. 16; `04-25` p. 9)**: Sin datos electorales nacionales; solo noticias administrativas, viaje de senadores/diputados electos y asamblea radical.
- **San Juan (`LN_1916-04-20` p. 8–9)**: Solo noticias sociales y conflicto legislativo por elección de senador nacional; sin cifras de electores.
- **Catamarca (`LN_1916-04-19` p. 8; `04-25` p. 9)**: Solo noticias locales de Capital y Copacabana; sin cifras de electores.
- **Mendoza / Tucumán / Buenos Aires provincial**: Noticias de elecciones provinciales/municipales o asambleas partidarias (`04-24` p. 9 Mendoza primer distrito; `04-25` p. 9 Tucumán 6-feb; `04-25` p. 13 La Plata 26-mar), descartadas por no ser electores presidenciales.

---

## 3. Inventario completo de las 7 ediciones revisadas (148 TIFFs)

| Fecha | Págs. | Páginas políticas/electorales principales | Hallazgo presidencial 2-abr |
|---|---:|---|---|
| **19-abr** | 20 | p. 8 (provincias, Ecos del Día Corrientes/padrón), p. 9 (Jujuy, Santa Fe/Vera, Corrientes, Movimiento Político) | **Jujuy** (2 mesas Ledesma + total prov.), **Santa Fe** (Vera 5 mesas concurrencia), prosa |
| **20-abr** | 20 | p. 8 (provincias, Ecos del Día Entre Ríos), p. 9 (Los Comicios Complementarios: Santiago, Bs. As., San Luis, Entre Ríos, Córdoba, Santa Fe), p. 10 (Corrientes) | **Entre Ríos** (24 mesas en 6 deptos + total prov.), **Santiago** (total prov. + informe), **Santa Fe** (total prov. + 7 mesas juntas), **Bs. As.** (22 partidos) |
| **21-abr** | 18 | p. 7 (provincias), p. 8 (Entre Ríos, Santiago proclamación, Corrientes), p. 9–10 (Semana Santa / varios) | **Santiago** (rectificación +2/+1 y proclamación), prosa |
| **22-abr** | 26 | p. 15 (guerra), p. 16 (provincias, Ecos del Día Santiago, La Futura Presidencia [EE. UU. 1877]), p. 17 (Córdoba, Entre Ríos senadores, Corrientes memorial) | **Córdoba** (total prov. definitivo tras complementarias), prosa Santiago y Corrientes |
| **23-abr** | 22 | p. 10 (guerra), p. 11 (provincias/Ecos del Día), p. 12 (Corrientes, San Luis, Santa Fe, Entre Ríos) | **Entre Ríos** (Concordia/Villa Federal 1 mesa + proclamación), **San Luis** (total prov. + 8 mesas 811 vot.), prosa Santa Fe y Corrientes |
| **24-abr** | 20 | p. 8 (guerra/varios), p. 9 (provincias, Corrientes complementarias 23-abr, San Luis proclamación, Movimiento Político coalición/Santa Fe), p. 10 (varios) | **San Luis** (proclamación electores), **Corrientes** (Monte Caseros m.13 no funcionó), prosa Santa Fe |
| **25-abr** | 22 | p. 8 (exterior), p. 9 (provincias: La Rioja prov., Salta, Jujuy, Córdoba, Tucumán prov.), p. 10 (Ecos elecciones, Corrientes intervención, Santa Fe fraudes, Corrientes 24), p. 11 (bancas Diputados), p. 13 (La Plata) | **Corrientes** (concurrencia policial en 12 deptos del 23-abr), prosa Santa Fe/Santiago |
