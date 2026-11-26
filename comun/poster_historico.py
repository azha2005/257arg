"""Póster histórico con la plantilla de los atlas nacionales (estilo Wikipedia 1999), a escala provincial o de ciudad.

Generaliza mapas/mapa1827/poster_1827.py para los atlas del relevamiento 1809-1870 (pedido del usuario, 26-nov-2026:
«mapea todo esto en el estilo atlas, fijate atlas 1827»). Cada build arma sus unidades (geometría en lon/lat) y sus
modos en el formato de la plantilla, y llama a construir().

Formato de cada modo (igual que la plantilla):
    dict(id, tile, subtitle, note, units=[...una por unidad, en el orden de `unidades`...], national=dict(cands, slices,
         partp, metrics), prov={nombre: rec}, legend=dict(keys=[[color, rótulo]]) o dict(stops=[[color, rótulo]], bars=False,
         title=...), pie1, pie2, year (opcional: cambia la caja del año), side (opcional: panel de barras de la columna izquierda))
Cada unidad: dict(w=código, q=%, qtxt, lines=[[código, votos, %]], metrics=[[a, b]], note, sections=[dict(title, rows)])
o dict(fill=color) para los estados sin ganador (sin dato, sin elección, mesa viciada...).
"""
import html as _html
import json
import math
from pathlib import Path

import numpy as np
import shapely
from shapely.ops import unary_union

ROOT = Path(__file__).resolve().parents[1]
TPL = ROOT / '.claude/skills/mapa-electoral-wikipedia-1999/assets/template.html'

BEIGE = '#e6dcc3'          # sin dato (regla 8 del proyecto)
GRIS = '#ececec'           # fuera del recorte o sin correspondencia
GRIS2 = '#c9c9c9'          # sin elección
SHADE_K = [None, 1, .92, .84, .76, .68, .60]   # como 1827, 1874 y 1928: sin casi negro


def hex2(h):
    return [int(h[i:i + 2], 16) for i in (1, 3, 5)]


def rgb(c):
    return '#%02x%02x%02x' % tuple(max(0, min(255, round(v))) for v in c)


def shade(base, i, k=SHADE_K):
    c = hex2(base)
    return rgb([v + (255 - v) * .15 for v in c]) if i == 0 else rgb([v * k[i] for v in c])


def mix(base, t):
    """t=1 color pleno, t=0 blanco."""
    return rgb([255 + (v - 255) * t for v in hex2(base)])


def bin_of(q, bins):
    i = 0
    while i < len(bins) and q >= bins[i]:
        i += 1
    return i


def rampa(base, n=7, t0=.18, t1=1.0, oscuro=.62):
    """Rampa secuencial de un color: de casi blanco a algo más oscuro que la base (para coropletas)."""
    out = []
    for i in range(n):
        t = i / (n - 1)
        if t <= .7:
            out.append(mix(base, t0 + (t1 - t0) * t / .7))
        else:
            out.append(rgb([v * (1 - (1 - oscuro) * (t - .7) / .3) for v in hex2(base)]))
    return out


class Patrones:
    """Rayados SVG que se agregan a <defs> del mapa base (sirven también en los recuadros, que usan <use>)."""

    def __init__(self):
        self.defs = []
        self.ids = set()

    def rayado(self, pid, fondo, raya, ancho=6.0, grueso=None, ang=45):
        if pid not in self.ids:
            grueso = grueso or ancho / 2
            self.defs.append(f'<pattern id="{pid}" patternUnits="userSpaceOnUse" width="{ancho}" height="{ancho}" patternTransform="rotate({ang})">'
                             f'<rect width="{ancho}" height="{ancho}" fill="{fondo}"/><rect width="{grueso:.2f}" height="{ancho}" fill="{raya}"/></pattern>')
            self.ids.add(pid)
        return f'url(#{pid})'


def fmt(n):
    return f'{round(n):,}'.replace(',', '.')


def pct(x):
    return f'{x:.1f}'.replace('.', ',')


def sin_islotes(g, minimo=0.01, todos=False):
    """Quita los islotes y rendijas del SHP de 1869 (Delta, islas de Patagones al sur de Bahía Blanca): partes de menos de `minimo` grados²
    (unos 120 km²) que no sean la mayor de la unidad, y huecos de menos de eso. Con todos=True (contorno), quita todas las partes
    chicas. Sin esto, el contorno los dibujaba como garabatos."""
    from shapely.geometry import Polygon
    partes = [q for q in getattr(g, 'geoms', [g]) if q.geom_type == 'Polygon' and not q.is_empty]
    if not partes:
        return g
    mayor = max(partes, key=lambda q: q.area)
    keep = [Polygon(q.exterior, [h for h in q.interiors if Polygon(h).area >= minimo])
            for q in partes if q.area >= minimo or (q is mayor and not todos) or (todos and q is mayor)]
    return unary_union(keep).buffer(0) if keep else g


def construir(here, nombre, *, titulo_pagina, title, year, unidades, modos, cand, encuadre=None, area=(640, 132, 1100, 1490),
              contorno=None, etiquetas=(), recuadros=(), patrones=None, bins=None, bin_labels=None, shade_k=SHADE_K,
              labels=None, buscar='Buscar unidad…', todas='Todas las unidades', selector=None, lineas=(), slug=None, simpl=0.25,
              bandera=None):
    """Escribe <here>/<nombre>.html y dataset_<nombre>.json. Devuelve un resumen para el CONTROL.

    unidades: [dict(n, k, p, geom)] en lon/lat. encuadre: geometría o bbox (lon/lat) que llena `area` del póster.
    etiquetas: [(texto, lon, lat, tamaño, clase)] con clase 'sl' (mapa) o 'slc' (solo recuadros).
    recuadros: [dict(label, bbox=(x0, y0, x1, y1) lon/lat, f=[x, y, w, h], pad, show, sd, so, mk=True, lx)].
    selector: None o rótulo; con rótulo, las pestañas se reemplazan por un <select> de modos (series de varios años).
    lineas: [(clase, geom lon/lat, estilo css)] dibujadas sobre el mapa (ríos, fronteras).
    """
    esc = _html.escape
    pat = patrones or Patrones()
    geoms = [sin_islotes(u['geom']) for u in unidades]
    if encuadre is None:
        encuadre = unary_union(geoms)
    if not isinstance(encuadre, (tuple, list)):
        encuadre = encuadre.bounds
    bx0, by0, bx1, by1 = encuadre
    lat0 = (by0 + by1) / 2
    KX = math.cos(math.radians(lat0))
    ax, ay, aw, ah = area
    S = min(aw / ((bx1 - bx0) * KX), ah / (by1 - by0))
    X0 = ax + (aw - (bx1 - bx0) * KX * S) / 2
    Y0 = ay + (ah - (by1 - by0) * S) / 2

    def ll(lon, lat):
        return ((lon - bx0) * KX * S + X0, (by1 - lat) * S + Y0)

    def proj(a):
        a = np.asarray(a, float).copy()
        a[:, 0] = (a[:, 0] - bx0) * KX * S + X0
        a[:, 1] = (by1 - a[:, 1]) * S + Y0
        return a

    def f2(x):
        return ('%.2f' % x).rstrip('0').rstrip('.')

    def ring_d(c):
        pts = list(c.coords)
        return 'M' + 'L'.join('%s %s' % (f2(x), f2(y)) for x, y in pts[:-1]) + 'Z'

    def geom_d(gg):
        out = []
        for p in getattr(gg, 'geoms', [gg]):
            if p.geom_type == 'Polygon' and not p.is_empty:
                out.append(ring_d(p.exterior))
                out += [ring_d(h) for h in p.interiors]
        return ''.join(out)

    def line_d(gg):
        out = []
        for l in getattr(gg, 'geoms', [gg]):
            if l.geom_type == 'LineString' and len(l.coords) > 1:
                out.append('M' + 'L'.join('%s %s' % (f2(x), f2(y)) for x, y in l.coords))
            elif l.geom_type in ('Polygon', 'MultiPolygon'):
                out.append(line_d(l.boundary))
            elif l.geom_type == 'MultiLineString':
                out.append(line_d(l))
        return ''.join(out)

    G_raw = [shapely.transform(g, proj) for g in geoms]
    try:
        G = list(shapely.coverage_simplify(np.array(G_raw, dtype=object), simpl))
    except Exception:
        G = [x.simplify(simpl) for x in G_raw]

    for m in modos:
        assert len(m['units']) == len(unidades), (m['id'], len(m['units']), len(unidades))
        for u in m['units']:
            assert u.get('fill') or (u.get('w') in cand and u.get('q') is not None), (m['id'], u)

    body = ['<defs>' + ''.join(pat.defs) + '</defs>']
    for i, gg in enumerate(G):
        body.append('<path class="d" data-i="%d" d="%s"/>' % (i, geom_d(gg)))
    cont = sin_islotes(contorno if contorno is not None else unary_union(geoms), todos=True)
    body.append('<path class="out" d="%s"/>' % line_d(shapely.transform(cont, proj).simplify(simpl).boundary))
    for item in lineas:
        # (clase, geom, css[, modos]): con modos, la línea solo se ve en esos modos (fronteras que cambian año por año)
        cls, gg = item[0], item[1]
        modos_l = item[3] if len(item) > 3 else None
        attr = f' data-modos="{" ".join(modos_l)}"' if modos_l else ''
        if gg.geom_type in ('Polygon', 'MultiPolygon'):      # superficie (p. ej. lo que queda fuera de la frontera)
            d = geom_d(shapely.transform(gg, proj).simplify(simpl))
        else:
            d = line_d(shapely.transform(gg, proj).simplify(simpl))
        body.append(f'<path class="{cls}"{attr} d="{d}"/>')
    def window(b, aspect, pad=0.06):
        x0, y0, x1, y1 = b
        ww, hh = (x1 - x0) * (1 + 2 * pad), (y1 - y0) * (1 + 2 * pad)
        if ww / hh < aspect:
            ww = hh * aspect
        else:
            hh = ww / aspect
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        return [round(mx - ww / 2, 2), round(my - hh / 2, 2), round(ww, 2), round(hh, 2)]

    INSETS = []
    for j, R in enumerate(recuadros):
        x0, y0, x1, y1 = R['bbox']
        px0, py0 = ll(x0, y1)
        px1, py1 = ll(x1, y0)
        F = R['f']
        W = window((px0, py0, px1, py1), F[2] / F[3], R.get('pad', 0.04))
        if R.get('mk', True):
            body.append('<rect class="mk" x="%s" y="%s" width="%s" height="%s"/>' % tuple(f2(v) for v in W))
        I = dict(id=f'r{j}', label=R['label'], f=F, win=W, show=R.get('show', ['d', 'out', 'slc']), sd=R.get('sd', 1.6), so=R.get('so', 2.2))
        if R.get('lx'):
            I['lx'] = R['lx']
        if R.get('noclip'):
            I['noclip'] = True
        INSETS.append(I)

    # rótulos; los de clase 'slc' (solo en los recuadros) llevan el tamaño en px de pantalla del recuadro que los contiene
    for (txt, lon, lat, size, cls, *rec) in etiquetas:
        x, y = ll(lon, lat)
        if rec:                                  # sexto elemento: índice del recuadro que fija el tamaño
            size = size * INSETS[rec[0]]['win'][2] / INSETS[rec[0]]['f'][2]
        elif 'slc' in cls.split():
            for I in INSETS:
                wx, wy, ww, wh = I['win']
                if wx <= x <= wx + ww and wy <= y <= wy + wh:
                    size = size * ww / I['f'][2]
                    break
        for j, parte in enumerate(str(txt).split('\n')):
            body.append(f'<text class="{cls}{" n" if j else ""}" x="{f2(x)}" y="{f2(y + j * size * 1.05)}" font-size="{f2(size * (.85 if j else 1))}">{esc(parte)}</text>')

    # totales debajo de la torta (pedido del usuario, 26-nov-2026): si el modo no trae `piefoot`, se arma con las cifras de
    # national.cands (hasta tres filas; con más, una sola fila con la suma, rotulada `piefoot_total`). piefoot=False lo apaga.
    for m in modos:
        if m.get('piefoot') is False:
            m.pop('piefoot')
            continue
        if 'piefoot' in m:
            continue
        cs = [c for c in m['national']['cands'] if c.get('votes')]
        if not cs:
            continue
        if len(cs) <= 3:
            m['piefoot'] = [[cand[c['code']]['base'], (lambda n: n if len(n) <= 26 else n[:25] + '…')(cand[c['code']]['n']), fmt(c['votes'])] for c in cs]
        else:
            m['piefoot'] = [[None, m.get('piefoot_total', 'Total'), fmt(sum(c['votes'] for c in cs))]]
    ds = dict(slug=slug or nombre, locale='es-AR', country='Argentina', title=title, year=year,
              labels=dict(dict(pie1='', pie2='', provinces='', results='Resultados'), **(labels or {})),
              exterior=False, candidates=cand, sets={'1': dict(label=str(year))}, modes=modos, insets=INSETS,
              shade_k=shade_k, territories=[dict(n=u['n'], p=u.get('p', ''), k=u.get('k', 'departamento')) for u in unidades])
    if bins:
        ds['bins'] = bins
    if bin_labels:
        ds['bin_labels'] = bin_labels
    if selector:
        ds['tiles'] = False
    (here / f'dataset_{nombre}.json').write_text(json.dumps(ds, ensure_ascii=False), encoding='utf-8')

    tpl = TPL.read_text(encoding='utf8')

    def sub(old, new, count=1):
        nonlocal tpl
        assert tpl.count(old) == count, (old[:80], tpl.count(old))
        tpl = tpl.replace(old, new)

    extra_css = ''.join(f'\n.{c}{{{css}}}' for c, css in dict((it[0], it[2]) for it in lineas).items())
    sub('<title>Atlas electoral</title>', f'<title>{esc(titulo_pagina)}</title>')
    sub('style="--v-d:inline;--v-dc:inline;--v-pb:inline;--sd:1.5px;--sp:3px;--so:3.2px"',
        'style="--v-d:inline;--v-out:inline;--v-sl:inline;--v-mk:inline;--v-ln:inline;--sd:1.5px;--sp:3px;--so:2.6px"')
    sub('<image id="frontiers" href="{{FRONTIERS}}" x="570" y="100" width="840" height="1540"/>', '<g id="frontiers"></g>')
    sub('#frontiers,.pb,.out,.out2,.antf,.antg,.mal{pointer-events:none}',
        '#frontiers,.pb,.out,.out2,.antf,.antg,.mal,.sl,.slc,.mk,.ln{pointer-events:none}\n'
        '.sl,.slc{fill:#3a3a3a;text-anchor:middle;paint-order:stroke;stroke:#fff;stroke-linejoin:round}\n'
        '.sl{display:var(--v-sl,none);stroke-width:4px}.slc{display:var(--v-slc,none);stroke-width:calc(3px / var(--zc,1))}\n'
        '.sl.n,.slc.n{fill:#616161;font-weight:400}\n'
        '.ln{display:var(--v-ln,none);fill:none}\n'
        '.slp{display:var(--v-slp,none)}\n'
        '.mk{display:var(--v-mk,none);fill:none;stroke:#616261;stroke-width:1.4}' + extra_css)
    i0 = tpl.index('const INSETS=[')
    i1 = tpl.index('];', i0) + 2
    tpl = tpl[:i0] + 'const INSETS=DATA.insets||[];' + tpl[i1:]
    sub('<defs><clipPath id="mapclip"><path clip-rule="evenodd" d="M570 100h840v1540h-840z M570 300h80v185h-80z M570 545h79v159h-79z M1247 785h163v320h-163z M1247 1166h163v452h-163z M985 1200h200v320h-200z"/></clipPath></defs>',
        '<defs><clipPath id="mapclip"><path id="clippath" clip-rule="evenodd" d="M560 100h1360v1549h-1360z"/></clipPath></defs>')
    sub('function drawInsets(){', '''function clipHoles(){
  const R=[560,100,1920,1649];let d="M560 100h1360v1549h-1360z";
  for(const I of INSETS){if(I.noclip)continue;const [x,y,w,h]=I.f;const x0=Math.max(x,R[0]),y0=Math.max(y,R[1]),x1=Math.min(x+w,R[2]),y1=Math.min(y+h,R[3]);
    if(x1>x0&&y1>y0)d+=` M${x0} ${y0}h${x1-x0}v${y1-y0}h${x0-x1}z`;}
  $("#clippath").setAttribute("d",d);
}
function drawInsets(){
  clipHoles();''')
    sub('    if(I.sf)st+=`;--sf:${(I.sf/sc).toFixed(4)}px`;',
        '    if(I.sf)st+=`;--sf:${(I.sf/sc).toFixed(4)}px`;\n    if(I.so)st+=`;--so:${(I.so/sc).toFixed(4)}px`;\n    st+=`;--zc:${sc.toFixed(4)}`;')
    sub('function drawExterior(){\n  const g=$("#exterior");g.replaceChildren();',
        'function drawExterior(){\n  const g=$("#exterior");g.replaceChildren();\n  if(DATA.exterior===false){$("#malv").replaceChildren();return;}')
    # leyenda: claves de estados (solo las que aparecen en el mapa del modo)
    sub('''    y+=h+(idx+1<rows.length&&!LG&&wins[rows[idx+1].code]?5:7);
  });''', '''    y+=h+(idx+1<rows.length&&!LG&&wins[rows[idx+1].code]?5:7);
  });
  if(KEYS){
    y+=(rows.length?22:14);
    KEYS.keys.filter(([k,,siempre])=>siempre||USED(k)).forEach(([col,lab])=>{el("rect",{x:93,y:y-12,width:16,height:14,fill:col,stroke:"#616161","stroke-width":.8},g);el("text",{x:118,y:y,"font-size":15,fill:"#616161"},g,lab);y+=22;});
  }''')
    sub('''  const LG=MODES[MODE].legend;                                   // leyenda propia para mapas de color explícito (coropletas)''',
        '''  const LG0=MODES[MODE].legend;const LG=(LG0&&LG0.stops)?LG0:null;   // leyenda propia para mapas de color explícito (coropletas)
  const KEYS=LG0&&LG0.keys?LG0:null;
  const USED=c=>[...document.querySelectorAll('#B .d')].some(e=>(e.getAttribute("fill")||"").toLowerCase()===c.toLowerCase());
  drawSide(g);drawHemi(g);
  ''')
    sub('const rows=(LG&&LG.bars===false)?[]:N.cands;', 'const rows=(LG0&&LG0.bars===false)?[]:N.cands;')
    sub('el("text",{x:93,y:1266,"font-size":20,fill:"#616161"},g,(LG&&LG.title)||LAB.results);',
        'el("text",{x:93,y:1266,"font-size":20,fill:"#616161"},g,(LG0&&LG0.title)||LAB.results);')
    sub('const lg=C.logo||c.code;', 'const lg=C.logo!=null?C.logo:c.code;')
    sub('const C=CAND[c.code],hasRamp=!LG&&!!wins[c.code];', 'const C=CAND[c.code],hasRamp=!LG&&!!wins[c.code]&&!(LG0&&LG0.noramp);')
    sub('$("#pie1").textContent=LAB.pie1;$("#pie2").textContent=LAB.pie2;',
        'const _M=MODES[MODE];$("#pie1").textContent=_M.pie1!=null?_M.pie1:LAB.pie1;$("#pie2").textContent=_M.pie2!=null?_M.pie2:LAB.pie2;')
    sub('if(set.subtitle){sub.textContent=set.subtitle;', 'if(MODES[MODE].subtitle||set.subtitle){sub.textContent=MODES[MODE].subtitle||set.subtitle;')
    sub('const title=DATA.title||"",year=String(DATA.year||"");', 'const title=DATA.title||"",year=String(MODES[MODE].year||DATA.year||"");')
    sub('${r.q!=null?" · "+f2(r.q)+" %":""}', '${r.qtxt?" · "+esc(r.qtxt):r.q!=null?" · "+f2(r.q)+" %":""}')
    sub('<option value="">Todo el país</option>', f'<option value="">{esc(todas)}</option>')
    sub('placeholder="Buscar departamento…"', f'placeholder="{esc(buscar)}"')
    sub('  return out.slice(0,4);', '  return DATA.tiles===false?[]:out.slice(0,4);')
    # panel de barras en la columna izquierda (donde los atlas nacionales llevan el mini de provincias)
    sub('function drawLegend(N){', '''function drawSide(g){
  const SS=MODES[MODE].side;if(!SS)return;
  let y=(Array.isArray(SS)?SS[0]:SS).y||590;
  for(const S of (Array.isArray(SS)?SS:[SS])){
  el("text",{x:290,y,"font-size":22,fill:"#616261","text-anchor":"middle"},g,S.title);y+=(S.sub?22:30);
  if(S.sub){el("text",{x:290,y,"font-size":15,fill:"#8a8d90","text-anchor":"middle","font-style":"italic"},g,S.sub);y+=26;}
  const rh=S.rh||(S.rows.length>14?21:25);
  const bx=S.bx||300,bw=S.bw||((S.vx||520)-60-bx);
  S.rows.forEach(([c,lab,v,fr])=>{
    const fs=rh<23?14:15;
    el("rect",{x:60,y:y-11,width:12,height:12,fill:c},g);
    el("text",{x:80,y,"font-size":fs,fill:"#616161"},g,lab);
    if(fr!=null){el("rect",{x:bx,y:y-9,width:bw,height:8,fill:"#ececec"},g);el("rect",{x:bx,y:y-9,width:Math.max(1,bw*Math.min(1,fr)),height:8,fill:c},g);}
    el("text",{x:S.vx||520,y,"font-size":fs,fill:"#616161","text-anchor":"end"},g,v);
    y+=rh;});
  y+=18;}
}
function drawHemi(g){
  const H=MODES[MODE].hemi;if(!H)return;
  el("text",{x:290,y:H.ty||590,"font-size":24,fill:"#616261","text-anchor":"middle"},g,H.title);
  H.pts.forEach(([x,y,c,t])=>{const k=el("circle",{cx:x,cy:y,r:H.r||11,fill:c,stroke:"#fff","stroke-width":1.5},g);el("title",{},k,t);});
  const n=H.keys.length,half=Math.ceil(n/2);
  H.keys.forEach(([c,lab,v],i)=>{const col=n>4?(i<half?0:1):0,row=n>4?(i<half?i:i-half):i,x=60+col*250,y=(H.ky||880)+row*25;
    el("circle",{cx:x+7,cy:y-5,r:7,fill:c},g);el("text",{x:x+20,y,"font-size":16,fill:"#616161"},g,lab+" "+v);});
}
function drawLegend(N){''')
    # totales debajo de la torta (opcional por modo: piefoot = [[color, rótulo, valor]])
    sub('function drawPie(N){\n  const g=$("#pie");g.replaceChildren();',
        'function drawPie(N){\n  const g=$("#pie");g.replaceChildren();\n'
        '  const PF=MODES[MODE].piefoot;if(PF)PF.forEach(([c,lab,v],i)=>{const y=(MODES[MODE].piefoot_y||512)+i*22;'
        'if(c)el("rect",{x:52,y:y-12,width:13,height:13,fill:c},g);el("text",{x:72,y,"font-size":16,fill:"#616161"},g,lab);'
        'el("text",{x:322,y,"font-size":16,fill:"#616161","text-anchor":"end","font-weight":700},g,v);});')
    sub('function setMode(m){MODE=m;', 'function setMode(m){MODE=m;const _s=document.getElementById("c-modo");if(_s)_s.value=m;'
        'document.querySelectorAll("[data-modos]").forEach(e=>e.style.display=e.dataset.modos.split(" ").includes(m)?"":"none");')
    if bandera:
        # otra bandera en la caja del año (bandera = dict(png=ruta, titulo=texto)); al pasar el cursor por el título, el año se
        # aclara y se ve la bandera entera
        import base64
        b64 = base64.b64encode(Path(bandera['png']).read_bytes()).decode()
        sub('<rect x="1123" y="68" width="114" height="22" fill="#74acdf"/>\n  </g>',
            '<rect x="1123" y="68" width="114" height="22" fill="#74acdf"/>\n'
            f'    <image x="1123" y="28" width="114" height="62" preserveAspectRatio="xMidYMid slice" href="data:image/png;base64,{b64}"/>\n'
            f'    <title>{esc(bandera["titulo"])}</title>\n  </g>')
        sub('$("#yearbox").querySelectorAll("rect").forEach(r=>r.setAttribute("x",bx));',
            '$("#yearbox").querySelectorAll("rect,image").forEach(r=>r.setAttribute("x",bx));')
        sub('#frontiers,.pb,.out,.out2,.antf,.antg,.mal,.sl,.slc,.mk,.ln{pointer-events:none}',
            '#frontiers,.pb,.out,.out2,.antf,.antg,.mal,.sl,.slc,.mk,.ln{pointer-events:none}\n'
            '#year{transition:opacity .25s}#title:hover #year{opacity:.06}#year{pointer-events:none}')
    if selector:
        opciones = ''.join(f'<option value="{esc(m["id"])}">{esc(m.get("opcion") or m.get("tile") or m["id"])}</option>' for m in modos)
        sub('<span class="sp"></span>', f'<label class="grp">{esc(selector)} <select id="c-modo">{opciones}</select></label><span class="sp"></span>')
        sub('setMode(MODE);\n})();', 'setMode(MODE);\n$("#c-modo").addEventListener("change",e=>{setMode(e.target.value);history.replaceState(null,"","#m-"+e.target.value);});\n})();')
    tpl = tpl.replace('{{MAIN_S}}', '1').replace('{{MAIN_TX}}', '0').replace('{{MAIN_TY}}', '0')
    out = (tpl.replace('{{MAP}}', ''.join(body)).replace('{{PV}}', '')
           .replace('{{DATA}}', json.dumps(ds, ensure_ascii=False, separators=(',', ':'))).replace('{{MODE}}', modos[0]['id']))
    (here / f'{nombre}.html').write_text(out, encoding='utf8', newline='\n')
    ganan = {}
    for m in modos:
        c = {}
        for u in m['units']:
            k = u.get('w') or u.get('fill')
            c[k] = c.get(k, 0) + 1
        ganan[m['id']] = c
    return dict(html_kb=round(len(out.encode('utf8')) / 1024), escala=round(S, 1), unidades=len(unidades), estados=ganan)


# ----------------------------------------------------------------------------- hemiciclo (como el póster de 1827)
def asientos(n, filas=4, r0=70, r1=190):
    radios = [r0 + (r1 - r0) * i / (filas - 1) for i in range(filas)]
    tot = sum(radios)
    cuenta = [round(n * r / tot) for r in radios]
    cuenta[-1] += n - sum(cuenta)
    pts = []
    for r, c in zip(radios, cuenta):
        for j in range(c):
            a = math.pi * (1 - j / (c - 1)) if c > 1 else math.pi / 2
            pts.append((a, r))
    pts.sort(key=lambda t: (-t[0], t[1]))
    return [(210 + r * math.cos(a), 205 - r * math.sin(a)) for a, r in pts]


def hemiciclo(titulo, filas, orden, colores, rotulos, nfilas=4, k=1.12, r=11):
    """filas: [(categoría, rótulo del asiento)]. Devuelve el dict `hemi` de un modo (asientos ordenados por `orden`)."""
    filas = sorted(filas, key=lambda f: orden.index(f[0]))
    pts = asientos(len(filas), nfilas)
    out = [[round(48 + x * k, 1), round(612 + y * k, 1), colores[f[0]], f'{f[1]}: {rotulos[f[0]]}'] for (x, y), f in zip(pts, filas)]
    n = {}
    for f in filas:
        n[f[0]] = n.get(f[0], 0) + 1
    return dict(title=titulo, pts=out, r=r, keys=[[colores[c], rotulos[c], n[c]] for c in orden if c in n])


# ----------------------------------------------------------------------------- utilidades de datos
def national(codes_votes, metrics=None, partp=None, slices=None):
    """codes_votes: [(código, votos)] en el orden que se quiera (se ordena por votos)."""
    T = sum(v for _, v in codes_votes)
    cands = sorted([dict(code=c, votes=v, pct=round(100 * v / T, 2) if T else 0) for c, v in codes_votes], key=lambda c: -c['votes'])
    n = dict(cands=cands, slices=slices or [dict(code=c['code'], v=c['votes']) for c in cands], partp=partp)
    if metrics:
        n['metrics'] = metrics
    return n


def lineas(d, orden=None):
    """d: {código: votos} → [[código, votos, %]] por votos."""
    T = sum(v for v in d.values() if v)
    items = [(k, v) for k, v in d.items() if v is not None]
    items.sort(key=lambda kv: (orden.index(kv[0]) if orden and kv[0] in orden else 99, -kv[1]) if orden else -kv[1])
    return [[k, v, round(100 * v / T, 2) if T else 0] for k, v in items]


def coropleta(valor, cortes, colores):
    """Color del tramo de `valor` (cortes ascendentes, len(colores) == len(cortes) + 1)."""
    return colores[bin_of(valor, cortes)]
