"""Boletas de 1916 halladas en los expedientes HCDN y logos sacados de ellas, listos para Commons
(pedido del usuario, 14-dic-2026), más la propuesta de cambios al artículo de es.wikipedia.

    python commons/boletas_1916.py

Salida: commons/1916p/boletas_y_logos/ (aparte de subir/, que paquete.py borra y rehace):
  subir/<archivo> + subir/<archivo>.txt (wikitext de la página de Commons)
  LEEME_SUBIDA.md   orden de subida y licencias
  ARTICULO_1916.md  cambios propuestos al artículo «Elecciones presidenciales de Argentina de 1916»

Boletas: los recortes a 300 ppp de _local/mas1916/boletas/ (se hacen con el barrido descrito en
transcripciones/1916presi/boletas/LEEME.md). Logos: logos/Boleta_*.svg de
transcripciones/1916presi/boletas/hacer_logos.py.
"""
import pathlib, shutil, json, urllib.request, urllib.parse

ROOT = pathlib.Path(__file__).resolve().parents[1]
REC = ROOT / '_local/mas1916/boletas'
OUT = ROOT / 'commons/1916p/boletas_y_logos'
SUB = OUT / 'subir'
FECHA = '2026-12-14'
PDF = 'https://apym.hcdn.gob.ar/uploads/expedientes/pdf/{}.pdf#page={}'
UA = {'User-Agent': 'atlas-electoral-argentina/1.0 (proyecto de mapas)'}

LIC_BOLETA = '{{PD-AR-Anonymous}}\n{{PD-US-expired}}'
LIC_LOGO = ('{{PD-AR-Anonymous}}\n{{PD-US-expired}}\n'
            '<!-- vectorización del impreso original sin aporte creativo nuevo; la versión coloreada solo cambia el rayado por un color plano -->')

T = 'Boleta elecciones argentinas de 1916 - '
B = [  # (archivo local, nombre en Commons, expediente, página, es, en, categorías extra, otras versiones)
    ('1916_SanJuan_PS_presidente_y_diputados.png', T + 'Presidente y diputados San Juan - PS.png', '19-p-1916', 26,
     "Boleta doble del [[:es:Partido Socialista (Argentina)|Partido Socialista]] en San Juan para las elecciones del 2 de abril de 1916: "
     "a la izquierda, electores de presidente y vicepresidente (fórmula [[:es:Juan B. Justo|Juan B. Justo]] - [[:es:Nicolás Repetto|Nicolás Repetto]]; "
     "electores Ramón Arce, Absalón Carrizo, Eduardo R. Gonzales, Juan B. Guardia, Salvador Yrustia, Luis Marchio y Ramiro Ramírez); "
     "a la derecha, diputados nacionales Aldo Cantoni y Fernando Soldati. Lleva el sello de la Junta Electoral de San Juan. "
     "El presidente de la mesa 5 del colegio Capital retiró las boletas socialistas «por no reunir las condiciones» del decreto reglamentario "
     "del art. 41 de la ley 8871 y agregó esta al acta (p. 28 del mismo expediente).",
     "Double ballot of the Socialist Party in San Juan for the election of 2 April 1916: presidential electors (Juan B. Justo - Nicolás Repetto) "
     "on the left, national deputies Aldo Cantoni and Fernando Soldati on the right. The president of polling station 5 (Capital) withdrew the "
     "Socialist ballots as non-compliant and attached this one to the record (p. 28 of the same file).",
     ['Partido Socialista (Argentina)', 'Politics of San Juan Province'], []),
    ('1916_SanJuan_UCR_fraccion_Trinidad_m1.png', T + 'Presidente y diputados San Juan - UCR (fragmento).png', '19-p-1916', 38,
     "Fragmento de una boleta de la [[:es:Unión Cívica Radical|Unión Cívica Radical]] de San Juan (elecciones del 2 de abril de 1916), con la estrella, "
     "los candidatos a diputados Marcial V. Quiroga y Arturo de la Rosa Ponte y parte de la lista de electores. La Junta Escrutadora la halló en un "
     "sobre de la mesa 1 de Trinidad y la computó como voto en blanco (acta del 5 de abril, p. 42 del mismo expediente).",
     "Fragment of a Radical Civic Union ballot from San Juan (election of 2 April 1916). The scrutiny board found it in an envelope from polling "
     "station 1 of Trinidad and counted it as a blank vote (record of 5 April, p. 42 of the same file).",
     ['Unión Cívica Radical', 'Politics of San Juan Province'], ['dorso_ucr']),
    ('1916_SanJuan_UCR_fraccion_Trinidad_m1_dorso.png', T + 'Presidente y diputados San Juan - UCR (fragmento, dorso).png', '19-p-1916', 39,
     "Dorso del fragmento de boleta de la Unión Cívica Radical de San Juan hallado en la mesa 1 de Trinidad (elecciones del 2 de abril de 1916).",
     "Back of the Radical Civic Union ballot fragment found at polling station 1 of Trinidad, San Juan (2 April 1916).",
     ['Unión Cívica Radical', 'Politics of San Juan Province'], ['ucr']),
    ('1916_SanJuan_Concentracion_Civica_Rivadavia_m2.png', T + 'Presidente y diputados San Juan - Concentración Cívica.png', '19-p-1916', 40,
     "Boleta de la Concentración Cívica de San Juan, el partido del gobernador [[:es:Ángel Dolores Rojas|Ángel D. Rojas]], integrante de la "
     "[[:es:Concentración Nacional|Concentración Conservadora]] (elecciones del 2 de abril de 1916). La Concentración fue al comicio sin candidato "
     "presidencial: Luis Güemes había renunciado días antes; sus electores votaron a Rojas en el colegio electoral del 12 de junio. "
     "Lleva bandera, diputados Roberto Vidart y Horacio C. Videla "
     "y electores Saturnino S. Aráoz, Amador Izasa, José E. Delgado, Apolinar Flores, José P. Rodríguez, Cirilo Rojas y Juan Maurín. "
     "En el dorso, a mano: «voto por Partido Radical». La Junta Escrutadora la discutió (mesa 2 de Rivadavia) y por mayoría la computó como voto en "
     "blanco según el art. 62 de la ley 8871 (acta del 4 de abril, pp. 44-49 del mismo expediente).",
     "Ballot of the Concentración Cívica of San Juan, the party of governor Ángel D. Rojas, part of the Conservative Concentration (2 April 1916), "
     "which went to the polls without a presidential candidate after Luis Güemes withdrew; its electors voted for Rojas in the electoral college on 12 June. "
     "On the back, handwritten: «voto por Partido Radical». The scrutiny board counted it as a blank vote by majority (record of 4 April, pp. 44-49).",
     ['Politics of San Juan Province'], ['dorso_cc']),
    ('1916_SanJuan_Concentracion_Civica_Rivadavia_m2_dorso.png', T + 'Presidente y diputados San Juan - Concentración Cívica (dorso).png', '19-p-1916', 41,
     "Dorso de la boleta de la Concentración Cívica de San Juan de la mesa 2 de Rivadavia (2 de abril de 1916), con la leyenda manuscrita «voto por Partido Radical».",
     "Back of the Concentración Cívica ballot from polling station 2 of Rivadavia, San Juan (2 April 1916), handwritten «voto por Partido Radical».",
     ['Politics of San Juan Province'], ['cc']),
    ('1916_Jujuy_Partido_Provincial_Puch.png', T + 'Presidente y diputados Jujuy - Partido Provincial.png', '20-p-1916', 3,
     "Boleta del Partido Provincial de Jujuy, integrante de la [[:es:Concentración Nacional|Concentración Conservadora]] (elecciones del 2 de abril de 1916): "
     "electores de presidente y vicepresidente Napoleón Álvarez Soto, Leopoldo Bárcena, Manuel Iturbe, Vicente Cabrera, Alberto Zabala y Sergio F. Alvarado, "
     "y diputado nacional Ángel E. Puch. Al pie: «Boletas aprobadas por decreto de Marzo 18 de la Junta Escrutadora Nacional de Jujuy».",
     "Ballot of the Provincial Party of Jujuy, part of the Conservative Concentration (2 April 1916): six presidential electors and national deputy Ángel E. Puch.",
     [], []),
    ('1916_LaRioja_diputado_Pelagio_B_Luna.png', 'Boleta elecciones argentinas de 1916 - Diputado La Rioja - Pelagio B. Luna.png', '22-p-1916', 53,
     "Boleta de voto para diputado nacional por La Rioja a favor del Dr. Pelagio B. Luna, de la 2.ª mesa de la Capital, agregada al acta "
     "del escrutinio de 1916 (expediente 22-P-1916).",
     "Ballot for national deputy for La Rioja in favour of Dr. Pelagio B. Luna, polling station 2 of the Capital, attached to the 1916 scrutiny record.",
     [], []),
    ('1916_LaRioja_diputado_Jose_Maria_Jaramillo.png', 'Boleta elecciones argentinas de 1916 - Diputado La Rioja - José María Jaramillo.png', '22-p-1916', 57,
     "Boleta de voto para diputado nacional por La Rioja a favor del Dr. José María Jaramillo, de la 1.ª mesa del colegio electoral de la Capital, "
     "agregada al acta del escrutinio de 1916 (expediente 22-P-1916).",
     "Ballot for national deputy for La Rioja in favour of Dr. José María Jaramillo, polling station 1 of the Capital, attached to the 1916 scrutiny record.",
     [], []),
]
OTRAS = {'dorso_ucr': 1, 'ucr': 2, 'dorso_cc': 4, 'cc': 3}   # índice (en B) del archivo que va en «other versions»

L = [  # (archivo en logos/, nombre en Commons, expediente, página, fecha, es, en, categorías)
    ('Boleta_Concentracion_Civica_San_Juan_1916.svg', 'Bandera de la Concentración Cívica de San Juan (boleta de 1916).svg', '19-p-1916', 40, '1916',
     "Bandera del encabezado de la boleta de la Concentración Cívica de San Juan, integrante de la Concentración Conservadora, en las elecciones del "
     "2 de abril de 1916. Vectorización de la tinta impresa (sin redibujar); se descartaron el sello violeta de la Junta y las firmas.",
     "Flag from the header of the 1916 ballot of the Concentración Cívica of San Juan (Conservative Concentration). Vectorized from the printed ink.",
     ['Flags of political parties in Argentina', 'SVG flags of political organizations in Argentina', 'Politics of San Juan Province']),
    ('Boleta_Concentracion_Civica_San_Juan_1916_color.svg', 'Bandera de la Concentración Cívica de San Juan (boleta de 1916, en color).svg', '19-p-1916', 40, '1916',
     "La misma bandera de la boleta de la Concentración Cívica de San Juan (1916), con el rayado heráldico de las franjas de arriba y abajo "
     "reemplazado por celeste y el mástil y la franja del medio en blanco, como la bandera nacional; las ondas de la tela alrededor del mástil quedan transparentes. Se usa como emblema de la Concentración "
     "Conservadora en los mapas de la elección presidencial de 1916.",
     "The same flag with the hatched stripes coloured light blue and the pole and middle stripe white, as in the national flag.",
     ['Flags of political parties in Argentina', 'SVG flags of political organizations in Argentina', 'Politics of San Juan Province']),
    ('Boleta_Partido_Democrata_Cordoba_1919.svg', 'Logo del Partido Demócrata de Córdoba (boleta de 1919).svg', '167-ov-1919', 26, '1919',
     "Letras «P. D.» del encabezado de la boleta del Partido Demócrata de Córdoba para las elecciones de diputados nacionales de 1919 "
     "(lista de Mariano P. Ceballos, Manuel J. Astrada, Guillermo Rothe y otros). Vectorización de la tinta impresa, sin redibujar. "
     "El Partido Demócrata de Córdoba apoyó la candidatura presidencial de [[:es:Lisandro de la Torre|Lisandro de la Torre]] en 1916.",
     "The letters «P. D.» from the header of the 1919 ballot of the Democratic Party of Córdoba. Vectorized from the printed ink.",
     ['Logos of political parties in Argentina', 'Politics of Córdoba Province, Argentina']),
]


def existe(titulos):
    ok = set()
    for i in range(0, len(titulos), 40):
        u = 'https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode(
            dict(action='query', titles='|'.join(titulos[i:i + 40]), format='json', formatversion=2))
        for p in json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60))['query']['pages']:
            if not p.get('missing'):
                ok.add(p['title'])
    return ok


def info(es, en, fecha, fuente, autor, otras, lic, cats):
    return ('=={{int:filedesc}}==\n{{Information\n|description={{es|1=%s}}\n{{en|1=%s}}\n|date=%s\n|source=%s\n|author=%s\n'
            '|permission=\n|other versions=%s\n}}\n\n=={{int:license-header}}==\n%s\n\n%s\n') % (
        es, en, fecha, fuente, autor, otras, lic, '\n'.join('[[Category:%s]]' % c for c in cats))


def main():
    shutil.rmtree(SUB, ignore_errors=True); SUB.mkdir(parents=True)
    cats_todas = sorted({c for b in B for c in b[6]} | {c for l in L for c in l[7]} |
                        {'Ballot papers in Argentina', '1916 elections in Argentina', '1919 elections in Argentina'})
    hay = existe(['Category:' + c for c in cats_todas])
    faltan = [c for c in cats_todas if 'Category:' + c not in hay]
    ok = lambda cs: [c for c in cs if c not in faltan]
    filas = []
    for k, (src, nombre, exp, pag, es, en, cats, otras) in enumerate(B):
        shutil.copy2(REC / src, SUB / nombre)
        fuente = ('Cámara de Diputados de la Nación Argentina, expediente %s, p. %d: %s'
                  % (exp.upper(), pag, PDF.format(exp, pag)))
        ov = '\n'.join('[[:File:%s|]]' % B[OTRAS[o]][1] for o in otras)
        txt = info(es, en, '1916', fuente, '{{unknown|author}} (boleta impresa por la agrupación)', ov, LIC_BOLETA,
                   ok(['Ballot papers in Argentina', '1916 elections in Argentina'] + cats))
        (SUB / (nombre + '.txt')).write_text(txt, encoding='utf-8')
        filas.append('| %s | %s, p. %d |' % (nombre, exp.upper(), pag))
    for src, nombre, exp, pag, fecha, es, en, cats in L:
        shutil.copy2(ROOT / 'logos' / src, SUB / nombre)
        fuente = ('Vectorizado de la boleta del expediente %s de la Cámara de Diputados de la Nación Argentina, p. %d: %s '
                  '(código: transcripciones/1916presi/boletas/hacer_logos.py del proyecto de atlas electorales)'
                  % (exp.upper(), pag, PDF.format(exp, pag)))
        autor = '{{unknown|author}} (boleta impresa); vectorización: [[User:ItsAHardLife|ItsAHardLife]]'
        otras = '\n'.join('[[:File:%s|]]' % x[1] for x in L if x[1] != nombre and x[2] == exp)
        txt = info(es, en, fecha, fuente, autor, otras, LIC_LOGO, ok(cats + ['%s elections in Argentina' % fecha]))
        (SUB / (nombre + '.txt')).write_text(txt, encoding='utf-8')
        filas.append('| %s | %s, p. %d |' % (nombre, exp.upper(), pag))
    leeme = f"""# Boletas de 1916 y logos sacados de ellas: paquete para Commons

Estado al {FECHA}. Todo **sin subir**. Se regenera con `python commons/boletas_1916.py`. Usuario de Commons: `ItsAHardLife`. Procedimiento general: [`../../INSTRUCCIONES_GENERICAS.md`](../../INSTRUCCIONES_GENERICAS.md).

## Qué hay en `subir/`

Cada archivo con su `.txt` (wikitext de la página de Commons, para pegar en «Subir archivo» o en el campo de descripción).

| Archivo | Fuente |
|---|---|
""" + '\n'.join(filas) + f"""

## Licencia

Boletas impresas por las agrupaciones en 1916 (y 1919 el «P. D.»), sin autor conocido: `{{{{PD-AR-Anonymous}}}}` (obra anónima de una entidad, más de 50 años desde la publicación, ley 11.723 arts. 8 y 28) y `{{{{PD-US-expired}}}}` (publicada antes de 1931). Las cuatro de Santa Fe 1912 que ya están en Commons usan `{{{{PD-text}}}}`; acá no alcanza porque la de Concentración lleva un dibujo (la bandera) y la del PS el emblema del partido. Los logos son vectorizaciones de la tinta impresa, sin aporte creativo nuevo: misma licencia. La versión «en color» solo pasa el rayado a un color plano.

## Orden sugerido

1. Las tres boletas de San Juan (anverso y dorso de Concentración y de la UCR) y las de Jujuy y La Rioja.
2. Los tres logos.
3. Los mapas de `../subir/` (paquete 1916p).
4. Recién entonces, los cambios del artículo: [`ARTICULO_1916.md`](ARTICULO_1916.md).

Categorías que no existen en Commons y se sacaron del wikitext: {', '.join(faltan) or 'ninguna'}.

## Reservas

- El «P. D.» es de una boleta de 1919, posterior a la elección. Lo usa el atlas de 1916 para «PDP y aliados» por pedido del usuario; la descripción de Commons dice el año.
- Las boletas de La Rioja no dicen partido: se describen solo con el candidato.
- La boleta de Córdoba de 1917 (987-P-1916) y las de 1919 y 1926 no van en este paquete (no son de la elección de 1916).
"""
    (OUT / 'LEEME_SUBIDA.md').write_text(leeme, encoding='utf-8')
    print(len(B), 'boletas,', len(L), 'logos; categorías faltantes:', faltan)


def articulo():
    """Cambios propuestos al artículo de es.wikipedia (no se edita desde acá: lo hace el usuario)."""
    mapas = sorted(f.name for f in (ROOT / 'commons/1916p/subir').glob('*(solo mapa).svg'))
    res = [m for m in mapas if 'Resultados' in m][0]
    resto = [m for m in mapas if m != res]
    rot = lambda m: m.split(' - ', 1)[1].replace(' por departamento (solo mapa).svg', '').replace('Participacion', 'Participación').replace('Angel', 'Ángel').replace('Hipolito', 'Hipólito')
    bol = [b[1] for b in B]
    cap = {B[0][1]: 'Boleta del Partido Socialista en San Juan (electores y diputados), retirada en la mesa 5 de la Capital.',
           B[1][1]: 'Fragmento de boleta radical de San Juan, computado como voto en blanco.',
           B[3][1]: 'Boleta de la Concentración Cívica de San Juan, de la mesa 2 de Rivadavia.',
           B[4][1]: 'Su dorso: «voto por Partido Radical». La Junta la computó como voto en blanco.',
           B[5][1]: 'Boleta del Partido Provincial de Jujuy, aliado de la Concentración Conservadora.',
           B[6][1]: 'Boleta para diputado por La Rioja (Pelagio B. Luna).',
           B[7][1]: 'Boleta para diputado por La Rioja (José María Jaramillo).'}
    gal_bol = '\n'.join('%s|%s' % (b, cap[b]) for b in bol if b in cap)
    gal_map = '\n'.join('%s|%s' % (m, rot(m)) for m in resto)
    txt = f"""# Cambios propuestos al artículo «Elecciones presidenciales de Argentina de 1916»

Artículo: https://es.wikipedia.org/wiki/Elecciones_presidenciales_de_Argentina_de_1916 (texto leído el {FECHA}; copia local en `_local/w1916presi_actual.txt`). **Hacerlos después de subir** las boletas, los logos y los mapas: si un archivo no existe en Commons, el enlace sale en rojo. Los edita el usuario; desde el proyecto no se toca la Wikipedia.

**Atajo:** [`articulo_1916_corregido.wiki`](articulo_1916_corregido.wiki) es el artículo entero con los cinco cambios, armado sobre la revisión 176409558 (la vigente el {FECHA}). Si nadie editó el artículo desde entonces, se puede pegar entero; si no, aplicar a mano lo de [`articulo_1916.diff`](articulo_1916.diff). Se regenera con `python commons/boletas_1916.py`.

## 1. Logos en los cuadros de «Candidaturas»

**Unión Cívica Radical.** El cuadro usa el escudo, que es de 1931. En 1916 el emblema era la bandera bicolor (ya está en Commons). Reemplazar

```
[[Archivo:Escudo de la UCR.svg|90px|centro|link=Unión Cívica Radical]]
```
por
```
[[Archivo:Flag of Radical Civic Union.svg|90px|centro|link=Unión Cívica Radical]]
```

**Concentración Conservadora.** Hoy no tiene imagen. Agregar una fila arriba del título, justo después de la primera línea `|-` del cuadro:
```
| colspan="2" style="background:white;" |[[Archivo:Bandera de la Concentración Cívica de San Juan (boleta de 1916, en color).svg|80px|centro|link=Concentración Nacional]]
|-
```

**Partido Demócrata Progresista.** Reemplazar
```
[[Archivo:Escudo_del_PDP.svg|105px|link=Partido Demócrata Progresista]]
```
por
```
[[Archivo:Logo del Partido Demócrata de Córdoba (boleta de 1919).svg|90px|link=Partido Demócrata Progresista]]
```
Reserva: es el «P. D.» del Partido Demócrata de Córdoba, aliado de De la Torre, en una boleta de 1919. Si alguien lo objeta por ser posterior o de otro partido, volver al escudo del PDP.

Resumen de edición sugerido: «Emblemas de época: bandera radical bicolor (el escudo es de 1931) y emblemas tomados de boletas conservadas en los expedientes de la Cámara de Diputados».

## 2. Mapa de la ficha: reemplazarlo por el de departamentos

En la ficha, reemplazar
```
| mapa = File:1916 Argentine presidential election.png
| mapa_tamaño = 200px
| mapa_título = Mapa del resultado de la elección
```
por
```
| mapa = File:{res}
| mapa_tamaño = 250px
| mapa_título = Resultado por departamento: voto a las listas de electores. Gris: territorios nacionales y departamentos sin cifra; rayado: estimación.
```

El mapa por provincia que se saca no se pierde: pasa al comienzo de «Resultados por distrito», arriba de la tabla:
```
[[Archivo:1916 Argentine presidential election.png|miniaturadeimagen|Resultado por provincia.]]
```

Resumen de edición sugerido: «Mapa de la ficha por departamento (actas de las juntas escrutadoras y prensa de abril de 1916); el mapa por provincia pasa a Resultados por distrito».

## 3. Mapas por departamento de cada candidato

Nueva subsección al final de «Resultados», antes de `==Resultados del Colegio Electoral==`, con la versión con leyenda y los demás modos:

```
=== Resultados por departamento ===
[[Archivo:{res.replace('(solo mapa)', '(con leyenda)')}|miniaturadeimagen|centro|550px|Voto a las listas de electores por departamento (división departamental de 1914). Gris claro: territorios nacionales, que no votaban; gris oscuro: sin cifra de electores en las fuentes consultadas; rayado: estimación a partir de los partes de la prensa (San Luis) o solo el signo de la ventaja (Córdoba). Santiago del Estero se pinta con su total provincial. Fuentes: actas de las juntas escrutadoras en los expedientes de la Cámara de Diputados y despachos de ''La Prensa'', ''La Vanguardia'' y otros diarios de abril de 1916.]]
<gallery mode="packed" heights=220>
{gal_map}
</gallery>
```

Reserva: seis departamentos son estimaciones propias (rayados) y lo dicen las páginas de Commons. Si se objetan como fuente primaria o investigación original, el atlas se puede rehacer sin ellas (ver `../LEEME_SUBIDA.md`).

## 4. Boletas

En «Galería», después de la galería existente:

```
=== Boletas ===
Boletas agregadas a las actas de las juntas escrutadoras, conservadas en los expedientes de la [[Cámara de Diputados de la Nación Argentina|Cámara de Diputados]].
<gallery mode="packed" heights=200>
{gal_bol}
</gallery>
```

## 5. Corrección del resultado: el PDP no compitió por electores en la Capital

El acta de proclamación de la Junta Escrutadora de la Capital, del 15 de abril de 1916 (expediente [21-P-1916, pp. 6-7](https://apym.hcdn.gob.ar/uploads/expedientes/pdf/21-p-1916.pdf#page=6)), trae solo tres listas de electores: UCR (61.602 a 61.604), Partido Socialista (52.894 a 52.895) y Partido Socialista Argentino (760). Los 13.617 votos que la tabla le da al PDP en la Capital son los de Carlos Ibarguren en la lista de **diputados** de la misma acta. Lo confirma *La Nación* del 16 de abril de 1916, p. 11. La tabla también omite los 760 del Partido Socialista Argentino. Como los votantes de la Capital eran la suma de las listas (128.116 = 61.604 + 13.617 + 52.895), la tabla cerraba igual y nada avisaba del error.

| | Antes | Después |
|---|---:|---:|
| De la Torre (total) | 135.308 (18,76 %) | 121.691 (17,18 %) |
| Partido Demócrata Progresista | 115.604 (16,03 %) | 101.987 (14,40 %) |
| Partido Socialista Argentino | 347 (0,05 %) | 1.107 (0,16 %) |
| Yrigoyen | 47,25 % | 48,11 % |
| Rojas | 20,83 % | 21,21 % |
| Justo | 9,21 % | 9,37 % |
| UCR Disidente | 3,90 % | 3,97 % |
| Votos positivos | 721.215 | 708.358 |
| Votantes y participación | 747.471 (62,85 %) | 734.614 (61,77 %) |
| Capital: UCR / PS / otros | 48,08 / 41,29 / — % | 53,45 / 45,89 / 0,66 % |
| Capital: votantes | 128.116 (77,23 %) | 115.259 (69,48 %) |

Cambia en la ficha (`válidos`, `votantes`, `participación`, los porcentajes, `votos3`, `votos5`), en el texto de «Resultados» (62,85 % y 47,25 %), en la tabla nacional (con todos los porcentajes de las filas), en la fila de la Capital y en la fila «Total» de «Resultados por distrito». La nota que lo explica, con la referencia al acta, va en el total de De la Torre y en la celda de 760. Los electores no cambian: en la Capital el PDP salía tercero de todos modos. Los votantes de la Capital siguen el criterio de la tabla (suma de las listas, sin blancos).

Contexto, si se quiere agregar al texto del artículo: el PDP no presentó electores en la Capital porque, tercero, no iba a sacar ninguno con la lista incompleta. Indicó a sus votantes que votaran a los electores socialistas, con la esperanza de que el PS le ganara a la UCR los 30 electores de la mayoría y los votara a De la Torre en el colegio. El PS negó cualquier pacto en un manifiesto del 30 de marzo. Fuentes: *La Prensa*, 23-mar-1916 p. 11, 29-mar p. 12 y 31-mar p. 11. Detalle en `transcripciones/1916presi/capital_pdp_electores.md`.

Resumen de edición sugerido: «Capital: el PDP no presentó lista de electores; los 13.617 votos eran de Ibarguren (diputado). Se agregan los 760 del Partido Socialista Argentino. Fuente: acta de la Junta Escrutadora, expediente HCDN 21-P-1916».
"""
    (OUT / 'ARTICULO_1916.md').write_text(txt, encoding='utf-8')
    return res, gal_map, gal_bol


REF_ACTA = ('<ref name="acta21P">{{cita web |url=https://apym.hcdn.gob.ar/uploads/expedientes/pdf/21-p-1916.pdf '
            '|título=Acta de proclamación de Electores de Presidente y Vice presidente y Diputados por el Distrito Electoral de la Capital Federal '
            '|editorial=Junta Escrutadora del Distrito Electoral de la Capital; expediente 21-P-1916 de la Cámara de Diputados de la Nación '
            '|fecha=15 de abril de 1916 |fechaacceso=14 de diciembre de 2026}} (pp. 6-7)</ref>')
NOTA_CAP = ('{{refn|group=lower-alpha|name=capital pdp|En la Capital Federal el Partido Demócrata Progresista no presentó lista de '
            'electores de presidente: según el acta de proclamación, solo compitieron las listas de la UCR, del Partido Socialista y del '
            'Partido Socialista Argentino (760 votos). Los 13.617 votos que se le solían atribuir son los de Carlos Ibarguren, primer '
            'candidato a diputado de la lista demócrata progresista.' + REF_ACTA + '}}')
Q3 = "'" * 3   # negrita del wikitexto


def _sub(seg, cambios):
    for a, b in cambios:
        assert seg.count(a) == 1, (a, seg.count(a))
        seg = seg.replace(a, b)
    return seg


def _tramo(t, ini, fin, cambios):
    i = t.index(ini); j = t.index(fin, i)
    return t[:i] + _sub(t[i:j], cambios) + t[j:]


def articulo_corregido(res, gal_map, gal_bol):
    """Artículo completo con todos los cambios de ARTICULO_1916.md, sobre la revisión 176409558 (= w1916.txt)."""
    base = (ROOT / 'transcripciones/1916presi/w1916.txt').read_text(encoding='utf-8').replace('\r\n', '\n')
    t = base
    # 1. logos de los cuadros
    t = _sub(t, [('[[Archivo:Escudo de la UCR.svg|90px|centro|link=Unión Cívica Radical]]',
                  '[[Archivo:Flag of Radical Civic Union.svg|90px|centro|link=Unión Cívica Radical]]'),
                 ('[[Archivo:Escudo_del_PDP.svg|105px|link=Partido Demócrata Progresista]]',
                  '[[Archivo:Logo del Partido Demócrata de Córdoba (boleta de 1919).svg|90px|link=Partido Demócrata Progresista]]')])
    i = t.index('=== Concentración Conservadora ==='); j = t.index('|-\n', i) + 3
    t = t[:j] + ('| colspan="2" style="background:white;" |[[Archivo:Bandera de la Concentración Cívica de San Juan (boleta de 1916, en color).svg'
                 '|80px|centro|link=Concentración Nacional]]\n|-\n') + t[j:]
    # 2. mapa de la ficha
    t = _sub(t, [('| mapa = File:1916 Argentine presidential election.png\n| mapa_tamaño = 200px\n| mapa_título = Mapa del resultado de la elección',
                  f'| mapa = File:{res}\n| mapa_tamaño = 250px\n| mapa_título = Resultado por departamento: voto a las listas de electores. '
                  'Gris: territorios nacionales y departamentos sin cifra; rayado: estimación.'),
                 ('=== Resultados por distrito ===\n',
                  '=== Resultados por distrito ===\n[[Archivo:1916 Argentine presidential election.png|miniaturadeimagen|Resultado por provincia.]]\n')])
    # 5. corrección de Capital: ficha, texto, tabla nacional, fila de Capital y total
    t = _sub(t, [('| participación = 62.85', '| participación = 61.77'), ('| votantes = 747471', '| votantes = 734614'),
                 ('| válidos = 721215', '| válidos = 708358'), ('| porcentaje1 = 47.25', '| porcentaje1 = 48.11'),
                 ('| porcentaje2 = 20.83', '| porcentaje2 = 21.21'), ('| votos3 = 135308', '| votos3 = 121691'),
                 ('| porcentaje3 = 18.76', '| porcentaje3 = 17.18'), ('| porcentaje4 = 9.21', '| porcentaje4 = 9.37'),
                 ('| porcentaje5         = 3.95', '| porcentaje5         = 4.13'), ('| votos5              = 28463', '| votos5              = 29223'),
                 ('La participación fue del 62,85%', 'La participación fue del 61,77%'), ('con el 47,25% del voto popular', 'con el 48,11% del voto popular')])
    t = _tramo(t, '== Resultados ==', '=== Resultados por distrito ===', [
        ('| 47,25\n', '| 48,11\n'), ('| 13,33\n', '| 13,57\n'), ('| 2,24\n', '| 2,28\n'), ('| 1,93\n', '| 1,97\n'),
        ('| 1,34\n', '| 1,36\n'), ('| 1,27\n', '| 1,29\n'), ('| 0,73\n', '| 0,74\n'), ('| 20,83\n', '| 21,21\n'),
        ('| 115.604\n| 16,03\n', '| 101.987\n| 14,40\n'), ('| 1,51\n', '| 1,54\n'), ('| 1,22\n', '| 1,24\n'),
        ('| 135.308\n| 18,76\n', '| 121.691' + NOTA_CAP + '\n| 17,18\n'), ('| 9,21\n', '| 9,37\n'), ('| 3,90\n', '| 3,97\n'),
        ('| 347\n| 0,05\n', '| 1.107\n| 0,16\n'), ('| 721.215\n! style="text-align:right;"| 96,49', '| 708.358\n! style="text-align:right;"| 96,43'),
        ('| 3,51\n', '| 3,57\n'), ('| 747.471\n! style="text-align:right;"| 62,85', '| 734.614\n! style="text-align:right;"| 61,77')])
    t = _tramo(t, '| [[Capital Federal]]\n| 44', '|-bgcolor=', [
        (f'| {Q3}48,08{Q3}', f'| {Q3}53,45{Q3}'), ('| 13.617\n| 10,63\n', '| —\n| —\n'), ('| 41,29\n', '| 45,89\n'),
        ('| 14\n| —\n| —\n| —\n', '| 14\n| 760{{refn|group=lower-alpha|name=capital pdp}}\n| 0,66\n| —\n'),
        ('| 128.116\n| 77,23\n', '| 115.259\n| 69,48\n')])
    t = _tramo(t, '! Total\n! 300', '|}', [
        ('! 47,25', '! 48,11'), ('! 20,83', '! 21,21'), ('! 135.308\n! 18,76', '! 121.691\n! 17,18'), ('! 9,21', '! 9,37'),
        ('! 28.463\n! 3,95', '! 29.223\n! 4,13'), ('! 3,51', '! 3,57'), ('! 747.471\n! 62,85', '! 734.614\n! 61,77')])
    # 3. mapas por departamento
    t = _sub(t, [('==Resultados del Colegio Electoral==', '=== Resultados por departamento ===\n'
                  f'[[Archivo:{res.replace("(solo mapa)", "(con leyenda)")}|miniaturadeimagen|centro|550px|Voto a las listas de electores por '
                  'departamento (división departamental de 1914). Gris claro: territorios nacionales, que no votaban; gris oscuro: sin cifra de '
                  'electores en las fuentes consultadas; rayado: estimación a partir de los partes de la prensa (San Luis) o solo el signo de la '
                  "ventaja (Córdoba). Santiago del Estero se pinta con su total provincial. Fuentes: actas de las juntas escrutadoras en los "
                  "expedientes de la Cámara de Diputados y despachos de ''La Prensa'', ''La Vanguardia'' y otros diarios de abril de 1916.]]\n"
                  f'<gallery mode="packed" heights=220>\n{gal_map}\n</gallery>\n\n==Resultados del Colegio Electoral==')])
    # 4. galería de boletas
    i = t.index('== Galería =='); j = t.index('</gallery>\n', i) + len('</gallery>\n')
    t = t[:j] + ('\n=== Boletas ===\nBoletas agregadas a las actas de las juntas escrutadoras, conservadas en los expedientes de la '
                 '[[Cámara de Diputados de la Nación Argentina|Cámara de Diputados]].\n'
                 f'<gallery mode="packed" heights=200>\n{gal_bol}\n</gallery>\n') + t[j:]
    (OUT / 'articulo_1916_corregido.wiki').write_text(t, encoding='utf-8')
    import difflib
    d = difflib.unified_diff(base.splitlines(True), t.splitlines(True), 'rev. 176409558', 'propuesta')
    (OUT / 'articulo_1916.diff').write_text(''.join(d), encoding='utf-8')


LEG = ROOT / 'commons/1916'
LEG_BASE = LEG / 'w1916leg_173883957.txt'   # wikitexto de «Elecciones legislativas de Argentina de 1916», rev. 173883957 (10-jun-2026)


def articulo_legislativas(gal_bol):
    """Artículo de las legislativas de 1916 con logos, mapas por departamento y boletas (lo edita el usuario)."""
    base = LEG_BASE.read_text(encoding='utf-8').replace('\r\n', '\n')
    mapas = sorted(f.name for f in (LEG / 'subir').glob('*(solo mapa).svg'))
    res = [m for m in mapas if 'Resultados' in m][0]
    resto = [m for m in mapas if m != res]
    rot = lambda m: (m.split(' - ', 1)[1].replace(' por departamento (solo mapa).svg', '').replace('Participacion', 'Participación')
                     .replace('Concentracion', 'Concentración').replace('Comite', 'Comité'))
    gal_map = '\n'.join('%s|%s' % (m, rot(m)) for m in resto)
    t = _sub(base, [
        ('| imagen1 =File:Escudo de la UCR.svg', '| imagen1 =File:Flag of Radical Civic Union.svg'),
        ('| imagen2 = File:Lightblue flag waving.svg', '| imagen2 = File:Bandera de la Concentración Cívica de San Juan (boleta de 1916, en color).svg'),
        ('| imagen3 =File:Escudo_del_PDP.svg', '| imagen3 =File:Logo del Partido Demócrata de Córdoba (boleta de 1919).svg'),
        ('== Elecciones parciales ==',
         '== Resultados por departamento ==\n'
         f'[[Archivo:{res.replace("(solo mapa)", "(con leyenda)")}|miniaturadeimagen|centro|550px|Resultado por departamento (división departamental de 1914): '
         'lista del candidato más votado de cada partido. San Juan y Santiago del Estero se pintan con su total provincial, salvo el departamento Capital de San Juan; '
         "gris: territorios nacionales, que no votaban. Fuentes: Darío Cantón, ''Materiales para el estudio de la sociología política en la Argentina'' (1968); "
         'actas de las juntas escrutadoras en los expedientes de la Cámara de Diputados (La Rioja, 9-D-1916; Salta, 58-D-1916); '
         "''La Prensa'' y ''La Época'' de abril de 1916.]]\n"
         f'<gallery mode="packed" heights=220>\n{gal_map}\n</gallery>\n\n'
         '== Boletas ==\n'
         'Boletas agregadas a las actas de las juntas escrutadoras, conservadas en los expedientes de la '
         '[[Cámara de Diputados de la Nación Argentina|Cámara de Diputados]]. Las de San Juan y Jujuy llevan juntas las listas de electores de presidente y de diputados.\n'
         f'<gallery mode="packed" heights=200>\n{gal_bol}\n</gallery>\n\n'
         '== Elecciones parciales ==')])
    (LEG / 'articulo_legislativas_1916_corregido.wiki').write_text(t, encoding='utf-8')
    import difflib
    d = difflib.unified_diff(base.splitlines(True), t.splitlines(True), 'rev. 173883957', 'propuesta')
    (LEG / 'articulo_legislativas_1916.diff').write_text(''.join(d), encoding='utf-8')
    md = f"""# Cambios propuestos al artículo «Elecciones legislativas de Argentina de 1916»

Generado por `python commons/boletas_1916.py` el {FECHA}. Los edita el usuario; desde el proyecto no se toca la Wikipedia.

**Atajo:** [`articulo_legislativas_1916_corregido.wiki`](articulo_legislativas_1916_corregido.wiki) es el artículo entero con los cambios, armado sobre la revisión 173883957 (10 de junio de 2026), la vigente el {FECHA}. Si nadie lo editó después, se pega entero; si no, aplicar a mano lo de [`articulo_legislativas_1916.diff`](articulo_legislativas_1916.diff).

Antes de pegarlo, tienen que estar en Commons los logos y las boletas de `../1916p/boletas_y_logos/subir/` y los mapas de `subir/` (ver `../SUBIR_1916.md`).

## 1. Logos de la ficha

- UCR: `Escudo de la UCR.svg` (el escudo es de 1931) pasa a `Flag of Radical Civic Union.svg`, la bandera radical de la época, como en el artículo presidencial.
- Concentración Conservadora: `Lightblue flag waving.svg` pasa a la bandera de la boleta de Concentración Cívica de San Juan de 1916 (expediente HCDN 19-P-1916, p. 40), con las franjas en celeste.
- PDP: `Escudo del PDP.svg` pasa al «P. D.» de la boleta del Partido Demócrata de Córdoba de 1919 (167-OV-1919). Es tres años posterior a la elección: si alguien lo objeta, se puede volver al escudo.
- Partido Socialista: sin cambios.

## 2. Mapa de la ficha

No se toca: `Resultados por distrito.svg` muestra además los diputados electos por distrito. El mapa por departamento va en una sección nueva. Si se prefiere reemplazarlo (como en el artículo presidencial), cambiar `|mapa =` por `Archivo:{res}` y `|mapa_título =` por «Resultado por departamento».

## 3. Sección «Resultados por departamento»

Antes de «Elecciones parciales»: el mapa con leyenda de los resultados y una galería con los demás ({len(resto)} mapas).

## 4. Sección «Boletas»

Las mismas ocho boletas del artículo presidencial: las de San Juan y Jujuy llevan juntas las listas de electores y de diputados, y las dos de La Rioja son votos para diputado.

## Datos

La tabla del artículo no cambia. Lo nuevo del mapa confirma sus cifras: La Rioja, rehecha mesa por mesa con el acta del expediente 9-D-1916, suma Baigorrí 5.461 y Jaramillo 6.742, como la tabla (el cuadro de Cantón estaba incompleto). En la Capital, los 13.617 del PDP son de Ibarguren, diputado: están bien en este artículo (el error era del presidencial).

Resumen de edición sugerido: «Mapas por departamento, boletas de 1916 de los expedientes de la Cámara de Diputados y logos de época en la ficha».
"""
    (LEG / 'ARTICULO_LEGISLATIVAS_1916.md').write_text(md, encoding='utf-8')


if __name__ == '__main__':
    main()
    _a = articulo()
    articulo_corregido(*_a)
    articulo_legislativas(_a[2])
