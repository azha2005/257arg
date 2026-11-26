# Postura de cada diputado en el debate de la monarquía (julio-agosto de 1816)

Pedido del usuario (19-nov-2026): usar el debate de la monarquía como el modo «voto por gobernador» de 1827, asignar cada
diputado a la «lista» más cercana y buscar a fondo su postura. Datos en `diputados_1816.csv` (columnas `lista` y `base`).

## Qué se discutió

El 6 de julio Belgrano propuso en sesión secreta una monarquía temperada con un descendiente de los Incas; el 12 Acevedo lo
llevó a la sesión pública (con sede en el Cuzco). Hubo debate el 15, 19, 20 y 31 de julio y el 5 y 6 de agosto. **No hubo
votación nominal**: el 19 de julio se fijó una mayoría de dos tercios y la cuestión quedó pendiente. Pérez Guilhou (1966) y
Durán (2016) coinciden en que casi todos aceptaban la **monarquía constitucional**; la divisoria fue **el Inca y el Cuzco**.
Por eso las listas no son monarquía contra república, sino:

| Lista | Qué agrupa | Diputados |
|---|---|---|
| A, monarquía incaica | el plan de Belgrano: Inca y, para varios, el Cuzco | 13 |
| B, monarquía constitucional sin el Inca | votar primero la forma, sin dinastía ni capital; la diputación porteña | 9 |
| C, consultar a los pueblos o república | Oro (consulta previa); Maza (republicano según Aroca) | 2 |
| D, sin postura conocida | sin intervención registrada, fuentes contradictorias o ausentes durante el debate | 11 |

## Base de cada asignación (`base`)

- `explicita`: intervención en *El Redactor del Congreso* (Biblioteca de Mayo XIX, 1.ª parte, texto de Internet Archive) o
  documento propio (informe de Sáenz, carta de Anchorena).
- `diputacion`: no hablaron, pero el informe de Antonio Sáenz a la Junta Electoral (1-feb-1817) atribuye la postura a toda su
  diputación: «Los diputados de Córdoba, los de Salta y casi todos los del Perú hicieron formal empeño para que al mismo tiempo
  se declarase por capital al Cuzco y se pusiese la dinastía en la familia de los Incas. Representamos que para dar monarca al
  país se necesitaban poderes especiales…» (Museo Mitre, *Documentos del archivo de Pueyrredón* III, pp. 265-266, citado en
  Ravignani, «La Constitución de 1819», y en Pérez Guilhou).
- `cercania`: Aráoz pidió votar primero la forma de gobierno y después la dinastía, que era la táctica porteña.
- `secundaria`: solo en un trabajo secundario (Maza).
- `contradictorio`, `sin_dato`, `ausente`: van a D.

## Casos discutidos

- **Anchorena** (B): su discurso del 6 de agosto contra la monarquía y por la federación es el que la historiografía clásica
  leyó como republicano (Irazusta, Estrada). Pérez Guilhou muestra que en las sesiones secretas votó la monarquía constitucional
  y que en 1846 dijo haber rechazado al Inca, no la forma. El 12 de julio había escrito que la monarquía con los Incas estaba
  «muy bien recibida» (Fraga).
- **Oro** (C): pidió consultar a los pueblos el 15 de julio; el 4 de septiembre firmó, con reservas, las instrucciones
  monárquicas. Tres lecturas (republicana, monárquica, escrúpulo de poderes) en Durán 2016 y Tau Anzoátegui 1966.
- **Godoy Cruz** (A): el 5 de agosto aceptó el objeto (los Incas) pero no el principio de restitución, y llevó el plan al
  Cabildo de Mendoza con el aval de San Martín; Mitre lo ve tibio y, según Durán, el 4 de septiembre dejó constancia de que la
  república era la forma más estimada por los pueblos.
- **Sánchez de Bustamante** (D): las fuentes secundarias se contradicen.
- **Sánchez de Loria**: Souto lo pone por Jujuy; fue diputado por Charcas.
- Fuera del debate: **Zudáñez** (Charcas, desde 1817), el único republicano declarado según Pérez Guilhou (voto salvado del
  3-nov-1819 contra el duque de Luca); **Pueyrredón**, ya Director, prefería un príncipe portugués.

## Votación nominal que sí existe

Traslado del Congreso a Buenos Aires (sesiones del 23 y 25 de septiembre de 1816, Ravignani I, pp. 259-260): mayoría de 28
votos con la oposición de Pérez Bulnes y Salguero (Córdoba), Boedo (Salta) y Pacheco de Melo (Chichas) (Souto 2016, nota 38).

## Voto popular «como lista»

Solo Buenos Aires tiene voto popular conservado (ver `transcripciones/1815/`). Cadena: votos de cada mesa → el elector que
ganó la mesa → sus siete nombres en la Junta (1/7 cada uno) → los que salieron diputados, con su lista. En la ciudad cada
votante escribía doce nombres, así que sus votos por candidato se dividen por 12. Los siete porteños están en la lista B: de
los votos de las mesas con votos por candidato, 344 llegan a B, 390 a nombres que no salieron diputados y 851 a quienes no
salieron electores (cifras de `mapas/mapa1815/mesas_1815_mon.geojson`).

## Fuentes

- *El Redactor del Congreso Nacional* 1816-1820, en *Biblioteca de Mayo* XIX, 1.ª parte (Senado, 1968), Internet Archive
  `bibliotecademayo`, Tomo_XIX.I.
- D. Pérez Guilhou, *Las ideas monárquicas en el Congreso de Tucumán*, Depalma, 1966 (extractos pp. 18-24 y 101-105).
- R. Fraga, «El proyecto de la monarquía atemperada Inca en el Congreso de Tucumán», *Anales ANCMyP*, 2016.
- N. Souto, «La idea de unidad en tiempos del Congreso de 1816-1819», *Anuario IHA* 16(1), e003, 2016.
- E. Ravignani, «La Constitución de 1819», *Boletín del Instituto de Investigaciones Históricas* 21 (con el informe de Sáenz).
- J. G. Durán, «El Congreso de la Independencia (1816). Memoria de hechos y protagonistas», *Teología* 120, 2016 (UCA).
- M. C. Aroca, «El papel de los diputados cuyanos en el Congreso de Tucumán» (Dialnet 8153159).
- Wikipedia en español: «Congreso de Tucumán» (rev. 176283968) y «Declaración de independencia de la Argentina» (rev. 175671186).

No se consultaron las actas secretas originales (Ravignani, *Asambleas constituyentes argentinas* I, pp. 497-519), que no
están en línea: las votaciones del 4 de septiembre se citan por Pérez Guilhou y Durán.
