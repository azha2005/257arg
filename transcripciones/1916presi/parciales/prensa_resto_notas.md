# Relevamiento `prensa-resto` — Electores de presidente (2 de abril de 1916)

Relevamiento sistemático de la prensa ya disponible en `_local/`, Internet Archive y CEHTI (excluyendo *Crítica*, a cargo de `@critica`) para cubrir los 127 polígonos hoy en gris de `mapas/mapa1916/`. Todas las cifras transcriptas en `transcripciones/1916presi/parciales/prensa_resto.csv` fueron leídas **a ojo** sobre recortes nativos en `_local/otros1916/barrido2/img/`.

## 1. Resumen de hallazgos incorporados (`prensa_resto.csv`)

Se rescataron **30 nuevos departamentos** en **7 provincias** (reduciendo los polígonos en gris de **127 a 97**):

| Provincia | Rescatados | Faltantes previos -> Restantes | Departamentos incorporados |
|---|---:|---:|---|
| Corrientes | 13 | 17 -> 4 | Bella Vista, Capital, Concepción, Curuzu Cuatia, Esquina, General Paz, Ituzaingo, Lavalle, Mburucuya, Monte Caseros, Paso de los Libres, San Miguel, Santo Tomé |
| Salta | 5 | 21 -> 16 | Capital (35/35 mesas), Chicoana (7/8 mesas), La Candelaria (4/4), La Viña (6/6), Metan (8 mesas parciales) |
| Jujuy | 4 | 6 -> 2 | Humahuaca (6/6 urnas), Rinconada, Santa Catalina, Yavi |
| Catamarca | 4 | 12 -> 8 | Capayan (7/8 mesas), Paclin, Poman, Tinogasta (inicial LE + 2 mesas electores LP) |
| San Juan | 2 | 15 -> 13 | Capital, Chimbas (1 urna) |
| Santa Fe | 1 | 4 -> 3 | Las Colonias |
| San Luis | 1 | 8 -> 7 | La Capital |
| Córdoba | 0 | 4 -> 4 | — |
| Entre Ríos | 0 | 14 -> 14 | — |
| Santiago del Estero | 0 | 26 -> 26 | — |
| **Total** | **30** | **127 -> 97** | |

---

## 2. Cobertura exhaustiva por fuente revisada

### A. *La Época* (abril–mayo de 1916 en IA)
- **Inventario revisado**:
  - Números de abril de 1916 en IA (`LaEpoca_BuenosAires_19160403` a `19160429`): existen 23 ejemplares. No existen en IA los días `09`, `16`, `21`, `23` y `30` (domingos y Viernes Santo; en `_local/otros1916/ocr/` los archivos de `0409` y `0416` son páginas HTML 404).
  - Se indexaron los `_hocr_searchtext.txt.gz` de `_local/otros1916/ocr/` (3–18 abr) y se descargaron los `_djvu.txt`, `_hocr_searchtext.txt.gz` y `_hocr_pageindex.json.gz` de `19` al `29` de abril en `_local/otros1916/barrido2/ocr/`.
  - Se revisaron también los `_djvu.txt` disponibles de `19160501` a `19160515` (sin `07` ni `14`): sin cuadros departamentales de electores.
- **Hallazgos incorporados** (verificados a ojo en `_local/otros1916/barrido2/img/`):
  - `le160404_l00.jpg` y `le160404_l00_col2.jpg` (4-abr p. 1) + `le160404_l03_ctes_cap.jpg` (4-abr p. 4):
    - **Corrientes — Capital**: `Demócratas 2016, Autonomistas 1255, Radicales 1043` en p. 1 (p. 4 imprime `autonomistas, 1265`; Cantón diputados coincide en `1255`). El despacho previo de p. 4 (`1326 / 869 / 963`) era un parcial antes de escrutar la sección rural.
    - **San Juan — Capital**: `Electores: Radicales 1132, Concentración 873, Socialista 78` (p. 1; explícito en electores).
  - `le160404_l03_der.jpg` (`zoom_salta_cap_0404.png`, `zoom_salta_0404_tight.png`, 4-abr p. 4) y `le160405_l03_sj_sal.jpg` (5-abr p. 4):
    - **Salta — Capital**: suma de las 35 mesas explícitas de electores (`Rectoral` 1–19 en 4-abr y 5-abr mesa 16 = `1.126 / 798` + `Candelaria` 1–16 en 5-abr = `974 / 724`): `UCR 2100, PDP 1522` (departamento completo; el «mesa 20» impreso en diputados el 4-abr ocupa el lugar tipográfico de la mesa 2, y `58-D` p. 6 confirma 19 mesas de Rectoral con 1.112 Outes). En Rectoral mesa 3 electores el primer dígito provincial tiene el trazo superior roto y parece `33` (`1.522`; si fuera `23` daría `1.512`, pero Cornejo mesa 3 da `33` y el parcial de p. 1 en `le160404_l00.jpg` da `755` frente a `754` con `33`). Con 58-D diputados: `2075 / 1566`.
    - **Catamarca — Capayán** (`261 / 450`, 7 mesas escrutadas, mesa 8 protestada) y **Paclín** (`358 / 258`), ambos sin explicitar electores vs diputados (con reserva).
    - **San Juan — Chimbas** (5-abr p. 4): `Escrutóse la urna de Chimbas, que tiene los sellos rotos por descuido, dando 54 votos a los oficialistas y 84 a los radicales` (`UCR 84, CON 54`, 1 urna, sin explicitar categoría; con reserva).
  - `le160406_l00_cat2.jpg` (6-abr p. 1):
    - **Catamarca — Pomán** (`266 / 467`, sin explicitar categoría; Cantón diputados da `262 / 567`) y **Tinogasta** (`769 / 809`, «dos mesas fueron protestadas»; combinado con las 2 mesas de electores de LP 7-abr p. 12 `148 / 147` da `917 / 956`). El mismo cuadro provincial del 6-abr iguala exactamente `DIPUTADOS` y `ELECTORES` (`Radicales 5.625, Concentración 8.714`).
  - `le160407_l15_sal_er.jpg` (`zoom_salta_0407_elect.png`, `zoom_salta_0407_right.png`, 7-abr p. 16):
    - **Salta — La Viña** (6/6 mesas: `La Viña` 1–3 + `Coronel Moldes` 1–3 = `UCR 292, PDP 365`), **La Candelaria** (4/4 mesas = `UCR 110, PDP 284`), **Chicoana** (`Chicoana` 1–5 + `Carril` 1–2 = `UCR 324, PDP 523`, con reserva por `63` en Carril m. 1 vs `69` y faltante mesa 6.ª «no llegó»), **Metán** (`Metán` 1–6 + `Galpón` 1–2 = `UCR 396, PDP 403`, con reserva por `.60` en Metán m. 6.ª frente a `69` en diputados y faltantes mesa 7.ª reservada + distrito San José de Orquera).
  - `le160411_l00_ctes.jpg` (11-abr p. 1) y `le160412_l00_ctes_sf2.jpg` (12-abr p. 1):
    - **Corrientes — General Paz**: 13 urnas en LE 11-abr (`390 / 519 / 1127`) + 1 mesa suspendida en LE 12-abr (`33 / 28 / 93`) = `UCR 423, CON 547, PDP 1220` (LP 11-abr p. 10 imprime `394` para esas 13 mesas = `427` con la suspendida).
    - **Corrientes — Monte Caseros** (12-abr p. 1): `UCR 421, CON 163, PDP 634` (quedó suspendida una mesa).
    - **Corrientes — San Miguel** (12-abr p. 1): `UCR 282, CON 343, PDP 241` (confirmado también por LP 12-abr pp. 11–12).
    - **Santa Fe — Las Colonias** (12-abr p. 1): `Disidentes 2.707, U. C. R. 1.262, Demócratas 505`. El acumulado de `DIS` en el mismo despacho sube de `22.423` (los 15 departamentos de `laprensa_departamentos.csv`) a `25.131` (`22.423 + 2.707 = 25.130`), demostrando que la cifra corresponde a Electores (diputados Cantón: `2.635 / 1.268 / 499`).
- **Despachos de *La Época* descartados explícitamente**:
  - `4-abr p. 1` (`le160404_l00.jpg`): «CATAMARCA. El escrutinio de la capital arroja el siguiente resultado: Electores radicales 1.229, concentración 3.522, socialistas 54» — es un acumulado provincial parcial mal rotulado como capital (Catamarca Capital tuvo ~2.414 votos totales en diputados).
  - `4-abr p. 4` (`le160404_l03_der.jpg`): **Catamarca — Santa Rosa** («en tres mesas escrutadas la Concentración obtuvo 236 votos», omite radicales) y **La Paz** («en tres mesas, radicales 190, concentración 196», parcial muy incompleto frente a ~1.300 votos totales en Cantón).
  - `5-abr p. 4` (`le160405_l02.jpg`, `le160405_l03.jpg`): **Entre Ríos — Concordia** (`cómputos calculados comité radical`) y **Corrientes — Bella Vista** (`1.717 / 177 / 170`, comunicado partidario) — no son escrutinio oficial de la Junta.
  - `5-abr p. 2` (`le160405_l02_juj.jpg`): **Jujuy** `Electores: Radicales 333, Conservadores 492` — acumulado parcial sin identificar departamento.
  - `7-abr p. 16` (`le160407_l15_sal_er.jpg`): **Entre Ríos — Paraná (ciudad)** (`radicales 2.883, demócratas 1.864, socialistas 144`, 34 mesas de la ciudad) — no cubre Paraná campaña (la geometría de 1914 tiene un único polígono `Paraná`, donde campaña aportaba cerca de la mitad del padrón).
  - `19-abr p. 1` y `25-abr` (complementarias de Santiago del Estero y Empedrado/Corrientes): solo resultados aislados de mesas complementarias sin totales departamentales del 2 de abril.

### B. *La Prensa* (3 de abril al 20 de mayo de 1916 en `_local/lp1916/` e IA)
- **Inventario revisado**:
  - Se inspeccionaron los índices HOCR y `_djvu.txt` de los 48 números (`19160403` a `19160520`), verificando en particular las hojas de `4`, `5`, `6`, `13` y `14` de abril (en IA estos días tienen pocos folios escaneados: 8, 3, 10, 12 y 6 hojas respectivamente, con clasificados, guerra europea, Conferencia Panamericana y elecciones bonaerenses del 26 de marzo, sin cuadros departamentales presidenciales faltantes).
- **Hallazgos incorporados** (todos leídos a ojo en `_local/otros1916/barrido2/img/`):
  - **Corrientes — Bella Vista** (`lp160408_l04_ctes_r.jpg`, 8-abr p. 11): 13 urnas `UCR 742, CON 166, PDP 415` (4 anuladas, 3 suspendidas).
  - **Corrientes — Curuzú Cuatiá** (`lp160408_l04_ctes_r.jpg` 8-abr p. 11: 19 mesas `557 / 540 / 1155 / 28` + `lp160409_l11_ctes.jpg` 9-abr p. 12: 7 mesas `216 / 238 / 385`) = `UCR 773, CON 778, PDP 1540, PS 28` (1 anulada, 1 suspendida).
  - **Corrientes — Ituzaingó** (`lp160409_l11_ctes.jpg`, 9-abr p. 12): 11 mesas completas = `UCR 204, CON 217, PDP 747`.
  - **Corrientes — Santo Tomé** (`lp160409_l11_ctes.jpg`, 9-abr p. 12): 14 mesas = `UCR 434, CON 273, PDP 387` (1 urna anulada).
  - **Corrientes — Paso de los Libres** (`lp160409_l11_ctes.jpg`, 9-abr p. 12): 13 mesas completas = `UCR 681, CON 278, PDP 453`.
  - **Corrientes — Concepción** (`lp160411_l09_ctes_all.jpg`, 11-abr p. 10): 8 urnas = `UCR 576, CON 272, PDP 236` (confirmado por `le160411_l00_ctes.jpg`).
  - **Corrientes — Esquina** (`lp160412_ctes_esquina_claro.jpg` y `lp160412_ctes.jpg`, 12-abr p. 11): 15 mesas = `UCR 802, CON 231, PDP 719, PS 13` (3 urnas anuladas).
  - **Corrientes — Lavalle** (`lp160412_l11_col1.jpg`, 12-abr p. 12): 18 mesas = `UCR 994, CON 298, PDP 667` (2 anuladas; LE 12-abr p. 1 imprime `995 / 298 / 664`).
  - **Corrientes — Mburucuyá** (`lp160412_l11_col1.jpg`, 12-abr p. 12 + `le160412_l00_ctes_sf2.jpg`): 13 mesas = `UCR 555, CON 370, PDP 547`.
  - **Jujuy — Humahuaca** (`lp160408_jujuy_b.jpg` y `lp160408_jujuy_top.jpg`, 8-abr p. 6): `laprensa_departamentos.csv` había omitido el despacho de la parte superior de la columna 2 (`19160408`, 2 urnas restantes: `provinciales 164, radicales 111`), que sumado a las 4 urnas de la columna 1 (`347 / 205`) completa el departamento: `UCR 316, CON 511` (coincide con Cantón diputados `316 / 512` y cierra el acumulado provincial `3.108 / 4.158`).
  - **Jujuy — Rinconada, Santa Catalina y Yaví** (`lp160409_l10_jujuy.jpg`, 9-abr p. 11): el OCR había omitido los dos primeros departamentos; a ojo se leen los tres en el mismo despacho: **Rinconada** (`UCR 94, CON 198`), **Santa Catalina** (`UCR 44, CON 486`) y **Yavi** (`UCR 266, CON 394`).
  - **Catamarca — Tinogasta** (`lp160407_l11_sl_c3b.jpg`, 7-abr p. 12): aporta las 2 mesas protestadas explícitamente en electores (`148 / 147`) que completan la cifra de LE 6-abr (`769 / 809`).
- **Trampas y descartes verificados en *La Prensa***:
  - `16-abr leaf 10` (`lp160416_sf_tabla2.jpg`, cuadro «COMICIOS DE SANTA FE»): contiene cifras de **diputados nacionales** (coincide con `mapa1916dip`: Constitución `742/1101/1309`, General Obligado `329/911/2835`, Las Colonias `499/2635/1268`, Vera `230/1112/678`, San Jerónimo `1606` vs `1132` electores). Descartado.
  - `12-abr p. 11` (`lp160412_l10_sf_gobligado.jpg`): confirma textualmente *«Santa Fe, abril 11 — Faltan sólo por escrutar los departamentos de Vera, Las Colonias, General Obligado y Constitución. Estos departamentos serán mañana escrutados»*. El `13-abr` y los días siguientes *La Prensa* no publicó los despachos de Constitución, General Obligado ni Vera.
  - `7-abr p. 12` (`lp160407_l11_full.jpg`): **Córdoba — Juárez Celman** (`2175 / 530`) y **Cruz del Eje** informan solo diputados; **San Juan** (`25 de Mayo, Angaco Sud y Albardón`) no imprime cifras departamentales.
  - `7-abr p. 12` (`lp160407_l11_c3b.jpg`): **San Luis — Capital** (27 mesas, sin nombrar departamento en el encabezado): imprime `1.290` demócratas, `1.217` populares y `625` radicales (probable errata por `715`, que sí consta en *La Vanguardia* 7-abr p. 2).
  - `20-abr` (`1.251 / 1.148` Entre Ríos): acumulado de 24 mesas complementarias, no departamental.
  - `14-may` («Alegato radical» sobre Santiago del Estero): alegato sin cuadro departamental.

### C. *Diario Santa Fe* (abril de 1916 en `_local/otros1916/dsf/` e IA)
- Revisados los 28 números disponibles en IA (`DiarioSantaFe19160403` a `0430`; no existen `0421` ni `0422`):
  - Descargados y escaneados `_djvu.txt` / `_hocr_searchtext.txt.gz` del 19 al 30 de abril en `_local/otros1916/barrido2/ocr/` más inspección visual de `_local/otros1916/img/d12_02s.jpg`..`d15_03s.jpg` y `dsf160406_l01.jpg`.
  - El cuadro del 11–12 de abril termina en San Martín (sin `Constitución`, `General Obligado`, `Las Colonias` ni `Vera`); el 14 de abril publica solo el resumen provincial final. Sin filas nuevas ni desagregados de Entre Ríos o Corrientes.

### D. *La Vanguardia* (abril y mayo de 1916 en `_local/lv1916/` y CEHTI)
- Se revisaron `LV-Abril-1916.pdf` (224 págs., ya local) y `LV-Mayo-1916.pdf` (258 págs., descargado de `https://cehti.org/wp-content/uploads/2021/07/LV-Mayo-1916.pdf`, sin capa de texto). Se generaron hojas de contacto completas de abril y mayo y capturas en alta resolución (`lv04_p*_prov.png`, `lv05_may11_sde.png`).
- **Hallazgo incorporado**: `lv04_p054_sanluis3.png` (*La Vanguardia*, 7 de abril de 1916, p. 2, PDF p. 54): **San Luis — La Capital**: *«Con el escrutinio de las mesas de Barrancas, Varela, Beazley, Pencoso y Balde, se terminó con el departamento de la capital... Electores: Demócratas 1290, Unión Popular 1217, Radicales 715»* (diputados debajo: `1296 / 1292 / 1256 / 1234 / 700 / 692`, exactos con Cantón).
- Mayo de 1916 trae únicamente debates parlamentarios sobre los comicios de Santiago del Estero, Santa Fe, Mendoza y San Luis, sin cuadros departamentales de electores.

### E. *PBT*, *Caras y Caretas* y *La Protesta* (abril–mayo de 1916 en IA)
- Revisados sus `_djvu.txt` en IA (`PBT_19160401N592` a `19160520N599`, `Caras_y_Caretas_Buenos_Aires_1916-04-08_N_914` a `1916-05-06_N_918`, `laprotesta1916-IV` y `V`): **0 cuadros de escrutinio departamental** (cobertura puramente gráfica/editorial o sindical).

---

## 3. Notas de cotejo y reservas sobre filas existentes en `laprensa_departamentos.csv`

- **Corrientes — Goya** (fila 62 de `laprensa_departamentos.csv`, `1225 / 358 / 830`, *La Prensa* 11-abr, «Se suspendió el escrutinio de dos urnas y se anularon tres»): en `le160412_l00_ctes_sf2.jpg` (*La Época*, 12-abr p. 1) aparece **«Suspendida de Goya. — Autonomistas: Electores 6, diputados 6; Radicales: Electores 38, diputados 32; Demócratas: Electores 30, diputados 30»** (y *La Época* 11-abr p. 1 imprimía `258 / 1226 / 839` frente a `358 / 1225 / 830` de LP). Se deja constancia aquí sin duplicar ni editar `laprensa_departamentos.csv`.
- **Jujuy — Capital y San Antonio** (restantes): por aritmética del acumulado en *La Prensa* 7-abr p. 12 (`desp/juj.txt`), antes de escrutar El Carmen (`331/405`) y 5 mesas de San Pedro (`206/245`) el total acumulado ya sumaba `1.506` radicales y `1.840` provinciales, lo que implica `969` radicales y `1.190` provinciales combinados para **Capital + San Antonio** (coincidente con Cantón diputados `843+127 = 970` y `1016+180 = 1196`). Al no haberse publicado desagregados entre ambos departamentos en LP/LE, quedan los 2 polígonos en gris.
- **Santa Fe — Garay** (fila 71 de `laprensa_departamentos.csv`): ya resuelto en `laprensa_departamentos.csv` mediante *Diario Santa Fe* 11-abr p. 2 (`493 / 135 / 420`); no aparecieron cifras distintas en los números restantes de abril–mayo.
- **Córdoba — 4 faltantes** (`Cruz del Eje`, `General Roca`, `Juárez Célman`, `Río Seco`): sin cifras de electores en *La Época*, *La Prensa* ni *La Vanguardia* (solo diputados en LP 7-abr).

---

## 4. Los 97 polígonos aún faltantes (sin cifra departamental de electores en estas fuentes)

- **Santiago del Estero (26)**: 28 de Marzo, Aguirre, Atamisqui, Avellaneda, Banda, Belgrano, Capital, Choya, Copo, Figueroa, Guasayan, Jimenez, Loreto, Matara, Mitre, Moreno, Ojo de Agua, Pellegrini, Quebrachos, Rivadavia, Robles, Río Hondo, Salavina, San martín, Sarmiento, Silipica.
- **Salta (16)**: Anta, Cachi, Cafayate, Campo Santo, Cerrillos, Guachipas, Iruya, La Caldera, La Poma, Molinos, Oran, Rivadavia, Rosario de Lerma, Rosario de la Frontera, San Carlos, Santa Victoria *(excluye Pastos Grandes y San Antonio de los Cobres, territorio nacional de Los Andes en 1916)*.
- **Entre Ríos (14)**: Colón, Concordia, Diamante, Federación, Feliciano, Gualeguay, Gualeguaychu, La Paz, Nogoya, Paraná, Tala, Uruguay, Victoria, Villaguay.
- **San Juan (13)**: 25 de Mayo, 9 de Julio, Albardón, Angaco Norte, Angaco Sud, Calingasta, Concepcion, Jachal, Rivadavia, Santa Lucía, Trinidad, Ullum, Valle Fértil.
- **Catamarca (8)**: Ambato, Ancasti, Capital, El Alto, La Paz, Piedra Blanca, Santa Rosa, Valle Viejo *(excluye Antofagasta de la Sierra, territorio nacional de Los Andes en 1916)*.
- **San Luis (7)**: Ayacucho, Belgrano, Chacabuco, Coronel pringles, Gnral.Pedernera, Junin, Libertador Gral.Sn Martín.
- **Corrientes (4)**: Empedrado, Itati, San Cosme, San Luís del Palmar.
- **Córdoba (4)**: Cruz del Eje, General Roca, Juárez Célman, Río Seco.
- **Santa Fe (3)**: Constitución, General Obligado, Vera.
- **Jujuy (2)**: Capital, San Antonio.
