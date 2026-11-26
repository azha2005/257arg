# Atlas presidencial 1963 (7 de julio de 1963)

Construido con `python mapas/mapa1963/build_1963.py`, siguiendo la familia Cantón 1958-1965 (`transcripciones/canton5865/atlas5865.py`) y la plantilla estilo Wikipedia 1999. Geometría base de `Departamentos_1960` (`geom60.py`), con los 122 polígonos de la Provincia de Buenos Aires disueltos en las **8 secciones electorales** de la Ley 5109.

## Fuentes

- **Totales nacionales y cartel (`wiki_nacional_1963.json`)**: artículo de Wikipedia en español *Elecciones presidenciales de Argentina de 1963* (`transcripciones/canton5865/wiki/w1963.txt`, revisión `176082419`). Votos positivos = `7.651.985`; en blanco = `1.884.435`; anulados = `173.696`; votantes = `9.710.116`; inscriptos = `11.356.240` (`85,5 %`).
- **Provincias sólidas (18 completas + Santa Fe salvo Rosario) y tarjetas provinciales de Mendoza, San Juan y Buenos Aires**: D. Cantón, *Materiales para el estudio de la sociología política en la Argentina*, tomo I (pp. 227-232, Ministerio del Interior, *Resultados Electorales Comparativos años 1960 - 1962 y 1963*), cuyas 23 filas provinciales cierran exactamente al voto con la tabla por provincia de `w1963.txt`.
- **Capital Federal (20 circunscripciones)**: CD de D. Cantón y J. R. Jorrat, *Elecciones en la ciudad*, t. III (`datos/canton_ciudad/cd_largo.csv`, archivo `(69) CF1963PRAS.XLS`). A diferencia de Cantón t. I y Wikipedia (que suman Tierra del Fuego en «Capital Federal y Tierra del Fuego» con `1.658.160` votos totales), el CD registra únicamente la Capital Federal (`1.663.131` votantes, `1.854.254` inscriptos).
- **Buenos Aires (8 secciones electorales)**: actas de la Junta Electoral de la Provincia de Buenos Aires (`transcripciones/canton5865/busqueda_1957_1963/1963_multimodal/pba_1963_secciones.csv`), tomadas del escrutinio por sección de **Electores provinciales** (`136` bancas) votados el mismo 7 de julio de 1963 (única categoría publicada con desglose seccional completo). La suma de `TOTAL_VOTOS_EMITIDOS` de las 8 secciones (`3.295.918`) coincide exactamente con la participación presidencial de `apym_4-ov-1963` / Wikipedia; en la tarjeta provincial se muestran los votos exactos de **Electores de Presidente y Vice** (`104` electores, `844.956` UCRP vs. `644.237` UCRI, etc.).
- **Mendoza (18 departamentos)**: acta de la Junta Electoral de Mendoza, exp. `38-D-1963` (`mendoza_1963_departamentos.csv`, categoría `Electores de Presidente y Vice`). Los positivos departamentales suman `377.205`, idéntico al total de Cantón t. I / Wikipedia; los blancos/anulados del resumen del acta (`18.596`) corresponden a otra categoría y no se incluyen en las fichas departamentales (la ficha provincial usa los totales presidenciales completos de Cantón t. I).
- **San Juan (19 departamentos)**: acta de la Junta Electoral de San Juan, exp. `13-OV-1963` (`sanjuan_1963_departamentos_y_secciones.csv`, categoría `Electores de Presidente y Vicepresidente`). Los positivos suman `128.859` frente a `128.857` en Cantón t. I / Wikipedia (`+2` en Cruzada Renovadora), sin desglose departamental de blancos, anulados ni padrón.
- **Santa Fe / Departamento Rosario (`solidExcept`)**: escrutinio de `Electores de Presidente` para el Dpto. Rosario publicado en *El Litoral* (`1963-07-22`, p. 4, `santafe_rosario_1963_litoral.csv`). Los totales provinciales de *El Litoral* para Santa Fe coinciden exactamente con Cantón t. I (`1.049.663` votantes); el resto de la provincia se pinta en color sólido (`DATA.solidExcept`).

## Bloques y cobertura

| Bloque | Descripción | Votos Wikipedia | Unidades ganadas | Base híbrida mapa |
|---|---|---:|---:|---:|
| `UCRP` | Arturo Umberto Illia (UCR del Pueblo) | 2.441.064 | 191 | 2.432.712 |
| `UCRI` | Oscar Alende (UCR Intransigente) | 1.593.002 | 74 | 1.581.222 |
| `ARA` | Pedro E. Aramburu (UDELPA + PDP + Alianza Misionera + UDELPA-PDP Formosa) | 1.362.596 | 26 | 1.313.168 |
| `FNPC` | Emilio Olmos (h) (Fed. de Partidos de Centro y conservadores provinciales) | 511.779 | 37 | 519.306 |
| `TB` | Partido Tres Banderas | 113.941 | 4 | 113.941 |
| `PBL` | Partido Blanco | 70.860 | 4 | 70.860 |
| `UCRB` | UCR Bloquista | 46.088 | 14 | 46.088 |
| `MFD` | Mov. Federal Democrático | 42.116 | 23 | 42.116 |
| `UCCR` | Cruzada Renovadora | 31.718 | 2 | 31.720 |
| `MPN` | Mov. Popular Neuquino | 20.648 | 16 | 20.648 |

Notas:
- `ARA` reúne UDELPA (`726.861`), PDP (`619.481`), Alianza Misionera (`14.453`) y UDELPA-PDP de Formosa (`1.801`), igual que la Wikipedia. Usa la sigla `ARA` en la leyenda para representar conjuntamente ambos partidos sin atribuir un emblema de parte.
- En Buenos Aires, las diferencias de voto positivo entre la base híbrida del mapa y el cartel nacional provienen exclusivamente de usar Electores provinciales en las 8 secciones (`UCRP 836.771` vs `844.956` Pres, `UCRI 632.994` vs `644.237` Pres, etc.) más las diferencias entre `CF1963PRAS` y «Capital Federal y Tierra del Fuego» de Cantón t. I.
- Tierra del Fuego (`#cfcfcf`, territorio nacional) e Islas Malvinas (`#a9a9a9`, sin dato) se representan en gris. En el modo `PART` (`Participación`), Buenos Aires (secciones), Mendoza, San Juan y Rosario muestran `#dadada` («Sin padrón por unidad en la fuente»), mientras el minimapa `#pv` conserva la participación provincial oficial de Cantón t. I / Wikipedia.

## Salidas y verificación

- HTML y datos: `mapas/mapa1963/atlas_1963.html` (`2,67 MB`), `mapas/mapa1963/dataset_1963.json`, `mapas/mapa1963/faltantes_1963.json`, `mapas/mapa1963/wiki_nacional_1963.json`.
- PNG: `png_blanco/mapa1963/` y `png_transparentes/mapa1963/` (5 modos: `gan`, `ucrp`, `ucri`, `ara`, `par`), renderizados con Chrome vía Playwright (`errores de página: []`, `modos que no coinciden con el hash: []`).
- Verificación visual directa de los 5 PNG y verificación interactiva de fichas en navegador sin cabeza. Sin catálogo del sitio ni commit.
