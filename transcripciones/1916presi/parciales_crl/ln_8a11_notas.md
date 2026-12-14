# Relevamiento exhaustivo *La Nación* (CRL) 8–11 de abril de 1916

Archivo generado a partir de los 90 TIFFs de `_local/crl1916/LN/` (`LN_1916-04-08` a `LN_1916-04-11`), con OCR completo en `_local/crl1916/ocr/ln-8a11/` y lectura visual dígito a dígito sobre recortes PNG en `_local/crl1916/crops/ln-8a11/`.

## 1. Cobertura de los 4 números (90 páginas revisadas)

- **Páginas electorales principales** (vistas completas por cuadrantes + OCR):
  - `LN_1916-04-08_p0010.tif`, `p0011.tif` (22 págs. totales en el número)
  - `LN_1916-04-09_p0012.tif`, `p0013.tif` (26 págs. totales)
  - `LN_1916-04-10_p0008.tif`, `p0009.tif` (20 págs. totales)
  - `LN_1916-04-11_p0009.tif`, `p0010.tif` (22 págs. totales)
- **Resto del diario (prosa / sueltos revisados)**:
  - Revisión por miniaturas y búsqueda de palabras clave en los 90 `.txt`. Las menciones aisladas fuera de las páginas centrales no contienen cifras departamentales de electores (`08_p0008` nota cualitativa sin cifras; `11_p0007` elecciones en España; `11_p0008` editorial sobre la elección estadounidense de 1824).

---

## 2. Hallazgos principales y mejoras para `ln_8a11.csv`

### Entre Ríos (13 departamentos faltantes recuperados con cifras explícitas «Para electores»)
En `laprensa_departamentos.csv` solo figuraba **Paraná** (`4626 / 3887 / 147`, *La Reacción* 8-abr). *La Nación* 8–11 abr publica los **13 departamentos restantes**:

1. **Victoria** (8-abr p. 10, `ln19160408_p10_er_victoria_diamante_3x.png`): UCR **2437**, PDP **1168** (dip. Atencio 2471 / Garat 1362).
2. **Diamante** (8-abr p. 10, `ln19160408_p10_er_victoria_diamante_3x.png`): UCR **1388**, PDP **1050** (dip. Atencio 1360 / Garat 1050).
3. **La Paz** (8-abr p. 10, `ln19160408_p10_er_victoria_diamante_3x.png` + `ln19160408_p10_er_lapaz_nogoya_4x.png`): UCR **1244**, PDP **1438** (dip. Atencio 1244 / Garat 1436).
4. **Nogoyá** (`Nogoya`, 9-abr p. 12, `ln19160409_p12_er_nogoya_gualeguay.png`): UCR **1746**, PDP **1894** (dip. Garat 1895 / Atencio 1745). Parcial previo de 15 mesas en 8-abr p. 10: `909 UCR / 1173 PDP` (`912 / 1172` dip.).
5. **Gualeguay** (9-abr p. 12, `ln19160409_p12_er_deptos.png`): UCR **2625**, PDP **1712** (dip. 2622 / 1709).
6. **Rosario de Tala** (`Tala`, 9-abr p. 12, `ln19160409_p12_er_deptos.png`): UCR **1159**, PDP **1391** (dip. 1163 / 1389).
7. **Concepción del Uruguay** (`Uruguay`, 9-abr p. 12, `ln19160409_p12_er_deptos.png`): UCR **1906**, PDP **1747**, PS **58** (dip. 1911 / 1616 / 143).
8. **Gualeguaychú** (`Gualeguaychu`, 9-abr p. 12, `ln19160409_p12_er_deptos.png`): UCR **1217**, PDP **926** (dip. 1214 / 929) — **parcial previo a 15 mesas anuladas / complementarias**.
9. **Villaguay** (11-abr p. 10, `ln19160411_p10_er_villaguay_concordia_colon_fed_fel.png`): UCR **1331**, PDP **1119** (dip. 1444 / 1125).
10. **Concordia** (11-abr p. 10, `ln19160411_p10_er_5deptos_4x.png`): UCR **2069**, PDP **1549**, PS **143** (dip. 2059 / 1154 / 143).
11. **Colón** (11-abr p. 10, `ln19160411_p10_er_5deptos_4x.png`): UCR **1102**, PDP **1272**, PS **39** (dip. 1102 / 1272 / 59).
12. **Federación** (11-abr p. 10, `ln19160411_p10_er_5deptos_4x.png`): UCR **774**, PDP **615**, PS **4** (dip. 795 / 593 / 4).
13. **Feliciano** (11-abr p. 10, `ln19160411_p10_er_feliciano_clean.png`): UCR **355**, PDP **584** (dip. 355 / 584).

- **Paraná y cierre provincial de Entre Ríos**:
  - 8-abr p. 10 (`ln19160408_p10_er_col4_clean.png`) solo trae parcial de Paraná-Campaña (`4304 UCR / 3841 PDP`, dip. `4302 / 2605`) y acumulado a las 4:30 p. m. (`7200 / 5460`); no supera ni reemplaza al Paraná de *La Reacción* en LP (`4626 / 3887 / 147`).
  - Suma de los 13 departamentos de LN (`19.353 UCR / 16.465 PDP / 244 PS`) + Paraná LP (`4626 / 3887 / 147`) = `23.979 / 20.352 / 391`, frente al total de la Junta del 11-abr p. 10 (`ln19160411_p10_er_5deptos_4x.png`: **24.043 UCR / 20.706 PDP / 620 PS**; diferencia `+64 / +354 / +229`, que sugiere mesas faltantes en el Paraná de *La Reacción* y votos socialistas no desglosados en los despachos de varios departamentos).
  - **Complementarias convocadas para el 16 de abril** (`LN_1916-04-09_p0013`, `ln19160409_p13_er_complementarias_full.png`): Paraná (María Grande m. 6a, Hernandarias m. 1a y 2a), Nogoyá (Chiqueros m. 2a), Rosario Tala (Sauce Sur m. 3a, Raíces Sur m. 1a), Gualeguaychú (13 mesas listadas: Ciudad Norte 3a/4a, Ciudad Sur 1a/4a, Suburbios Norte 1a/2a, Suburbios Sur 3a/4a/5a, Perhuajó Sur 1a, Ceibas e Ibicuy 1a, Urdinarrain 1a, Mojones Norte 2a), Concordia (Colonia Federal m. 1a), Feliciano (distrito Basualdo m. 1a, distrito Chañar m. 1a) y Villaguay (Mojones Norte m. 2a, Lucas m. 2a).

### Córdoba (2 mejoras emitidas + cotejo completo contra LP)
- **San Alberto** (9-abr p. 12, `ln19160409_p12_cba_sanalberto_sanjavier_clean.png`): **958 UCR / 707 PDP** — lectura íntegra que confirma LP y elimina la reserva por dígito cortado.
- **Unión** (11-abr p. 10, `ln19160411_p10_cba_union_clean.png`): **2936 UCR / 1238 PDP** — corrige el `1.233` (`1.2··` borroso de *La Época*) en LP #69. Verificación por resta provincial (sustenta la lectura ante el impreso parcialmente empastado): el 9-abr p. 12 (`ln19160409_p12_cba_terceroarriba_totoral_tulumba_union.png`) el acumulado de la Junta (previo a computar Unión) marca `43.155 UCR / 17.799 [errata por 18.799] PDP / 693 PS`, y el 11-abr p. 10 (`ln19160411_p10_cba_final_total.png`) el total definitivo es `46.091 / 20.037 / 693` (idéntico a Wiki), con saltos de `+2.936` UCR y `Del Barco +1.017 / Núñez +1.231 / Maidana +1.007` exactos con el despacho de Unión.
- **Otros departamentos en LN 8–11 (NO emitidos para no pisar LP con cifras parciales o peores)**:
  - **Río Seco** (8-abr p. 10, `ln19160408_p10_cba_riocuarto_rioprimero_rioseco.png` + `ln19160408_p10_er_col4_clean.png`): solo **diputados** (`271 UCR / 205 PDP`), **sin electores**.
  - **Río Cuarto**, **Río Primero**, **Punilla** (8-abr p. 10, `ln19160408_p10_cba_riocuarto_rioprimero_rioseco.png`), **Río Segundo** (8-abr p. 10, `ln19160408_p10_er_col4_clean.png`) y **Sobremonte** (9-abr p. 12, `ln19160409_p12_cba_col3_full_clean.png`): coinciden con LP (`2107/837/25`, `287/355`, `1113/381/3`, `3932/1794/39`). El despacho de Córdoba 7 indica que la Junta dificultaba los datos oficiales y no fue posible rectificar escrutinios anteriores.
  - **San Javier** (9-abr p. 12, `ln19160409_p12_cba_sanalberto_sanjavier_clean.png`): la última línea (`Para electores...`) está dañada/ilegible en el recorte; diputados `González 1604 / Del Barco 960 / Núñez 960`. No resuelve la duda `954 vs 984` de LP.
  - **San Justo** (`1424 [errata por 3424] / 1810`, sin PS; LP `3425/1779/76`), **Santa María** (`1216 / 645` vs. LP `1188/612/4`), **Tercero Abajo / General San Martín** (`2052 / 662` con Del Barco 1065 / Maidana 1220, vs. LP `2118/1095/55`), **Tercero Arriba** (`1570 / 1035` vs. LP `1620/986/47`), **Totoral** (`479 / 496` vs. LP `621/539`) y **Tulumba** (`726 / 419` vs. LP `602/467`): corresponden a partes preliminares de LN 9-abr (`ln19160409_p12_cba_col3_full_clean.png`) y no deben sobrescribir LP. (Tampoco `Unión 15 mesas` del 9-abr: `918 UCR / 415 PDP / 4 PS`).
  - **Complementarias convocadas para el 16-abr** (`LN_1916-04-09_p0013`, `ln19160409_p13_cba_complementarias.png`): Villa Sarmiento (General Roca) m. 1, 2 y 3; Laboulaye (Juárez Celman) m. 3 y 5; Calchín (Río Segundo) m. 1; Ambul (San Alberto) m. 1; Tránsito (San Alberto) m. 2; Luca (Tercero Abajo) m. 3; Arias (Marcos Juárez) m. 5. (Nota 11-abr p. 10: faltaban 16 mesas de complementarias; empate de Pitt y Martínez Chaves en 18.710 [sic] se definirá allí).

### San Luis (serie acumulada diaria + provisional derivado para Belgrano)
- **Progresión de acumulados de la Junta en LN 8–11** (`ln19160408_p11_sl_parciales.png`, `ln19160409_p12_sl_parciales.png`, `ln19160410_p08_sl_parcial.png`, `ln19160411_p10_sl_ayacucho_belgrano_final.png`):
  - 8-abr p. 11 (`San Luis, 7`, 171 mesas incl. Paso del Rey y Justo Daract): **2653 PDP / 2295 CON / 1758 UCR** (PS dip. 56/55).
  - 8-abr p. 11 (`San Luis, 7`, 20 mesas de **Mercedes** en Gral. Pedernera): **756 UCR / 748 CON / 681 PDP** (parcial).
  - 8-abr p. 11 (`San Luis, 7` noche, tras Buena Esperanza menos mesa 4): **2796 PDP / 2379 CON / 1805 UCR** (salto: +143 PDP / +84 CON / +47 UCR).
  - 9-abr p. 12 (`San Luis, 8` mañana, 1 m. Nueva Galia + 3 m. Fortuna): **2977 PDP / 2490 CON / 1833 UCR**.
  - 9-abr p. 12 (`San Luis, 8` tarde, Anchorena, Morro, Renca, Dolores, Larca): **3879 PDP / 3119 CON / 2123 UCR**.
  - 9-abr p. 12 (`San Luis, 8` noche, Villa del Carmen, Naschel, San Martín, Guzmán, Paso Grande): **4487 PDP / 3655 CON / 2195 UCR**.
  - 10-abr p. 8 (`San Luis, 9`): **5131 PDP / 4287 CON / 2417 UCR**.
  - 11-abr p. 10 (`San Luis, 10`, tras Merlo y todo Ayacucho): **5886 PDP / 5177 CON / 2843 UCR**. El despacho dice explícitamente: *«Falta únicamente el departamento de Belgrano (seis mesas)»*.
  - 11-abr p. 10 (`San Luis, 10` final): **6314 PDP / 5697 CON / 3030 UCR / 56 PS**.
  - **Resta derivada provisional para Belgrano**: `CON 520 / PDP 428 / UCR 187`.
  - **Anuladas para complementarias (7 mesas)** (`11_p10`): 2a y 4a de Buena Esperanza, 5a de Santa Rosa, 1a de Paso Grande, 2a de La Toma, 2a de Candelaria y 4a de Nogolí (Belgrano).

### San Juan (cierre provincial + provisional derivado para Calingasta)
- **8-abr p. 10** (`ln19160408_p10_sj_calingasta.png`, corregido; también en `ln19160408_p10_er_victoria_diamante_lapaz_clean.png`):
  - Tras escrutar Jáchal, Iglesia y Valle Fértil: `Concentración 8.910 / Radicales 7.327`, indicando *«Sólo falta el departamento de Calingasta»*.
  - Despacho final (11 p. m.) y cuadro oficial (8-abr p. 10 y 9-abr p. 13): `Concentración 9.170 / Radicales 7.572` (el texto corrido del 8-abr p. 10 dice `radicales, 7573`).
  - **Resta derivada provisional para Calingasta**: `CON 260 / UCR 245` (`246` si se usa `7573`), con reserva explícita por discrepancia entre los saltos de diputados UCR (`Quiroga +295`, `De la Rosa Ponte +269`) y electores (`+245`), y ausencia de Calingasta en `dip1916`.
  - **Complementaria** (9-abr p. 13, `ln19160409_p13_cba_complementarias.png`): 1 mesa de Alto de Sierra convocada para el 16-abr.

---

## 3. Notas y reservas de provincias sin filas nuevas en `ln_8a11.csv`

- **Santiago del Estero (parciales acumulados en prosa para empalmar con 12–18 abr)**:
  - **8-abr p. 10** (`ln19160408_p10_er_victoria_diamante_lapaz_clean.png`): junta no escruta; anula 12 urnas (luego 14 anuladas + 4 no constituidas = 18 mesas a complementarias el 16-abr, 9-abr p. 13).
  - **9-abr p. 13** (`ln19160409_p13_sgo_26urnas_exact.png`, **26 urnas**: *«todo el departamento de la capital, dos de Aguirre y dos de Atamisqui»*): **2662 UCR / 1764 UD / 254 PDP / 158 PS** (no se separa Capital porque incluye 4 urnas de Aguirre y Atamisqui).
  - **10-abr p. 8** (`ln19160410_p08_sgo_parciales.png`):
    - Mañana (**68 mesas**): **4281 UCR / 4105 UD / 296 PDP / 177 PS**. Nota sobre ciudad de **La Banda**: en 8 mesas escrutadas los radicales llevan `+8` votos de mayoría sobre UD y restan solo 3 mesas de ese colegio.
    - Tarde (+29 urnas = **97 mesas**): **6499 UD / 6207 UCR / 361 PDP / 231 PS**.
  - **11-abr p. 10** (`ln19160411_p10_sgo_parcial.png`, +58 mesas = **155 mesas**, restan 62): **10.656 UD / 9433 UCR / 694 PDP / 251 PS**.
- **Salta (saltos combinados, NO derivables como departamento aislado)**:
  - **10-abr p. 8** (`ln19160410_p08_sgo_parciales.png`): **7025 Prov / 5042 UCR / 93 PS**.
  - **11-abr p. 10** (`ln19160411_p10_salta_esc_clean.png`):
    - Tras *«San Carlos y Santa Victoria»*: **8275 Prov / 5460 UCR / 118 PS** (`+1250 / +418 / +25`; excede la suma Cantón de San Carlos + Santa Victoria = `943 / 299`).
    - *«Con el escrutinio del departamento de Molinos»*: **9577 Prov / 5966 UCR / 118 PS** (`+1302 Prov / +506 UCR` — coincide en magnitud con `Cafayate + Molinos` = `1232 / 516` en Cantón dip., no con Molinos solo = `699 / 170`). No se emite fila derivada.
- **Corrientes (anuladas/suspendidas + discrepancias)**:
  - **8-abr p. 10** (`ln19160408_p10_ctes_bellavista_curuzu.png`): **Bella Vista** `713 UCR / 417 PDP / 169 CON`, con mesas 10 (secc. 2a) y 14 (secc. 3a) anuladas (LP tiene `742 / 415 / 166`). **Curuzú Cuatiá** parcial (`1152 / 536 / 478`), mesa 1 ciudad anulada y mesas 19 y 20 secc. 2a suspendidas.
  - **9-abr p. 12** (`ln19160409_p12_ctes_deptos.png`): despachos sin explicitar categoría (`Berón de Astrada 139/117/72`, `San Martín 576/505/456`, `Ituzaingó 750/206/201`, `Santo Tomé 366/274/435`, `Libres 461/282/685` — cercanos a Cantón diputados).
  - **11-abr p. 10** (`ln19160411_p10_sl_ayacucho_belgrano_final.png`): **Concepción** (`CON 272 / UCR 576`, sin PDP impreso; mesas 4 y 5 secc. 2a en suspenso), **General Paz** (`PDP 1127 / CON 519 / UCR 794` vs. LP `1220 / 547 / 423`, secc. 2a en suspenso), **Goya** (`PDP 830 / CON 358 / UCR 1225`, idéntico a LP; anuladas mesa 12 secc. 1a y mesas 18 y 19 secc. 2a; en suspenso 2 de ciudad y 16 de secc. 1a). Sin **San Cosme**.
- **Catamarca, Jujuy, Capital Federal y Santa Fe**:
  - **Catamarca**: solo total definitivo provincial en 8-abr p. 10 y 9-abr p. 13 (`CON 8795 / UCR 5751 / PS 41`). Sin Ancasti, El Alto, La Paz ni Santa Rosa.
  - **Jujuy**: detalle por mesas de Tumbaya, Tilcara, Humahuaca, Valle Grande y Cochinoca en 8-abr p. 10 (`ln19160408_p10_jujuy_deptos.png`) y cierre provincial en 9-abr p. 12 (`5267 / 3500`), ya cubiertos por LP; sin Capital ni San Antonio.
  - **Capital Federal**: el cuadro *«Cómputo oficial de 1916»* (8-abr p. 10 a 11-abr p. 9; `ln19160410_p08_cap_electores_cuadro.png`) bajo el encabezado **ELECTORES** solo consigna `Radicales` y `Socialistas`; las cifras de `Demócratas` (PDP) y `Socialistas Argentinos` aparecen únicamente bajo **DIPUTADOS** y en el cuadro comparativo de diputados `1912–1916`.
  - **Santa Fe**: el 11-abr p. 10 (`ln19160411_p10_sf_col1_clean.png`) cubre hasta Belgrano y San Cristóbal e indica que restan nueve/diez departamentos; sin cifras de electores para **General Obligado**.
