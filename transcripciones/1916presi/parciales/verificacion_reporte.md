# Reporte de verificación — Electores de presidente (2 de abril de 1916)

Auditoría independiente de nuevos lotes propuestos por `@critica`, `@prensa-resto`, `@congreso` y `@provinciales`.

## Lotes verificados

### `@critica` — Diario *Crítica* (abril 1916, 29 números) — APROBADO (0 filas nuevas)
- **Archivos revisados**: `transcripciones/1916presi/parciales/critica.csv` (cabecera exacta de 20 columnas, 0 filas), `transcripciones/1916presi/parciales/critica_notas.md`.
- **Imágenes verificadas a ojo**:
  - `_local/critica1916/img/crop_19160403_p01_catamarca_sj.png` (3-abr p. 1): Catamarca parcial sin departamento (`Conservadores 1359 / Radicales 832 / Socialistas 32`) y San Juan cualitativo (`mesas 1-5`).
  - `_local/critica1916/img/crop_19160404_p01_catamarca_mza.png` (4-abr p. 1): Catamarca 4 p. m. parcial sin departamento (`393 / 116 / 12`) y Mendoza 4 p. m. provincial parcial (`5522 / 3661 / 637`; Mendoza ya completa 16/16 en exp. 31-P).
  - `_local/critica1916/img/crop_19160406_p01_col5.png` (6-abr p. 1): partidos de Buenos Aires (distrito ya completo 108/108).
- **Dictamen**: Verificado. Ningún dato utilizable fuera de Capital Federal (acumulado) y Buenos Aires. Aprobado para cierre.

### `@provinciales` — *La Reacción* (Rosario, abril 1916, 24 filas) — APROBADO
- **Archivos revisados**: `transcripciones/1916presi/parciales/provinciales.csv` (24 filas, 20 columnas exactas, 0 solapamientos con `laprensa_departamentos.csv`, 24/24 coincidencias con `units_raw.pkl`), `transcripciones/1916presi/parciales/provinciales_notas.md`.
- **Imágenes verificadas a ojo (`_local/provinciales1916/img/`)**:
  - `lr_19160404_p5_tr.png` y `br.png`: Catamarca (`Capital` 833/1362/39; `Ambato` 201/297; `Valle Viejo` 340/492; `Piedra Blanca` 245/406; acumulado UCR `1.619` exacto; nota menor: en `Capital` el campo `tipo` dice «electores» aunque el despacho no explicita categoría y la propia `reserva` lo aclara).
  - `lr_19160405_p5_bl.png` y `br.png`: Catamarca (`Capayan` 261/480, `Paclin` 358/253, con reservas vs *La Época*); San Juan (`Concepcion` 608/758/38, explícito en ELECTORES, 50 en blanco); Corrientes (`Capital` 1093/1265/2016, explícito en ELECTORES, con reserva vs *La Época*).
  - `lr_19160407_p5_tr.png` y `br.png`: Catamarca (`Poman` 262/457, `Tinogasta` 762/809 sin 2 mesas observadas, con reservas); Corrientes (`Empedrado` 446/593/673, `Itati` 113/201/118, `San Luís del Palmar` 163/974/1051, todos explícitos en electores).
  - `lr_19160408_p5_br.png`: Entre Ríos (`Paraná` 4626/3887/147, explícito en electores, con `reserva` explícita por déficit frente a 10.922 votantes de Cantón y complementarias; consistente con *La Época* 7-abr 34 mesas ciudad `2883/1864/144` + *La Prensa* 8-abr p. 11 que trae las mismas cifras como cómputo parcial inicial antes de La Paz/Diamante/Victoria y tras 25 urnas anuladas en la provincia).
  - `lr_19160409_p9_tr.png` y `mid.png`: Corrientes (`Curuzu Cuatia` 775/777/1544).
  - `lr_19160412_p5_bl.png`, `tl.png` y `lr_19160413_p5_tr.png`: Corrientes (`General Paz` 390+32=422 / 519+28=547 / 1127+93=1220; `Esquina` 802/331/710; `San Miguel` 282/343/241; `Mburucuya` 555/370/547; `Monte Caseros` 421/163/624; `Lavalle` 993/229/664, con notas/reservas de diferencias frente a despachos previos y LP/LE).
  - `lr_19160413_p5_br.png`: Santa Fe (`Constitución` 1304/742/54/1151, `Las Colonias` 1262/505/2797 con reserva vs LE `2.707`).
  - `lr_19160414_p5_tr.png`, `br.png` y `lr_19160420_p5_tl.png`: Santa Fe (`Vera` 676/169/37/1059; cierra `23.414 + 676 = 24.090` UCR exacto con Wikipedia; reserva sobre el otro despacho `565/200/1069`).
- **Dictamen**: Cifras, totales provinciales (todos ≤ `wiki_provincias_1916.json`), cotejo con diputados, nombres `Departamentos_1914` y reservas 100% verificados. (11 filas exclusivas inéditas + 13 de cotejo frente a `prensa_resto.csv`). Aprobado para cierre.

### `@prensa-resto` — *La Época*, *La Prensa*, *Diario Santa Fe*, *La Vanguardia* (abril–mayo 1916, 30 filas) — APROBADO (tras corrección #18)
- **Archivos revisados**: `transcripciones/1916presi/parciales/prensa_resto.csv` (30 filas, 20 columnas exactas, 0 solapamientos con `laprensa_departamentos.csv`, 30/30 coincidencias con `units_raw.pkl`, `ABREV` válido), `transcripciones/1916presi/parciales/prensa_resto_notas.md`.
- **Imágenes verificadas a ojo (`_local/otros1916/barrido2/img/`)**:
  - Corrientes (13): `lp160408_l04_ctes_r.jpg`, `lp160409_l11_ctes.jpg`, `lp160411_l09_ctes_all.jpg`, `lp160412_ctes_esquina_claro.jpg`, `lp160412_ctes.jpg`, `lp160412_l11_col1.jpg`, `le160404_l00_col2.jpg`, `le160404_l03_ctes_cap.jpg`, `le160411_l00_ctes.jpg`, `le160412_l00_ctes_sf2.jpg` (`Bella Vista` 742/166/415; `Capital` 1043/1255/2016; `Concepción` 576/272/236; `Curuzu Cuatia` 773/778/1540/28; `Esquina` 802/231/719/13; `General Paz` 423/547/1220; `Ituzaingo` 204/217/747; `Lavalle` 994/298/667; `Mburucuya` 555/370/547; `Monte Caseros` 421/163/634; `Paso de los Libres` 681/278/453; `San Miguel` 282/343/241; `Santo Tomé` 434/273/387).
  - Santa Fe (1): `le160412_l00_ctes_sf2.jpg` (`Las Colonias` 1262/505/2707, confirmado como electores por salto del acumulado DIS).
  - Jujuy (4): `lp160408_jujuy_b.jpg` + `lp160408_jujuy_top.jpg` (`Humahuaca` 316/511 en 6 urnas); `lp160409_l10_jujuy.jpg` (`Rinconada` 94/198, `Santa Catalina` 44/486, `Yavi` 266/394).
  - Salta (5): `le160404_l03_der.jpg` (`zoom_salta_cap_0404.png`, `zoom_salta_0404_tight.png`), `le160405_l03_sj_sal.jpg` y `le160407_l15_sal_er.jpg` (`zoom_salta_0407_right.png`). Tras corrección #18: `Capital` 2100/1522 (35/35 mesas; corregida suma UCR desde 2029 y nota de «mesa 20» + reserva m.3 33 vs 23), `Chicoana` 324/523 (reserva Carril m.1 63 vs 69), `La Candelaria` 110/284, `La Viña` 292/365, `Metan` 396/403 (reserva Metán m.6.a .60 vs 69).
  - Catamarca (4): `le160404_l03_der.jpg` (`Capayan` 261/450, `Paclin` 358/258), `le160406_l00_cat2.jpg` + `lp160407_l11_sl_c3b.jpg` (`Poman` 266/467, `Tinogasta` 917/956), todos con reservas explícitas.
  - San Juan (2): `le160404_l00.jpg` (`Capital` 1132/873/78), `le160405_l03_sj_sal.jpg` (`Chimbas` 84/54, 1 urna, con reserva).
  - San Luis (1): `lv04_p054_sanluis3.png` + `lp160407_l11_c3b.jpg` (`La Capital` 715/1217/1290).
- **Dictamen**: Cifras, sumas mesa por mesa, totales provinciales (todos ≤ `wiki_provincias_1916.json`), cotejo con diputados, nombres `Departamentos_1914` y reservas 100% verificados. Aprobado para cierre.

## Resumen consolidado (pre-fusión)
- **Total de polígonos nuevos recuperados**: **41** exclusivos (`30` en `prensa_resto.csv` + `11` exclusivos en `provinciales.csv`), bajando los polígonos en gris de **127 a 86**.
- **13 departamentos en común entre `prensa_resto.csv` y `provinciales.csv`** (para criterio de fusión del coordinador): ambos parciales tienen cifras verificadas contra sus respectivas fuentes originales (`La Prensa`/`La Época` vs `La Reacción`). Nótese en particular `Catamarca, Tinogasta` (`917/956` en `prensa_resto.csv` incluye las 2 mesas observadas de LP 7-abr; `762/809` en `provinciales.csv` las excluye) y `Corrientes, Esquina` (`802/231/719/13` de LP en `prensa_resto.csv` incluye PS 13 y coincide con diputados `230`/`720` mejor que `802/331/710` de LR/LE).

### Auditoría de integración final y reconstrucción del atlas (`@prensa-resto`, #24) — APROBADO
- **CSV maestro (`transcripciones/1916presi/laprensa_departamentos.csv`)**: 145 filas exactas (104 originales + 30 de `prensa_resto.csv` + 11 exclusivas de `provinciales.csv`), todas coincidiendo con los lotes verificados; cotejo con *La Reacción* preservado en `reserva` de las 13 superpuestas; `cotejo_prensa_vs_diputados.csv` actualizado a 339 filas.
- **Constructor de datos (`transcripciones/1916presi/datos_1916p.py`)**: `'La Reacción': 'LR'` en `ABREV` (todas las filas tienen clave válida), `UMBRAL_SUSTITUTO = None` intacto. Ejecutado `python transcripciones/1916presi/datos_1916p.py` sin errores; cierres provinciales consistentes y por debajo/iguales a `wiki_provincias_1916.json`.
- **Atlas y controles (`mapas/mapa1916/CONTROL_ATLAS.json` y `dataset_1916.json`)**: `unidades_geometricas: 444`, `unidades_con_votos: 273` (`272` con ganador: UCR 126, CON 100, PDP 33, DIS 10, PS 3 + `1` empate San Blas de los Sauces), `86` en gris (`#9e9e9e`), `85` territorios/Los Andes (`#cfcfcf`), `sin_poligono: []`, `filas_fuente_usadas_sin_duplicar: 273`. `mapas/mapa1918/` sin cambios en `git status`.
- **Documentación**: `mapas/mapa1916/LEEME_1916.md`, `transcripciones/1916presi/LEEME.md` y `mapas/mapa1916/SESION_2026-12-08.md` actualizados y coherentes con los números finales.
- **Dictamen final**: Integración 100% verificada. Aprobado para cierre.
