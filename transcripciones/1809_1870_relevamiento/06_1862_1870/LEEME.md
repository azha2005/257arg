# Relevamiento 06: Organización Nacional (1862–1870)

Carpeta de salida: `transcripciones/1809_1870_relevamiento/06_1862_1870/`  
Repositorio de descargas y PNGs: `fuentes/digital_1809_1870/06_1862_1870/`  
Nota de cierre: tras interrupción técnica de `w-1862-1870`, los 6 CSVs producidos y sus PNGs de respaldo fueron auditados y consolidados por `verificador-b` en el cierre del 25-nov-2026 (con 3 correcciones puntuales documentadas abajo).

---

## 1. Archivos CSV generados (`10` archivos, `849` filas de datos)

Todos en **UTF-8 sin BOM**, 17 columnas estándar, `metodo_lectura = visual_png` / `visual_png_crop`, sin ceros silenciosos ni duplicados.

| Archivo | Filas | Contenido y alcance | Fuente principal |
|---|---:|---|---|
| `entre_rios_1870_schmit.csv` | 99 | Registro Cívico 1864 (6 deptos., Cuadro 1) y **Diputados Nacionales 1870 en Entre Ríos** (13 deptos. —Nogoyá ausente en la fuente—, Registro Cívico, votantes, J. C. Urquiza `3.626`, E. Ocampo `981`, Otros `25` = `4.632` + desglose nominal de Otros al pie). | Schmit (`espacioslegschmit.pdf`), pp. 15, 18–19 (impr. 18, 21–22) |
| `la_rioja_1870_deptos_hcdn.csv` | 42 | **Diputados Nacionales 1870 en La Rioja (1-ene-1870)** por **9 departamentos** (Capital, Arauco, Independencia, Guandacol, Belgrano, Famatina, Vinchina, San Martín, San Blas de los Sauces) + totales proclamados en letras (`Félix Luna 932`, `Serafín de la Vega 873`, `Arsenio Granillo 586`, `Nicolás Barros 487`, etc.; cierre exacto). | HCDN Archivo Histórico exp. `6-D-1870`, pp. 7–10 |
| `hcdn_diputados_1862_1870_escrutinios.csv` | 244 | Escrutinios generales de **20 expedientes HCDN (1862–1870)**: Córdoba 1862 (abr. anulada y jul.), Salta 1862 (+ actas diarias de **Parroquia de La Caldera** `73+82+89=244`), San Luis 1862, San Juan 1862, Jujuy 1863, Salta/La Rioja/BA 1866 (anuladas), BA/San Luis/Santiago/Jujuy/Tucumán (+ votos dispersos Trancas y Monteros)/San Juan/Salta/Entre Ríos/Catamarca/Córdoba/Mendoza 1868, Corrientes 1869, Mendoza/BA/Corrientes 1870. *(Corregido f.99: Manuel Arauz `7576 -> 7376` en `1_a-d-1868_p09.png`)*. | HCDN Archivo Wayback (`hcdn_wayback/*.pdf`) |
| `hcdn_diputados_1862_1868_extra.csv` | 112 | **11 expedientes HCDN adicionales (1862–1868)** en `hcdn_wayback/`: San Juan 1862 (`4-d-1862`), Catamarca 1862 (`10-d-1862`, 30 cand.), Jujuy 1862 (`12-d-1862`, 43 cand. sin Rinconada), Corrientes 1863 (`18-d-1863`), Catamarca 1864 (`9-d-1864`), Corrientes 1864 (`11-d-1864`), Entre Ríos 1864 (`14-d-1864`), Mendoza 1864 (`15-d-1864`), Córdoba 1864 (`20-d-1864`, 2 filas truncadas en margen), Entre Ríos 1867 (`15-d-1867`, `2.428`/`2.427`) y La Rioja 1868 anulada (`17-d-1868`). *(Descartados sin cifras: `3/5/6-d-1862`, `1-d-1863`)*. | HCDN Archivo Wayback (`hcdn_wayback/*.pdf`) |
| `elecciones_1864_1866_lna.csv` | 66 | **Convención Constituyente BA (22-jul-1866)**: tabla por 20 unidades de Ciudad y Campaña (`Club Libertad` vs `Disidentes`, conservando diferencias impresas `1.860` vs `1.869` y `204` vs `231`, y `00` explícitos) + 24 reportes cualitativos por parroquia/partido (`no hubo` y listas). *(Recortes 1864 y feb-1866 revisados sin cifras numéricas)*. | *La Nación Argentina* (BNMM `001197468`), 25 y 26-jul-1866 |
| `diputados_1866_provinciales_lna.csv` | 49 | Legislativas provinciales de Buenos Aires (25-mar-1866): listas en Ciudad (`Club Libertad` vs `Lista triunfante`), **exceso por parroquia en 10 parroquias** (`706` impreso / `704` suma vs `592` = `114`), Chivilcoy (`Salustiano Zavalía 490`, cita corregida a `18660327_p2_c34.png`) y 1ª Sección / Lobos (`Lauro Galíndez 2.118` vs `Toledo 1.339`). | *La Nación Argentina* (BNMM `001197468`), 27-mar y 3-abr-1866 |
| `diputados_1868_ba_partidos_lna.csv` | 79 | **Diputados Nacionales 1868 (1-ene-1868) en campaña de Buenos Aires**: partidos de Ensenada (`70`), Pilar (`90`), Salto (`137`), Barracas al Sud (`130`), Conchas (`42`), Navarro (`193`), Cañuelas (`218`), Bragado (`156`), Carmen de Areco (`304`), Azul (`117`), San Isidro (`83`), San Antonio de Areco (`75`) + constancias de `no_eleccion` / `sin_dato` (Ranchos, Lobos, Arrecifes, San Martín, Belgrano, Moreno, Chivilcoy). *(Corregidas 7 filas de 18 cols -> 17 cols)*. | *La Nación Argentina* (BNMM `001197468`), 4, 5 y 8-ene-1868 |
| `presidencial_1868_interior_y_ciudad_lna.csv` | 64 | **Presidencial 1868 (Ciudad e Interior)**: Ciudad BA 28 candidatos completos (`1.186`–`720` en zoom 300 DPI) + `no escruto` Catedral al Norte y Barracas al Norte; Mendoza Capital (`33` votos a Sarmiento); **8 secciones electorales de San Luis** (cualitativo); Colegio Electoral estimado (`43` vs `94`) y notas de Entre Ríos, La Rioja, Catamarca, Córdoba, San Juan y Salta. | *La Nación Argentina* (17/18/28/29-abr, 3 y 8-may-1868) y *La Patria* (2-may-1868) |
| `elecciones_1870_ba_nacion_prensa.csv` | 47 | **Elecciones 1870 en Buenos Aires y Córdoba**: Diputados Nacionales 1-ene-1870 en Tandil (`528`), Rauch (`275`), Necochea/Tres Arroyos/Tapalqué (`350` inscriptos), Arenales (`<= 80`), Baradero (`no hubo`), más escrutinio provincial del 5-may-1870 de los 7 electos (`Fernández 7972`..`Acosta 4056`, *La Prensa* `6356` vs HCDN `6352` para Costa); Legislativas BA 27-mar-1870 en Ciudad (5 sen., 13 dip.), 9.ª Sección/Lobos (`1.027/321` y `1.070/278` = `1.348`), San Isidro (`no hubo`), Flores y 8 deptos. de Córdoba sin cifra. | *La Nación* (8-ene y 5-abr-1870) y *La Prensa* (28-mar y 6-may-1870) |
| `presidencial_1862_senado_colegio.csv` | 47 | Colegio Electoral Presidencial 1862 (Asamblea del 5-oct-1862): Mitre `133` votos y Vicepresidente (`Paz 91`, `Taboada 16`, `Rojo 6`, etc. = `133`) en 13 provincias + Catamarca en blanco (`blanco`, `votos_num` vacío). | *Diario de Sesiones Senado 1862* (IA `diariodesesiones1862arge`), p. 530 (impr. 522) |

---

## 2. Exclusiones respetadas

- **1868 Presidencial (campaña BA y total ciudad)**: no duplicado (`mapas/mapa1868/`).
- **Capital Federal 1864 (diputados) y 1869 (gobernador)** del CD de Cantón: no duplicado.
- **Jujuy 1886 (`14-d-1886`)**: no incluido.

---

## 3. Descargado en `fuentes/digital_1809_1870/06_1862_1870/` pendiente de transcripción

Todo el lote ya recortado en `bnmm/crops_lna/`, `bnmm/crops_1870/` y los 15 expedientes HCDN pendientes en `hcdn_wayback/` quedaron revisados y volcados en los 4 CSVs agregados el 26-nov-2026 (`elecciones_1864_1866_lna.csv`, `presidencial_1868_interior_y_ciudad_lna.csv`, `elecciones_1870_ba_nacion_prensa.csv`, `hcdn_diputados_1862_1868_extra.csv`). Lo que queda sin agotar en disco:

1. **BNMM *La Nación Argentina* (`bnmm/001197468_lna/`, 58 PDFs) y `previews_lna/`**: revisar hojas no recortadas de oct-1862, may-1864 y feb-1866 (los recortes `crops_lna/` 1864–1868 ya quedaron agotados).
2. **BNMM *La Nación* 1870 (`bnmm/001197445_nacion/`, 17 PDFs), *La Prensa* 1870 (`bnmm/001197809_prensa/`, 16 PDFs) + `ia/laprensa_1870_txt/`**: revisar el resto de los números poselectorales de ene–may 1870 aún no recortados en `crops_1870/`.
3. **Internet Archive (`ia/`)**:
   - `registro-estadistico-de-buenos-aires-tomo-primero-1867_djvu.txt` y `diariodesesiones1886arge_djvu.txt` descargados solo en texto para verificar contenido estadístico/electoral y renderizar páginas si corresponde.

---

## 4. Leads para Wikipedia Library / archivos externos

- **Expedientes HCDN faltantes en Wayback CDX (`1862–1870`)**: varias provincias en 1864 y 1866 (p. ej. Buenos Aires 1864 ya cubierto en Ciudad por Cantón, pero falta campaña 1864 y varias provincias del Interior 1862/1864/1866/1870) requieren consulta directa en Archivo Histórico HCDN (`apym.hcdn.gob.ar` bloqueado por Cloudflare) o en los Diarios de Sesiones de Diputados 1862–1870.
- ***La Prensa* en Internet Archive (`LaPrensa_BuenosAires_1870*`) y *La Nación* 1870**: completar la lectura visual de ene–may 1870 (ya parcialmente indexada en `laprensa_1870_txt/` y `crops_1870/`).
- **Prensa provincial 1862–1870** (Córdoba, Corrientes, Entre Ríos, Tucumán, Salta, Mendoza, San Juan) y **Memorias del Ministerio del Interior 1863–1870** (bibliotecas digitales / Wikipedia Library) para desgloses departamentales ausentes en las actas generales de Legislaturas.
