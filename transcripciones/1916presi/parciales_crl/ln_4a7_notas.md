# Relevamiento de *La Nación* (CRL), 4 al 7 de abril de 1916 (`@ln-4a7`)

## 1. Cobertura examinada (92 TIFFs agotados)
Se corrió Tesseract (`eng`, `--psm 3`) sobre los **92 TIFFs** de `e:\dataeleccproyecto\_local\crl1916\LN\` (`LN_1916-04-04` a `04-07`), guardando los textos en `_local/crl1916/ocr/ln-4a7/` y hojas de miniaturas de los 4 números. Todas las páginas electorales, políticas y vecinas fueron revisadas visualmente en recortes nativos en `_local/crl1916/crops/ln-4a7/` (y el resto de las 83 páginas se barrió por miniaturas y búsqueda léxica en OCR sin hallazgos electorales ocultos):

| Fecha | Páginas (total) | Páginas electorales / políticas revisadas | Contenido principal |
|---|---|---|---|
| **1916-04-04** | 22 (`p0001`–`p0022`) | `p0010`–`p0011` (`p0008`–`p0009`, `p0012` chequeadas) | Primeros escrutinios: Buenos Aires (La Plata), Corrientes (Cap. parcial), Catamarca (Cap., Ambato, Valle Viejo, Piedra Blanca, Capayán 7 mesas), San Juan (Cap. parcial), Salta (9 mesas Rectoral), Mendoza (Cap.); crónicas y totales de sufragantes en provincias. |
| **1916-04-05** | 26 (`p0001`–`p0026`) | `p0011` (`p0001`, `p0010`, `p0013` chequeadas) | Capital Federal (29 urnas sec. 1.ª), Buenos Aires (La Plata, Avellaneda, Alberti, Ayacucho, Balcarce, Almirante Brown), Catamarca (Paclín, **Santa Rosa 3 mesas**), Salta (Cap., **Rosario de Lerma** parcial, **Rosario de la Frontera**, **La Caldera**), San Juan (Concepción, **Chimbas m.1–2**, Puyuta m.1–3), Mendoza, La Rioja (Cap.), Corrientes (Itatí, San Luis parcial). *(Nota: el recuadro «RESULTADO DEL ESCRUTINIO» de p. 1 es un aviso de aceite «Boccanegra»; p. 13 trae elecciones provinciales de La Plata).* |
| **1916-04-06** | 22 (`p0001`–`p0022`) | `p0010` (`p0009` chequeada) | Capital Federal (`Cómputo Oficial`, sec. 1–2), Buenos Aires, Córdoba (Cap. sec. 1–5), Corrientes (Empedrado, **San Cosme**, San Luis parcial), **Catamarca** (**La Paz**, **Santa Rosa**, **El Alto**, **Ancasti**, Tinogasta, Pomán), Jujuy (protesta general), Mendoza, Tucumán, Salta (**Las Zorras/Rosario de Lerma**, **Campo Santo** parcial, acumulados de La Viña+La Merced y Cerrillos+Iruya+Orán), San Juan (acumulados Trinidad y Santa Lucía), San Luis (Cap. parcial), La Rioja. |
| **1916-04-07** | 22 (`p0001`–`p0022`) | `p0009`–`p0010` (`p0008`, `p0011` chequeadas) | Capital Federal (`Cómputo Oficial`, sec. 1–4), Buenos Aires, Santa Fe (Cap. parcial), Córdoba (Cap. sec. 6–10 y cierre, Calamuchita, Colón, Cruz del Eje solo diputados, Ischilín, **General Roca**, **Juárez Célman**, Minas; anuladas p. 10), Santiago del Estero (Cap. 7 mesas urbanas), San Luis (Cap., parciales Pringles/Mercedes), Corrientes (Mercedes/Saladas/San Roque), Salta (acumulado Chicoana+Guachipas+Anta), Catamarca (Belén, Andalgalá, Santa María y cierre), Entre Ríos (Paraná ciudad; 25 anuladas), La Rioja, Jujuy (El Carmen, San Pedro, Ledesma), Tucumán, Mendoza, San Juan (acumulados Santa Lucía/Pocito/Sarmiento/Caucete/25 de Mayo+Angaco Sud+Albardón). |

---

## 2. Hallazgos consolidados en `ln_4a7.csv` (11 filas: 9 completas + 2 parciales explícitas)

### A. Polígonos grises recuperados completos (9)
1. **Catamarca (`La Paz`, `Santa Rosa`, `El Alto`, `Ancasti` — 4/4 grises de la provincia cubiertos)** — `04-06` p. 10 (`ln0406_p10_catamarca.png`, `zoom_0406_cat_este.png`):
   - El despacho `"Catamarca, abril 5"` explicita que en los cuatro departamentos del este se votó **lista íntegra de electores a presidente** junto con el candidato a diputado nacional (`Galíndez` / `Acuña`):
     - **La Paz**: Concentración (PDP) `673`, Radicales (UCR) `551` (idéntico a Cantón t. II diputados).
     - **Santa Rosa**: Concentración (PDP) `354`, `16` en blanco; sin mención de radicales (el acumulado posterior de la lista radical suma `0` para Santa Rosa y Cantón diputados da `354 / 0`; en `04-05` p. 11 3 de 4 mesas daban `347` Concentración y `114` en blanco, `zoom_0405_catamarca.png`).
     - **El Alto**: Concentración (PDP) `630`, Radicales (UCR) `212` (el acumulado radical posterior `3.033 + 769 + 262 = 4.064` cierra con `212`; Cantón t. II diputados da `222`).
     - **Ancasti**: Concentración (PDP) `370`, Radicales (UCR) `28`, `233` en blanco (idéntico a Cantón t. II diputados).
   - *Reserva de cierre (`04-07` p. 9, `zoom_0407_catamarca.png`)*: `"Catamarca, 6"` dice «se escrutaron las mesas que se reservaron de Tinogasta, anulándose las de Ancasti, otra de La Paz y otra de Capayán»; sin embargo, el total provincial final (`8.795` Concentración, coincidente exacto con `wiki_provincias_1916.json`) mantiene incorporados los `370` de Ancasti y `673` de La Paz, por lo que las anulaciones refieren a mesas observadas/protestadas.

2. **Corrientes — `San Cosme` (1/1 gris restante de la provincia)** — `04-06` p. 10 (`ln0406_p10_corrientes_c3.png`, `zoom_0406_sancosme.png`, `digit_0406_sancosme_cmp_3x.png`):
   - Despacho `"Corrientes, 4"`: `liberales 570 votos, autonomistas 420 y radicales 278` (inmediatamente seguido por el acumulado de **electores de presidente** `4.281 / 3.471 / 2.081`, donde se incorporan Empedrado y San Cosme).
   - *Reserva crítica de lectura (`570` vs `470`)*: en la imagen (`digit_0406_sancosme_cmp_3x.png`) se lee literalmente `570` (el `5` tiene barra horizontal superior plana idéntica a `593` líneas arriba, distinta del `4` angular de `420` y `446`). Como Cantón t. II (diputados) trae `470` liberales (`420` aut., `278` rad.), `570` podría ser errata telegráfica/tipográfica por `470`. Además hubo protesta autonomista por detención de dirigentes (desestimada por la Junta). Se sugiere verificar en `LN 8-25 abr` y `LP 13-14 abr`.

3. **Córdoba (`General Roca` y `Juárez Célman` — 2/4 grises de la provincia)** — `04-07` p. 9 (`digit_0407_cba_isch_gr_jc.png`, `digit_0407_gr_jc_3x.png`):
   - **General Roca**: `Para electores radicales 1125 votos, demócratas, 713` (diputados: radicales `1.125`, Del Barco `817`, Núñez `727`, Rothe `713`, Maidana `721`, Pitt `714`, Iturraspe `714`). Resuelve el error de Cantón t. II que repetía `6.300 / 846` de Juárez Célman en ambos departamentos.
   - **Juárez Célman**: `Para electores radicales 2175 votos, demócratas 724` (diputados: radicales `2.175`, Del Barco `830`, Núñez/Rothe/Maidana/Pitt/Iturraspe `_24`). *Reserva visual*: el primer dígito de Demócratas electores (`_24`) está roto/borroso; por forma del trazo se lee `724` (igual que `General Roca 713`), aunque no puede descartarse `524` (como `Iturraspe 524`) ni `824` (cercano a `Del Barco 830`). No cambia el ganador (`UCR 2.175`).
   - *Mesas anuladas (`04-07` p. 10, `ln0407_p10_cba_comp.png`)*: convocadas a complementarias Villa Sarmiento (General Roca) mesas 1, 2 y 3, y Laboulaye (Juárez Célman) mesas 3 y 5 (también Calchín m.1 en Río Segundo, Ambul m.1 y Tránsito m.2 en San Alberto, Yucat m.2 en Tercero Abajo y Arias m.5 en Marcos Juárez).
   - *Nota sobre `Cruz del Eje`*: `LN 7-abr p. 9` publica solo diputados (`Del Barco 1091, Núñez 612, Rothe 691, Maidana 1001, Pitt 591, Iturraspe 837; radicales González 1946...`), sin línea `Para electores`, por lo que NO se transcribe. (`Río Seco` no aparece en 4–7 abr).

4. **Salta (`La Caldera` y `Rosario de la Frontera` — 2 grises completos)** — `04-05` p. 11 (`ln0405_p11_salta_top.png`, `zoom_0405_salta.png`):
   - **La Caldera**: `provincialistas 217 votos, radicales 119` (suma en el cuadro de Electores `3.056 / 2.738 / 5`; Exp. 58-D diputados: `216 / 119`).
   - **Rosario de la Frontera**: suma de 1.ª sección (6 mesas: `504` provincialistas, `97` radicales, `17` en blanco) + 2.ª sección (5 mesas: `277` provincialistas, `49` radicales) = **`781 PDP / 146 UCR`** (el acumulado de Electores sube de `2.570` a `2.738` UCR sumando `+49 + 119 = +168` exacto con La Caldera; Exp. 58-D diputados: `781 / 145 / 1 PS`).

### B. Polígonos grises con parciales explícitos en `ln_4a7.csv` (2)
5. **Salta — `Rosario de Lerma` (PARCIAL sin 1.ª mesa protestada)**:
   - `04-05` p. 11 (`zoom_0405_salta.png`): `radicales 343 votos, provincialistas 605` (no se escrutó la 1.ª mesa por protesta, y faltaba Las Zorras).
   - `04-06` p. 10 (`digit_0406_salta_col5.png`, 4x NEAREST): mesa de Las Zorras, `provincialistas, 60 votos, radicales, 44` (segundo dígito empastado, admite lectura alternativa `48` o `43`).
   - Suma parcial = **`387 UCR / 665 PDP`** (o `391`/`386` según Las Zorras; Exp. 58-D diputados completo: `441 UCR / 639 UPV`). Cotejar en `LN 8–25 abr` si se escrutó o anuló la 1.ª mesa.
6. **Salta — `Campo Santo` (PARCIAL sin 2 mesas observadas de General Güemes)**:
   - `04-06` p. 10 (`digit_0406_salta_col5.png`, 4x NEAREST con margen completo): 1.ª sección (`214` provincialistas, `181` radicales — con reserva menor frente a `161`) + General Güemes (`164` provincialistas, `67` radicales, `61` socialistas; «En este pueblo hay dos mesas observadas»).
   - Suma parcial = **`248 UCR / 378 PDP / 61 PS`** (coherente con `256` UCR derivado en LP; Exp. 58-D diputados completo: `282 UCR / 427 UPV / 84 PS`). Cotejar en `LN 8–25 abr` si se escrutaron las 2 mesas observadas.

---

## 3. Departamentos parciales / acumulados mixtos y mejoras de filas existentes (para consolidación con `@ln-8a11`, `@ln-12a18`, `@ln-19a25` y `@lp-crl`)

- **Capital Federal (PDP por circunscripción)**: **NO DISPONIBLE en `LN 4–7 abr`**. En `04-05` p. 11 (29 urnas sec. 1.ª), `04-06` p. 10 (`Cómputo Oficial`, sec. 1–2) y `04-07` p. 9 (`Cómputo Oficial`, sec. 1–4), la tabla `ELECTORES` solo lista `Radicales` y `Socialistas` (más `Socialistas Argentinos 28` en p. 11 del 5-abr). El PDP figura únicamente bajo `DIPUTADOS` (y en los cuadros históricos `El electorado y los partidos`, que aclaran medir diputados).
- **Córdoba (confirmación de cifras tapadas por pliegue en *La Prensa*)** — `04-07` p. 9 (`zoom_0407_cba_c5_a.png`, `zoom_0407_cba_c5_b.png`):
  - **Capital**: `Para electores radicales, 8923 votos, demócratas, 2590, socialistas, 242` (confirma exacto `laprensa_departamentos.csv` fila 15).
  - **Calamuchita**: `radicales 1157 votos, demócratas 884` (confirma exacto fila 16).
  - **Colón**: `Para electores radicales, 1347 votos, demócratas 511, socialistas, 35` (confirma exacto fila 17).
  - **Minas**: `Para electores radicales 461 votos, demócratas 468` (confirma categoría de electores para fila 19).
  - **Ischilín**: imprime `1194 / 371` para electores (errata por `1104` en diputados arriba y en LP fila 18).
- **Catamarca (confirmación de categoría y cotejos)**:
  - `04-04` p. 10 (`ln0404_p10_r2c1.png`), `04-05` p. 11 (`zoom_0405_catamarca.png`), `04-06` p. 10 (`zoom_0406_cat_este.png`) y `04-07` p. 9 (`zoom_0407_catamarca.png`) confirman que en toda Catamarca los votos se emitieron por **listas íntegras de electores y diputados** (`Capital` 833/1362/39, `Ambato` 201/297, `Valle Viejo` 340/492, `Piedra Blanca` 245/406, `Capayán` 7 mesas 261/450, `Belén` 545/755, `Andalgalá` 201/819, `Santa María` 813/337).
  - Variantes menores respecto de `laprensa_departamentos.csv`: `Paclín` `354 UCR / 254 PDP` en LN `04-05` p. 11 (vs `358/258` LE); `Pomán` `262 UCR / 467 PDP` en LN `04-06` p. 10 (vs `266/467` LE); `Tinogasta` (18 mesas sin 2 observadas) `769 UCR / 869 PDP` en LN `04-06` p. 10 (vs `769/809` LE); total provincial final en LN `04-07` p. 9: `8.795` Concentración, `5.761` UCR (`5.751` en la tabla), `41` PS, `533` en blanco (15.141 votantes).
- **San Juan (`Chimbas` y parciales/acumulados)**:
  - **Chimbas** (`04-05` p. 11, `ln0405_p11_salta_top.png` y `ln0405_p11_sanjuan_c3.png`): registra **2 mesas** (vs 1 urna `84/54` en `laprensa_departamentos.csv` fila 134):
    - Mesa 1: `Quiroga 84, De la Rosa Ponte 84, Vidart 70, Videla 71; no hubo votos socialistas` (diputados; se incorpora en el acumulado previo de electores `1.713 / 1.640 / 263`).
    - Mesa 2 (sellos destruidos): `tanto para diputados, como para electores: radicales, 84 votos, concentración 56` (vs `84/54` en LE).
  - **Concepción** (`04-05` p. 11): `Electores: Concentración 759, radicales 602, socialistas 47` (vs `758/608/38` en LR).
  - **Puyuta (Desamparados, 3 mesas)** (`04-05` p. 11, `ln0405_p11_sanjuan_c3.png`): m.1 `88 R / 57 C`, m.2 `90 R / 51 C / 5 S`, m.3 `75 R / 76 C` (suma `253 R / 184 C / 5 S`; el acumulado de electores sube a `2.049 R / 1.880 C / 268 S`).
  - **Acumulados 04-06 y 04-07** (`ln0406_p10_sanjuan_top.png`, `ln0407_p10_jujuy_sj.png`, `zoom_0407_sj_col1.png`):
    - `04-06` p. 10: tras Trinidad parcial (`2.270 R / 2.112 C`) y Santa Lucía (1 mesa anulada), pasa a `3.560 C / 3.560 R` (salto que engloba más de un tramo).
    - `04-07` p. 10: tras últimas mesas de Santa Lucía + Pocito + Sarmiento/Retamito/Cieneguita/Berros -> `4.780 C / 4.464 R`; tras Caucete (10 mesas) -> `5.519 C / 4.708 R / 378 S`; tras `25 de Mayo, Angaco Sud y Albardón` (agrupados) -> `6.546 C / 5.648 R / 378 S`. Quedan agrupados; no separables sin los días 8–25.
- **Santiago del Estero (solo inicio de Capital)** — `04-07` p. 9 (`zoom_0407_sde.png`):
  - `04-04` p. 11 (`ln0404_p11_r1c1.png`): solo 180 de 235 urnas recibidas; cálculo previo del diario *El Liberal* sobre `4.212` votantes de Capital (`2.192 rad. / 1.600 U.D. / 300 dem. / 120 soc.`), previo al escrutinio de la Junta (no transcripto al CSV).
  - `04-07` p. 9 (`"Santiago del Estero, 6"`): **7 únicas mesas urbanas de Capital**: `Para electores: radicales 553 votos, Unión Democrática 256, demócratas progresistas 41`. Parcial inicial; consolidar con `@ln-8a11`.
- **Salta (otros departamentos en acumulados mixtos y Capital)**:
  - `Capital`: `04-04` p. 10 (9 mesas Rectoral: `496 R / 330 P / 5 S`), `04-05` p. 11 (`ln0405_p11_salta_cap.png`: Rectoral `1.125 R / 794 P` + Candelaria `967 R / 721 P` = `2.092 R / 1.515 P / 5 S` vs `2.100 / 1.522` en LE).
  - `04-06` p. 10 (`ln0406_p10_r2c3.png`): `La Viña + La Merced (Cerrillos)` llevan el acumulado a `4.022 P / 3.267 R`; `Cerrillos + Iruya + Orán` a `5.037 P / 3.995 R / 93 S`.
  - `04-07` p. 9 (`zoom_0407_catamarca.png` / `ln0407_p09_ctes_sal_cat.png`): `Chicoana + Guachipas + Anta` agrupados llevan el acumulado a `6.928 P / 5.132 R / 93 S`. No separables sin días 8–25.
- **San Luis**:
  - `04-07` p. 9 (`ln0407_p09_sde_sl.png`): `La Capital` termina en `1.290 D / 1.217 P / 715 R` (confirma exacto `laprensa_departamentos.csv` fila 135).
  - Luego `"San Luis, 6"` escruta parcialmente `Pringles` (+ 2 de Saladillo, Fraga, Durazno y 1 de Paso Rey) llegando al acumulado `1.871 D / 1.336 P / 965 R` (salto `+581 D / +119 P / +250 R`), y luego Carolina, La Toma y hasta la 7.ª mesa de Mercedes (`2.050 D / 1.726 P / 1.246 R`). No se separa `Coronel pringles` por quedar incompleto y mezclarse con `General Pedernera` antes de cerrar.
- **Entre Ríos**:
  - `04-04` p. 11 y `04-05` p. 11: solo totales de votantes / espera de urnas.
  - `04-07` p. 9 (`ln0407_p09_sl_cat_er.png`): anulación de 25 urnas (11 en Gualeguaychú) y escrutinio de **Paraná ciudad** (`2.683 UCR / 1.749 PDP / 154 PS`, parcial urbano; `laprensa_departamentos.csv` fila 146 tiene `4.626 / 3.887 / 147`).
- **Jujuy**:
  - `04-04` y `04-05` p. 11: totales de sufragantes por departamento (`Capital 1906, San Antonio 318`, etc.; total `8.576` sin Valle Grande).
  - `04-06` p. 10 (`ln0406_p10_jujuy_sj_fold.png`): pliegue cortado en inicio de Capital.
  - `04-07` p. 10 (`zoom_0407_jujuy.png`, `digit_0407_jujuy_sp_led.png`): `El Carmen` (`405 P / 331 R`), `San Pedro` (mesas 1–10, ventaja provincialista `142`), `Ledesma` (mesas 1–8, ventaja provincialista `123`), acumulado `2.566 P / 1.929 R` (que incluye `Capital + San Antonio` agrupados antes de El Carmen).
