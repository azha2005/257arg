# Relevamiento electoral digitalizado 1809–1870 (`transcripciones/1809_1870_relevamiento/`)

Índice maestro y cierre de auditoría del relevamiento 1809–1870 (actualizado 26-nov-2026).  
Script de control global: [`verificar_todo.py`](file:///e:/dataeleccproyecto/transcripciones/1809_1870_relevamiento/verificar_todo.py) (`python transcripciones/1809_1870_relevamiento/verificar_todo.py` -> **exit code 0**, `43` CSVs, `3.360` filas, `0` errores).  
Documento de traspaso operativo: [`HANDOFF.md`](file:///e:/dataeleccproyecto/transcripciones/1809_1870_relevamiento/HANDOFF.md).

---

## 1. Resumen por tramo

| Tramo | Carpeta | CSVs | Filas | PNGs en `raw_dir` | Verificador | Estado |
|---|---|---:|---:|---:|---|---|
| 1809–1820 | [`01_1809_1820/`](file:///e:/dataeleccproyecto/transcripciones/1809_1870_relevamiento/01_1809_1820/LEEME.md) | 8 | 739 | 293 | `verificador-a` (#49) | Aprobado |
| 1821–1828 (BA) | [`02_1821_1828_ba/`](file:///e:/dataeleccproyecto/transcripciones/1809_1870_relevamiento/02_1821_1828_ba/LEEME.md) | 4 | 970 | 385 | `verificador-a` (#49) | Aprobado |
| 1829–1852 | [`03_1829_1852/`](file:///e:/dataeleccproyecto/transcripciones/1809_1870_relevamiento/03_1829_1852/LEEME.md) | 5 | 132 | 127 | `verificador-a` (#49) | Aprobado |
| 1852–1861 (BA) | [`04_1852_1861_ba/`](file:///e:/dataeleccproyecto/transcripciones/1809_1870_relevamiento/04_1852_1861_ba/LEEME.md) | 9 | 435 | 283 | `verificador-b` (#58) | Aprobado |
| 1852–1860 (Confed.) | [`05_1852_1860_confed/`](file:///e:/dataeleccproyecto/transcripciones/1809_1870_relevamiento/05_1852_1860_confed/LEEME.md) | 7 | 235 | 431 | `verificador-b` (#50, #55) | Aprobado |
| 1862–1870 | [`06_1862_1870/`](file:///e:/dataeleccproyecto/transcripciones/1809_1870_relevamiento/06_1862_1870/LEEME.md) | 10 | 849 | 536+ | `verificador-b` (#59) + 2 subagentes (26-nov) | Aprobado |
| **Total** | | **43** | **3.360** | **2.055+** | | **Verificado** |

---

## 2. Índice maestro de CSVs (`43` archivos, `3.360` filas)

Todos los CSVs están en **UTF-8 sin BOM**, con **17 columnas estándar** (salvo `cabildo_abierto_18100522.csv`, de 8 columnas nominales), `0` ceros silenciosos, `0` duplicados de clave y método de lectura `visual_png` / `visual_png_crop` (`3.136` filas) o cotejo literal contra Wikisource (`224` filas).

### `01_1809_1820/` (8 CSVs, 739 filas)
1. `cabildo_abierto_18100522.csv` (`224` filas, 8 cols): votos nominales del Cabildo Abierto del 22-may-1810 cotejados vs Wikisource (`08.txt`).
2. `apoderados_18110919.csv` (`3` filas): electos del 19-sep-1811 (*Gaceta* t. II, sin cifras numéricas).
3. `asamblea_18120331_secciones_ba.csv` (`19` filas): **primarias BA** 31-mar/3-abr-1812 en 4 secciones (`856` cédulas; 8 electores ganadores en regulación) + 11 apoderados provinciales (*Asambleas* t. VI-1).
4. `asamblea_oct1812_triunvirato_ba.csv` (`37` filas): 3-oct-1812 (12 electores + Cabildo = `96` votos BA + suplentes provinciales) y 8-oct-1812 (ratificación por rayas y ceros).
5. `cochabamba_18130618_gobernador.csv` (`7` filas): Cabildo abierto secreto 18-jun-1813 (`78` votos exactos, *Gaceta* t. III).
6. `tucuman_1815_1821_tiovallejo.csv` (`6` filas): La Ciudadela 1815, electores abr-1816 (`34+180=214`), municipales 1818 y 1821 (Tío Vallejo).
7. `cabildo_abierto_18200216_nominal_ba.csv` (`364` filas): 182 votantes × 2 votos nominales del 16-feb-1820 (*Gaceta* t. VI).
8. `junta_1820_gaceta_bnmm.csv` (`79` filas): conteo derivado 16-feb-1820 (`364`), San Luis 26-feb (`281`), Tucumán/Catamarca 17-may, Campaña en Luján 1-jul (`10`) y concejiles 22-dic (*El Imparcial* N° 2).

### `02_1821_1828_ba/` (4 CSVs, 970 filas)
9. `series_academicas_ba_1815_1862.csv` (`630` filas): Galimberti 2020 (Cuadros 1, 3, 6, 7, 8), Galimberti 2021 (Tablas 1–3, 5 y Sec. V abr-1824) y Taccone 2023 (elecciones porteñas 1824).
10. `elecciones_ba_1824_1825_argos_nacional.csv` (`145` filas): Congreso 28-mar-1824 (*El Argos* N° 21/22/34: `2.247` vs `2.031`, preponderancia por parroquia/partido), Gobernador 01-abr (`36`), Representantes 18-abr (Ciudad + Flores + San Isidro), Pres. Sala 01-may (`36`) y **Representantes 20-mar-1825** (Ciudad + 5 secciones de campaña, *El Argos* N° 133 y *El Nacional* N° 14).
11. `elecciones_ba_1823_1824_argos_parroquias.csv` (`133` filas): **ene-1823 3ª Legislatura por 8 parroquias** (*El Argos* N° 7, 12 electos × 8 parroquias + total) y complementaria Ciudad 05-sep-1824 (*El Argos* N° 70, `1.019`).
12. `junta_representantes_ba_1822_1828.csv` (`62` filas): dictámenes y aprobaciones (*Diario de Sesiones* 1822, 1823, 1828, excl. 1827; Cernadas/Peña 13-jul-1828 `1.184` y `1.185`).

### `03_1829_1852/` (5 CSVs, 132 filas)
13. `academicos_campana_1830_1844.csv` (`36` filas): campaña bonaerense 1830–1844 (Quilmes, San Antonio de Areco, Azul/Tapalqué, Frontera sur 1838 = `2.592`, 12ª Sección 1842 = `3.111` / `4.156`) según Santilli 2008, Garavaglia 2005 y Lanteri 2008.
14. `bsas_1835_plebiscito.csv` (`3` filas): plebiscito 26/28-mar-1835 Ciudad (`9.316` a favor, `4` en contra, `9.320` total; *La Gaceta Mercantil*).
15. `bsas_1842_noviembre_ciudad.csv` (`13` filas): Ciudad 27-nov-1842 (`5.265`–`5.253`, *La Gaceta Mercantil*).
16. `bsas_1852_abril_ciudad.csv` (`73` filas): Ciudad 11-abr-1852 (`7.360`–`1`, *El Progreso*).
17. `bsas_1852_mayo_complementaria.csv` (`7` filas): complementaria Ciudad 16-may-1852 (`1.426`–`50`, *El Progreso*).

### `04_1852_1861_ba/` (9 CSVs, 435 filas)
18. `galimberti_2023_participacion_ba_1853_1860.csv` (`33` filas): votantes Ciudad/Campaña/Total 1853–1860 (Tablas 4 y 5, Galimberti 2023).
19. `cordero_galimberti_2026_municipales_frontera_1855_1863.csv` (`22` filas): 7 partidos de frontera (*Mundo Agrario* e315, Tablas 10–12b).
20. `el_progreso_1852_ba.csv` (`22` filas): 11-abr-1852 campaña (sin cifras) y **8-ago-1852 Congreso Constituyente** (Ciudad + 10 secciones, Lahitte `10.214` / del Carril `10.201`).
21. `la_tribuna_185309_sep_ba.csv` (`59` filas): **8-sep-1853** 4 no electos Ciudad + **10 secciones de campaña** con actas numéricas + 2 sin cifra (no repite electos de `transcripciones/1853/`).
22. `la_tribuna_185310_oct_ba.csv` (`12` filas): complementaria Ciudad 30-oct-1853 (Paz `2.644`, Valencia `2.478`, García `2.470` + `no_hubo` en Balvanera y Socorro).
23. `el_nacional_1856_ba.csv` (`51` filas): **30-mar-1856 Ciudad** (5 Senadores, 18 Representantes + **desglose por 12 parroquias** Blancos vs Amarillos y rectificación de Balvanera 4-abr).
24. `la_prensa_185711_municipales_ba.csv` (`20` filas): municipales Ciudad 1 y 8-nov-1857 por 11 parroquias (*La Prensa* IA).
25. `reforma_pacifica_1856_1861_ba.csv` (`143` filas): dic-1856 municipales, 29-mar-1857 Ciudad (6+25), 28-mar-1858 (`4.480`), nov-1858 San Fernando (`109`/`58`), 25-dic-1859 Convención Ciudad (65 candidatos completos), ago-1860 (`2.000`), **23-dic-1860 Campaña** (3ª Sec. `930`, 4ª Sec. `669`, 5ª Sec. Bragado `259`/`2`), dic-1860 municipales y 13-ene-1861 Ciudad (8 candidatos).
26. `convencion_1860_actas_ba.csv` (`73` filas): nómina oficial de 36 convencionales Ciudad + 37 Campaña (sin cifras en actas de poderes).

### `05_1852_1860_confed/` (7 CSVs, 235 filas)
27. `eleccion_presidencial_18540220.csv` (`60` filas): Colegio Electoral 20-feb-1854 (11 provincias = `106` electores + `sin_dato` Tucumán/Santiago + desempate Congreso `17`–`1`).
28. `eleccion_presidencial_18600206.csv` (`46` filas): Colegio Electoral 06-feb-1860 (13 provincias = `125` electores + desempate Congreso rectificado N° 1153: `32`–`22`).
29. `entre_rios_1854_diputados_senadores.csv` (`35` filas): **primaria Diputados 25-may/13-jun-1854** Capital Provisoria y Territorio Federalizado (30 candidatos legibles + 2 líneas sobreimpresas con `votos_num` vacío) + Junta Senadores 11-jun-1854.
30. `voto_primario_cordoba_corrientes_mendoza_1859.csv` (`37` filas): **Córdoba sep-1859 por 19 departamentos** (`3.804` Constitucionales / `3.584` impreso vs `3.358` suma Contrarios), **Corrientes Capital 6–8-sep-1859** (12 electores `416`–`381`) y **Mendoza 04-sep-1859** (Luján `270`/`100`, San Vicente `60`/`30`).
31. `provinciales_y_diplomas_confed_1854_1860.csv` (`4` filas): Tucumán Gob. 16-mar-1860 (`21`/`20`) y Buenos Aires 25-mar-1860 en Paraná (`3.366`/`3.365`).
32. `comercio_corrientes_1854_1856.csv` (`12` filas): Mendoza Gob. 20-abr-1856 (`40`/`2`/`2`), Diputados Mendoza y electos H.C.J. Corrientes 1856 sin cifras.
33. `otros_confed_1853_1861.csv` (`41` filas): **Buenos Aires 9ª Sección 29-mar-1857** (Lobos `77`/`309`, Navarro `94`/`154`, Monte `47`/`183` = `218`/`646`), San Nicolás 01-feb-1857 (`521`/`69`), Club Independencia, San Telmo 31-may-1857 y votaciones de diplomas en *Actas de Paraná* / *Boletín Oficial*.

### `06_1862_1870/` (10 CSVs, 849 filas)
34. `entre_rios_1870_schmit.csv` (`99` filas): Registro Cívico 1864 (6 deptos.) y **Diputados Nacionales 1870 por 13 departamentos** (`4.632` votantes, Urquiza `3.626`, Ocampo `981`, Otros `25` con desglose al pie; Schmit).
35. `la_rioja_1870_deptos_hcdn.csv` (`42` filas): **Diputados Nacionales 1870 por 9 departamentos** + totales proclamados (exp. HCDN `6-D-1870`, cierre exacto).
36. `hcdn_diputados_1862_1870_escrutinios.csv` (`244` filas): escrutinios generales de 20 expedientes HCDN 1862–1870 (incluye **Parroquia de La Caldera** Salta 1862 = `244` y votos dispersos de Trancas/Monteros en Tucumán 1868).
37. `hcdn_diputados_1862_1868_extra.csv` (`112` filas): **11 expedientes HCDN adicionales 1862–1868** (`4/10/12-d-1862`, `18-d-1863`, `9/11/14/15/20-d-1864`, `15-d-1867`, `17-d-1868`; 4 expedientes descartados sin cifras).
38. `elecciones_1864_1866_lna.csv` (`66` filas): **Convención Constituyente BA 22-jul-1866** (20 unidades numéricas Ciudad/Campaña + 24 reportes cualitativos por parroquia/partido, *La Nación Argentina*).
39. `diputados_1866_provinciales_lna.csv` (`49` filas): Legislativas BA 25-mar-1866 (Ciudad por 10 parroquias exceso `706`/`592`, Chivilcoy `490`, 1ª Sección/Lobos `2.118`/`1.339`).
40. `diputados_1868_ba_partidos_lna.csv` (`79` filas): **Diputados Nacionales 1868 en 12 partidos de campaña BA** + 7 constancias de `no_eleccion`/`sin_dato` (*La Nación Argentina*).
41. `presidencial_1868_interior_y_ciudad_lna.csv` (`64` filas): **Presidencial 1868** Ciudad BA (28 candidatos `1.186`–`720` + `no escruto` Catedral al Norte y Barracas al Norte), Mendoza Capital (`33`), **8 secciones de San Luis** (cualitativo), Colegio estimado (`43` vs `94`) y notas de Interior.
42. `elecciones_1870_ba_nacion_prensa.csv` (`47` filas): **1870 BA y Córdoba** (Tandil `528`, Rauch `275`, escrutinio Diputados Nacionales 5-may-1870 `Fernández 7972`..`Acosta 4056`, Legislativas BA 27-mar-1870 Ciudad y 9.ª Sección/Lobos `1.348`, 8 deptos. de Córdoba sin cifra).
43. `presidencial_1862_senado_colegio.csv` (`47` filas): Colegio Electoral Presidencial 1862 (Mitre `133`, Vicepresidente `133`, Catamarca en blanco; Senado 1862 p. 530).

---

## 3. Registro de revisión visual focal

- **Auditoría `verificador-a` (tramos `01`–`03`, 17 CSVs / 1.841 filas, acta #49)**:
  - `01_1809_1820/`: cotejado `cabildo_abierto_18100522.csv` (224/224 `texto_literal` vs `08.txt` Wikisource); inspeccionados en PNG `ravignani_asa61_png/asa6110665,672,678,679.png` (secciones mar-1812: `46/41/57/33/42/29/39/33` y cédula n.º 58 repetida), `asa6110723,724,734.png` (3-oct = `96` y rayas 8-oct: `96-87`, `172-12`, `147-35` con testadura), `gaceta_t3_png/p524,525.png` (Cochabamba `46+23+3+3+1+1+1=78`), `gaceta_t6_png/p068,071,138,139,219.png` y `tiovallejo_png/p12.png`. Reclasificación aplicada a `tipo_cifra=rayas_voto_particular` en fila 38 de `asamblea_oct1812`.
  - `02_1821_1828_ba/`: inspeccionados `academic/galimberti_2020_iehs_p10,14,19,24,25,26.png`, `galimberti_2021_tyc_p10.png`, `taccone_2023_dialnet_p13.png`; `argos/18230122N007_p4_table.png`, `18240402N021ext_p1,p2.png`, `BNA_S001184878_18240403N022_p2.png`, `18240421N027_p4_col1,col2.png`, `18240512N034_p4_col2.png`, `18240908N070_p3_col12,col2_bot.png`, `BNA_S001184878_18250323N133_p1.png`, `nacional/BNA_S000038658_18250324N0014_p12,p13.png`, `diario_junta/BNA_S000981043_18280716N00114_p1,p2.png`, `18280810N00000LEY_p1.png`.
  - `03_1829_1852/`: inspeccionados `renders/santilli2008_p12.png`, `garav2005_p12,p16.png`, `lanteri2008_p6,p8.png`, `gm1835_0330_p2.png`, `gm1842_1130_crop_p2_col1_bot.png`, `prog1852_0414_p2.png` + `crop_p2_col34_top,bot.png` (eliminada fila fantasma Molina `3.348` y corregidas notas Pico `3.959` / Almeyra `3.809`), `prog_18520519_p2.png` (corregidos Cazón `127->1127`, Ferreyra `55->50`, Cuenca `2->63`).
- **Auditoría `verificador-b` (tramos `04`–`06`, 22 CSVs / 1.230 filas)**:
  - `04_1852_1861_ba/`: cotejados `academicos/g23_p227,229.png`, `academicos/ma315_p13,14,15,16.png`, `tribuna_sep53/BNA_S001303853_18530916N0031_p1_L_top,R_top,L_bot,R_bot,p2_L_top,p2_L_bot.png`, `18530910N0026_p3_L_top.png`, `18530923N0037_p2_R_bot,p3_L_top.png`, `18530927N0040_p2_L_top,R_top,L_bot.png`, `convencion_1860/p014,p015.png`, `laprensa_1857/LP_18571102_p3,p3_elec_mun.png`, `LP_18571103_p2,p2_catedral_sud.png`, `LP_18571109_p2_catedral_norte.png`, `prensa_hits/BNA_S001186807_18520820N111_p2_R_top.png`, `18531101_p3_L_top.png`, `BNA_S001186482_18560331N1166_p2_R_bot.png`, `BNA_S001186482_18560403N1169_p2_L_bot.png`, `BNA_S001198020_18570402N0099_p1_L_top.png`, `18591226N0747_p2_col3_top.png`, `BNA_S001198020_18601228N1030_p2_R_bot.png`, `BNA_S001198020_18610116N1045_p1_L_bot.png`. Eliminada fila inexistente San Vicente/Félix Varela en `la_prensa_185711_municipales_ba.csv` y ajustado literal `Isac Blanco` en `la_tribuna_185309_sep_ba.csv`.
  - `05_1852_1860_confed/`: cotejados `pngs_local/18540302_p1_left,p2_left,p2_right.png`, `pngs_1860/18600211N01151_p3_L.png`, `18600214N01153_p2_L.png`, `pngs_hits/18540615N00111_p1_L,p1_zoom_table,p1_zoom_molinas_goiri.png`, `18590924N01036_p3_zoom_ctes_cba.png`, `18591004N01043_p3_L.png`, `18600403N01195_p3_L,p3_R.png`, `18600418N01206_p3_L,p3_R.png`, `pngs_otros/001317119_BNA_S001317119_18560608N297_p2.png`, `001196601_BNA_S001196601_18570403N0223_p2.png`, `001196601_BNA_S001196601_18570203N0176_p2.png`, `wayback_parana/actas_de_parana_de_1860-1861__18610407_10.png`.
  - `06_1862_1870/`: cotejados `schmit/schmit_p15,p18,p19.png`, `hcdn_wayback/pages/6-d-1870_p07,p08,p09,p10.png` (confirmado Famatina `48, 43, 6, 1` bajo sello en `p10`), `7-d-1862_p07,p08.png`, `10-d-1866_p16,p16_crop300.png`, `1_a-d-1868_p09,p10.png` (corregido Manuel Arauz `7576 -> 7376`), `2-d-1870_p25,p26,p27.png`, `12-d-1869_p08.png`, `27-d-1870_p06.png`, `ia/senado1862_p530.png`, `bnmm/crops_lna/18680104_p2_c56.png`, `18680105_p2_c12.png`, `18680108_p2_c23.png`, `18660327_p2_c34.png` (corregida cita Chivilcoy Zavalía `18660329 -> 18660327`), `18660327_balvanera_zoom3.png`, `18660403_p2_c12.png` (y corregidas 7 filas de 18 cols -> 17 cols en `diputados_1868_ba_partidos_lna.csv`).
- **Revisión focal adicional del coordinador (26-nov-2026, 4 CSVs agregados por subagentes en `06_1862_1870/`)**:
  - Cotejados visualmente en PNG `18660725_las_elecciones_zoom.png` (Convención BA 1866, `Merlo 00`, `Matanzas 00`, `1869`), `18680417_p2_ciudad_zoom.png` (Ciudad BA 1868: 28 candidatos `1.186`–`720`, Catedral al Norte y Barracas al Norte sin escrutar) y `prensa_18700506_p2_escrutinio_zoom.png` (Diputados Nacionales 1870: `7972, 7672, 6356, 5186, 4192, 4056, 4057`).

---

## 4. Pendientes para Wikipedia Library (listo para Chrome)

Lista consolidada de artículos, libros y colecciones con paywall o fuera de repositorios abiertos, ordenada para consultar desde Chrome con Wikipedia Library (JSTOR, Project MUSE, ProQuest, HathiTrust, Cambridge/Duke/Oxford):

1. **Ternavasio, Marcela (2002)**, *La revolución del voto. Política y elecciones en Buenos Aires, 1810–1852* (Siglo XXI): verificar apéndices y totales provinciales/campaña de 1838 (`10.550`), 1839 (`5.750`) y 1842 (`11.000`).
2. **Artículos con tablas cuantitativas de Buenos Aires 1810–1861 (JSTOR / Project MUSE / ProQuest / Dialnet / SciELO restringidos)**:
   - Vicente Agustín Galimberti (artículos en *Illes i Imperis*, *Revista de Historia Americana y Argentina*, *América Latina en la Historia Económica* o *PolHis* con cuadros por partido/parroquia 1854–1861).
   - Sol Lanteri (2011), *Un vecindario federal. La construcción del orden rosista en la frontera sur de Buenos Aires (Azul y Tapalqué)* (Prohistoria) — completar años sin dato en `academicos_campana_1830_1844.csv`.
   - Daniel Santilli (2008), *Quilmes: una historia social I* / tesis doctoral (enlace Ravignani con HTTP 404).
   - Juan Carlos Garavaglia, Jorge Gelman, Oreste Cansanello, Ricardo Salvatore, Mariana Canedo, Ignacio Zubizarreta, María Valeria Barcos y Leonardo Canciani (artículos en *HAHR* / *Journal of Latin American Studies* / *Bulletin of Latin American Research* sobre voto rural bonaerense 1820–1861).
3. **Congreso y Confederación 1824–1861**:
   - **Ravignani, *Asambleas Constituyentes Argentinas*, t. I (pp. 889+), t. II–III y t. IV–VI** en HathiTrust / bibliotecas universitarias (alternativa al HTTP 403 de `ravignanidigital.com.ar`), priorizando: elección presidencial 1826, actas de Capital jun-1826 (`asa3` pp. 4–15) y debates Córdoba/Salta ago-1826 (`asa3` pp. 437–445).
   - **Actas y Diarios de Sesiones de Paraná (1854–1861)** y **Diarios de Sesiones de Diputados de la Nación (1862–1870)** en HathiTrust / Wikipedia Library / Biblioteca del Congreso para elecciones disputadas (Córdoba may-1860, Salta/Corrientes 1856 y 1858, Buenos Aires 1864/1866).
4. **Memorias del Ministerio del Interior (1863–1870)** en HathiTrust / Google Books / Wikimedia Commons: buscar cuadros estadísticos electorales por departamento/provincia ausentes en actas generales HCDN.
5. **Prensa provincial y porteña no digitalizada en BNMM**:
   - *La Confederación* (Rosario, sep-1859) y *El Iris de San Juan* / *La Unión Argentina* / *La Paz* (Corrientes, oct-dic 1859) / *El Eco del Norte* (Tucumán) para completar las actas primarias de 1859.
   - *El Centinela* (1822–23), *El Mensagero Argentino* / *El Republicano* (1825–26), *El Tiempo* / *El Porteño* (1828), *La Tribuna* (1855–1864), *El Orden* (1855–1858) y *El Nacional* (1854–1855, 1857–1861).
