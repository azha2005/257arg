"""Constructor del atlas interactivo de Capital Federal 1916 por circuito.

Uso:
  python mapas/mapa1916capcircuitos/preparar_datos.py
  python mapas/mapa1916capcircuitos/build_1916_cap_circuitos.py

Genera:
  mapas/mapa1916capcircuitos/atlas_1916_capital_circuitos.html
"""
import json
import os

AQUI = os.path.dirname(os.path.abspath(__file__))
DATASET_PATH = os.path.join(AQUI, "dataset_1916_cap_circuitos.json")
OUT_HTML = os.path.join(AQUI, "atlas_1916_capital_circuitos.html")

TEMPLATE = r"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Capital Federal 1916 por circuito · Diputados nacionales</title>
<meta name="description" content="Mapa electoral de la Capital Federal en las elecciones legislativas del 2 de abril de 1916 por circuito (198 unidades), cruzando La Vanguardia con el Boletín Oficial del 13 de marzo de 1916.">
<link href="https://fonts.googleapis.com/css2?family=Epilogue:wght@400;500;600;700&display=swap" rel="stylesheet">
<script>try{const t=localStorage.getItem("tema");if(t)document.documentElement.dataset.theme=t;}catch(e){}</script>
<style>
:root{
 color-scheme:light;
 --space-2xs:4px;--space-xs:8px;--space-sm:12px;--space-md:16px;--space-lg:24px;--space-xl:36px;--gutter:32px;
 --text-xs:.78rem;--text-sm:.86rem;--text-md:.96rem;--text-display:clamp(1.55rem,2.8vw,2.35rem);
 --ease-out:cubic-bezier(.16,1,.3,1);--dur-short:160ms;
 --color-paper:#fcfcfa;--color-paper-2:#f5f5f1;--color-paper-3:#ecece5;
 --color-ink:#181817;--color-ink-2:#353532;--color-muted:#5c5c56;
 --color-rule:#e2e2da;--color-accent:#0f766e;--color-accent-ink:#fcfcfa;
 --font-display:"Epilogue",ui-sans-serif,system-ui,sans-serif;--radius:10px;--radius-pill:999px;
 --beige:#e7dcc4;--tie:#b8b8b8;--borde:#ffffff;--borde-sec:#181817;
 --c-ucr:#e10019;--c-ps:#ff9900;--c-psa:#e65100;--c-pdp:#005c9e;
}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){color-scheme:dark;
 --color-paper:#141619;--color-paper-2:#1c1f24;--color-paper-3:#252930;
 --color-ink:#f2f2ee;--color-ink-2:#d5d5ce;--color-muted:#9ca0a8;
 --color-rule:#2f343d;--color-accent:#38bdf8;--color-accent-ink:#141619;
 --beige:#4a4335;--tie:#6e7075;--borde:#141619;--borde-sec:#f2f2ee;
}}
:root[data-theme="dark"]{color-scheme:dark;
 --color-paper:#141619;--color-paper-2:#1c1f24;--color-paper-3:#252930;
 --color-ink:#f2f2ee;--color-ink-2:#d5d5ce;--color-muted:#9ca0a8;
 --color-rule:#2f343d;--color-accent:#38bdf8;--color-accent-ink:#141619;
 --beige:#4a4335;--tie:#6e7075;--borde:#141619;--borde-sec:#f2f2ee;
}
*,*::before,*::after{box-sizing:border-box}
html,body{margin:0;background:var(--color-paper);color:var(--color-ink);font-family:var(--font-display);font-size:var(--text-md);line-height:1.48;-webkit-font-smoothing:antialiased;overflow-x:clip}
button,select,input{font:inherit}
:focus-visible{outline:2px solid var(--color-accent);outline-offset:2px}
.tope{position:sticky;top:0;z-index:300;background:var(--color-paper);border-bottom:1px solid var(--color-rule)}
.fila{display:flex;align-items:center;gap:6px 8px;flex-wrap:wrap;padding:10px var(--gutter)}
.marca{font-weight:700;letter-spacing:-.02em;white-space:nowrap;margin-right:6px;font-size:.95rem}
.pill{border:1px solid var(--color-rule);background:transparent;color:var(--color-ink);border-radius:var(--radius-pill);padding:5px 11px;font-size:var(--text-xs);font-weight:500;cursor:pointer;transition:background var(--dur-short) var(--ease-out),border-color var(--dur-short);white-space:nowrap}
.pill:hover{background:var(--color-paper-2)}
.pill.on{background:var(--color-ink);color:var(--color-paper);border-color:var(--color-ink)}
.pill.dot::before{content:"";display:inline-block;width:8px;height:8px;border-radius:50%;margin-right:5px;vertical-align:middle;background:var(--dcol,currentColor)}
.pill.on.dot::before{box-shadow:0 0 0 1px rgba(255,255,255,.55)}
.sep{width:1px;height:20px;background:var(--color-rule);margin:0 2px}
#buscar{border:1px solid var(--color-rule);background:var(--color-paper-2);color:var(--color-ink);border-radius:var(--radius-pill);padding:5px 11px;font-size:var(--text-xs);width:170px}
#buscar::placeholder{color:var(--color-muted)}
#tema{margin-left:auto}
.cab{padding:18px var(--gutter) 10px}
h1{margin:0;font-size:var(--text-display);font-weight:700;letter-spacing:-.035em;line-height:1.06}
h1 .y{color:var(--c-ucr)}
.sub{color:var(--color-muted);font-size:var(--text-sm);margin:6px 0 0;max-width:92ch}
main{display:grid;grid-template-columns:minmax(0,1fr) 410px;gap:var(--space-lg);padding:4px var(--gutter) var(--space-xl);align-items:start}
#mapaWrap{position:relative;border:1px solid var(--color-rule);border-radius:var(--radius);background:var(--color-paper-2);overflow:hidden;user-select:none}
#svg{width:100%;height:auto;display:block;max-height:76vh;cursor:grab;touch-action:none}
#svg.panning{cursor:grabbing}
.zoomBar{position:absolute;top:10px;right:10px;display:flex;flex-direction:column;gap:4px;z-index:20}
.zbtn{border:1px solid var(--color-rule);background:var(--color-paper);color:var(--color-ink);border-radius:8px;padding:5px 9px;font-size:var(--text-xs);font-weight:600;cursor:pointer;box-shadow:0 1px 4px rgba(0,0,0,.08)}
.zbtn:hover{background:var(--color-paper-3)}
.mapBadge{position:absolute;bottom:10px;left:12px;background:color-mix(in srgb,var(--color-paper) 90%,transparent);border:1px solid var(--color-rule);border-radius:8px;padding:4px 9px;font-size:11.5px;color:var(--color-muted);pointer-events:none;backdrop-filter:blur(4px)}
.u{stroke:var(--borde);stroke-width:.75;vector-effect:non-scaling-stroke;cursor:pointer;transition:opacity 120ms}
.u:hover{stroke:var(--color-ink);stroke-width:2.1}
.u.sel{stroke:var(--color-ink);stroke-width:2.6}
.u.dim{opacity:.25}
.secBorde{fill:none;stroke:var(--borde-sec);stroke-width:1.45;vector-effect:non-scaling-stroke;pointer-events:none;opacity:.68}
.barrioHalo{fill:none;stroke:var(--color-paper);stroke-width:2.8;vector-effect:non-scaling-stroke;pointer-events:none;opacity:.55;stroke-linecap:round;stroke-linejoin:round}
.barrioBorde{fill:none;stroke:#0284c7;stroke-width:1.45;stroke-dasharray:5 3;vector-effect:non-scaling-stroke;pointer-events:none;opacity:.95;stroke-linecap:round}
:root[data-theme="dark"] .barrioBorde{stroke:#38bdf8}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .barrioBorde{stroke:#38bdf8}}
.cont{fill:none;stroke:var(--borde-sec);stroke-width:1.8;vector-effect:non-scaling-stroke;pointer-events:none}
.secLbl{font:700 12px var(--font-display);fill:var(--color-ink);paint-order:stroke;stroke:var(--color-paper);stroke-width:3.5px;text-anchor:middle;dominant-baseline:middle;pointer-events:none;opacity:.85}
.barrioLbl{font:700 8.5px var(--font-display);fill:#0369a1;paint-order:stroke;stroke:var(--color-paper);stroke-width:3px;text-anchor:middle;dominant-baseline:middle;pointer-events:none;opacity:.95}
:root[data-theme="dark"] .barrioLbl{fill:#7dd3fc}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .barrioLbl{fill:#7dd3fc}}
.circLbl{font:600 6.5px var(--font-display);fill:var(--color-ink);paint-order:stroke;stroke:var(--color-paper);stroke-width:2px;text-anchor:middle;dominant-baseline:middle;pointer-events:none;opacity:.88}
.oculto{display:none}
aside{font-size:var(--text-sm);line-height:1.45;min-width:0}
aside h2{font-size:var(--text-xs);text-transform:uppercase;letter-spacing:.05em;color:var(--color-muted);margin:16px 0 8px;font-weight:700;padding-top:12px;border-top:1px solid var(--color-rule)}
aside h2:first-child{margin-top:0;padding-top:0;border-top:none}
.met{display:flex;gap:4px 14px;flex-wrap:wrap;color:var(--color-muted);font-variant-numeric:tabular-nums;margin-bottom:8px;font-size:var(--text-xs)}.met b{color:var(--color-ink);font-weight:700}
.bar{display:grid;grid-template-columns:13px minmax(0,1fr) auto;gap:7px;align-items:center;margin:4px 0}
.sw{width:13px;height:13px;border-radius:3px;flex:none}
.bar .t{overflow:hidden;text-overflow:ellipsis;white-space:nowrap;font-weight:500}
.bar .v{font-variant-numeric:tabular-nums;color:var(--color-muted);font-size:var(--text-xs)}.bar .v b{color:var(--color-ink)}
.track{grid-column:2/4;height:4px;background:var(--color-rule);border-radius:2px;margin:0 0 3px}.track i{display:block;height:4px;border-radius:2px}
.ramp{display:flex;gap:2px;margin:6px 0 2px}.ramp span{flex:1;height:13px;border-radius:2px}
.rl{display:flex;justify-content:space-between;color:var(--color-muted);font-size:11px;font-variant-numeric:tabular-nums}
.key{display:flex;align-items:center;gap:7px;margin:4px 0;color:var(--color-muted);font-size:var(--text-xs)}
#ficha{border:1px solid var(--color-rule);border-radius:var(--radius);padding:12px 14px;background:var(--color-paper-2)}
.ftit{font-weight:700;font-size:1rem;letter-spacing:-.015em;margin:0 0 2px;display:flex;justify-content:space-between;align-items:baseline;gap:8px}
.fsub{color:var(--color-muted);font-size:var(--text-xs);margin:0 0 8px}
#ficha table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums;font-size:var(--text-xs);margin:6px 0}
#ficha th{text-align:left;color:var(--color-muted);font-weight:600;border-bottom:1px solid var(--color-rule);padding:3px 0}
#ficha th+th,#ficha td+td{text-align:right;padding-left:6px}
#ficha td{padding:3px 0;border-bottom:1px solid color-mix(in srgb,var(--color-rule) 55%,transparent)}
#ficha tr.w td{font-weight:700}
#ficha tr.subrow td{color:var(--color-muted);font-size:.74rem;padding-left:14px}
.fdirs{margin:8px 0 0;padding:7px 9px;background:var(--color-paper);border:1px solid var(--color-rule);border-radius:7px;font-size:.75rem;color:var(--color-muted)}
.fdirs b{color:var(--color-ink)}
.fnota{margin:6px 0 0;font-size:.74rem;color:var(--color-muted);line-height:1.4}
.badge{display:inline-block;padding:1px 6px;border-radius:999px;font-size:10.5px;font-weight:700;color:#fff}
.pie{border-top:1px solid var(--color-rule);padding:18px var(--gutter) 30px;color:var(--color-muted);font-size:var(--text-xs);max-width:110ch}
.pie p{margin:0 0 6px}
.topbox{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:8px}
.tcard{border:1px solid var(--color-rule);border-radius:8px;padding:7px 9px;background:var(--color-paper-2);font-size:11.5px}
.tcard b{display:block;font-size:12px;margin-bottom:2px;color:var(--color-ink)}
.tcard span{color:var(--color-muted);font-variant-numeric:tabular-nums}
@media (max-width:66rem){:root{--gutter:16px}main{grid-template-columns:minmax(0,1fr)}#tema{margin-left:0}}
body.bare .tope,body.bare .pie,body.bare .zoomBar,body.bare .mapBadge{display:none!important}
body.bare{background:#ffffff!important;color:#181817!important}
body.bare #mapaWrap{border:none;background:transparent}
</style>
</head>
<body>
<header class="tope">
 <div class="fila" id="barraModos">
  <span class="marca">Capital Federal 1916</span>
  <button class="pill on" data-m="gan">Ganó</button>
  <button class="pill" data-m="margen">UCR vs. PS</button>
  <button class="pill dot" style="--dcol:#e10019" data-m="ucr">UCR</button>
  <button class="pill dot" style="--dcol:#ff9900" data-m="ps">PS</button>
  <button class="pill dot" style="--dcol:#e65100" data-m="psa">Palacios (PSA)</button>
  <button class="pill dot" style="--dcol:#005c9e" data-m="pdp">PDP</button>
  <button class="pill" data-m="borra_ucr">Borratina UCR</button>
  <button class="pill" data-m="borra_ps">Borratina PS</button>
  <button class="pill" data-m="corte_pal">Corte Palacios</button>
  <button class="pill" data-m="padron">Densidad padrón</button>
  <span class="sep"></span>
  <button class="pill on" id="tSec" aria-pressed="true">Secciones 1–20</button>
  <button class="pill" id="tBarrios" aria-pressed="false">Barrios actuales</button>
  <button class="pill" id="tCirc" aria-pressed="false">N.º circuito</button>
  <input id="buscar" type="search" placeholder="Buscar circuito, barrio, calle..." aria-label="Buscar circuito, barrio o calle">
  <button class="pill" id="tema">Modo oscuro</button>
 </div>
</header>

<div class="cab">
 <h1>Capital Federal, <span class="y">1916</span> · Diputados nacionales por circuito</h1>
 <p class="sub" id="hSub">Elecciones del 2 de abril de 1916 · 198 circuitos (209 polígonos históricos), 826 mesas · <i>La Vanguardia</i> + Boletín Oficial (13-mar-1916).</p>
</div>

<main>
 <div id="mapaWrap">
  <svg id="svg" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Mapa electoral de Capital Federal 1916 por circuito"></svg>
  <div class="zoomBar">
   <button class="zbtn" id="zIn" title="Acercar">+</button>
   <button class="zbtn" id="zOut" title="Alejar">−</button>
   <button class="zbtn" id="zCentro" title="Enfocar Casco Histórico y Balvanera">Centro</button>
   <button class="zbtn" id="zBoca" title="Enfocar La Boca, Barracas y Parque Patricios">Sur</button>
   <button class="zbtn" id="zReset" title="Ver toda la ciudad">Todo</button>
  </div>
  <div class="mapBadge" id="mapBadge">Rueda o botones para zoom · clic para fijar un circuito</div>
 </div>

 <aside>
  <h2>Ciudad · Acta oficial (21-P-1916)</h2>
  <div class="met" id="metCiudad"></div>
  <div id="resCiudad"></div>

  <h2>Referencias · <span id="leyTit" style="text-transform:none;letter-spacing:0;color:var(--color-ink)"></span></h2>
  <div id="ley"></div>

  <h2>Circuito seleccionado</h2>
  <div id="ficha"><span class="fnota">Pasá el cursor o hacé clic sobre cualquier circuito del mapa para ver sus mesas, direcciones del Boletín Oficial y votos por candidato.</span></div>

  <h2>Extremos del modo</h2>
  <div class="topbox" id="topbox"></div>

  <h2>Fuentes y auditoría</h2>
  <div class="fnota" id="notas"></div>
 </aside>
</main>

<footer class="pie">
 <p><b>Votos por circuito:</b> transcripción visual auditada sobre los ejemplares originales de <i>La Vanguardia</i> (6 al 14 de abril de 1916, pp. 45, 53, 62, 69, 77, 84, 92, 97 y 103). Cierre contra el acta de proclamación de la Junta Escrutadora (exp. 21-P-1916, pp. 7-8): Gallo 58.954 vs. 58.983 (−29), Justo 42.716 vs. 42.726 (−10), Penelón 37.796 vs. 37.776 (+20), Bonifacio 49.249 vs. 49.143 (+106). No se imputa ninguna cifra faltante: el PDP aparece por circuito solo en las secciones 1.ª a 6.ª (49 circuitos), Palacios en 14 secciones (137 circuitos) y Mantecón / Otros amarillos en 11 secciones (102 circuitos).</p>
 <p><b>Padrón y geometría:</b> Boletín Oficial de la República Argentina N.º 6645 (13 de marzo de 1916, decreto del 28 de febrero, pp. 245-249; 209 circuitos/radios, 826 mesas, 165.299 inscriptos frente a 165.933 en Cantón-Jorrat al 2 de abril), validado por geocodificación contra la cartografía histórica de los 209 circuitos porteños (<code>caba_circuitos.shp</code>, EPSG:22193). Se disuelven únicamente las unidades que <i>La Vanguardia</i> imprimió agrupadas: los 5 barrios de la 1.ª (13 polígonos → 5), el circuito 39 unido al 38 (por decreto votaba en su 3.ª mesa) y los tres subcircuitos del 128 (Sud, Norte y Oeste).</p>
</footer>

<script>
const D = /*__DATA__*/null;
const $=id=>document.getElementById(id);
const NS="http://www.w3.org/2000/svg";
const fmt=x=>x==null?"–":Math.round(x).toLocaleString("es-AR");
const pc=(x,d=1)=>x==null||!isFinite(x)?"–":(x*100).toLocaleString("es-AR",{minimumFractionDigits:d,maximumFractionDigits:d})+" %";

const COL={UCR:"#e10019",PS:"#ff9900",PSA:"#e65100",PDP:"#005c9e"};
const RAMP_UCR=["#f8cfd3","#f2a3ab","#eb737f","#e44353","#e10019","#b40014","#7d000e"];
const RAMP_PS =["#ffebc2","#ffd585","#ffbf47","#ffaa0f","#ee8800","#c46c00","#8c4900"];
const RAMP_PSA=["#f9d8c6","#f2b18d","#ea8a54","#e6631c","#c84600","#9a3500","#6b2300"];
const RAMP_PDP=["#cde2f2","#9cc3e3","#6aa4d4","#3882c0","#005c9e","#004476","#002d50"];
const RAMP_DIV=["#c46c00","#ee8800","#ffbf47","#ece7dc","#eb737f","#e10019","#990011"]; // PS -> neutro -> UCR
const RAMP_BOR_UCR=["#f3e2f0","#e0b7d9","#cb88bf","#b258a3","#8f2f80","#6a1d5e","#450f3d"];
const RAMP_BOR_PS =["#f6ead0","#ebd19c","#ddb568","#cc9538","#ab7419","#7f530e","#543506"];
const RAMP_CORTE  =["#d2ece9","#9ed7d1","#68bfb7","#32a399","#0f8178","#085d56","#043c37"];
const RAMP_DENS   =["#e5ebf0","#c6d4e0","#9db5c9","#7093b0","#456f94","#254b6e","#122b45"];

const MODOS={
  gan:{
    nom:"Ganador por circuito (UCR vs. PS)",
    sub:"198/198 circuitos · UCR (Gallo) gana 165 circuitos y el PS (Justo) gana 33. Tono según participación bipartidaria del ganador.",
    val:u=>Math.max(u.gallo,u.justo)/(u.gallo+u.justo),
    fmtv:u=>(u.gallo>=u.justo?"UCR ":"PS ")+pc(Math.max(u.gallo,u.justo)/(u.gallo+u.justo)),
    color:u=>{
      const share=Math.max(u.gallo,u.justo)/(u.gallo+u.justo);
      const cuts=[.54,.58,.62,.66,.70,.74];
      const k=bin(share,cuts);
      return u.gallo>=u.justo?RAMP_UCR[k]:RAMP_PS[k];
    },
    tipo:"gan"
  },
  margen:{
    nom:"Duelo UCR vs. PS (% bipartidario)",
    sub:"198/198 circuitos · Gallo / (Gallo + Justo). Escala divergente del socialismo (naranja) al radicalismo (rojo).",
    val:u=>u.gallo/(u.gallo+u.justo),
    fmtv:u=>pc(u.gallo/(u.gallo+u.justo))+" UCR",
    cuts:[.38,.44,.48,.52,.58,.66],
    ramp:RAMP_DIV,
    labels:["<38%","44%","48%","52%","58%",">66% UCR"]
  },
  ucr:{
    nom:"UCR · Vicente C. Gallo (% sobre padrón)",
    sub:"198/198 circuitos · Votos a Gallo sobre inscriptos del Boletín Oficial (13-mar-1916). Ciudad: 35,7 % del padrón.",
    val:u=>u.gallo/u.inscr,
    fmtv:u=>pc(u.gallo/u.inscr),
    cuts:[.26,.30,.34,.38,.42,.46],
    ramp:RAMP_UCR,
    labels:["<26%","30%","34%","38%","42%",">46%"]
  },
  ps:{
    nom:"Partido Socialista · Juan B. Justo (% sobre padrón)",
    sub:"198/198 circuitos · Votos a Justo sobre inscriptos del Boletín Oficial (13-mar-1916). Ciudad: 25,8 % del padrón.",
    val:u=>u.justo/u.inscr,
    fmtv:u=>pc(u.justo/u.inscr),
    cuts:[.16,.20,.24,.28,.32,.38],
    ramp:RAMP_PS,
    labels:["<16%","20%","24%","28%","32%",">38%"]
  },
  psa:{
    nom:"Alfredo L. Palacios · PSA (% sobre padrón)",
    sub:"137/198 circuitos (14 secciones) · Sin desglose por circuito en La Vanguardia para secs. 10, 11, 14, 15, 16 y 18 (en beige).",
    val:u=>u.palacios!=null?u.palacios/u.inscr:null,
    fmtv:u=>u.palacios!=null?pc(u.palacios/u.inscr):"Sin desglose",
    cuts:[.13,.16,.19,.22,.25,.29],
    ramp:RAMP_PSA,
    labels:["<13%","16%","19%","22%","25%",">29%"]
  },
  pdp:{
    nom:"Demócrata Progresista · Carlos Ibarguren (% padrón)",
    sub:"49/198 circuitos (secciones 1.ª a 6.ª) · La Vanguardia dejó de publicar el PDP por circuito desde la sección 7.ª (en beige).",
    val:u=>u.pdp!=null?u.pdp/u.inscr:null,
    fmtv:u=>u.pdp!=null?pc(u.pdp/u.inscr):"Sin desglose",
    cuts:[.02,.04,.06,.08,.10,.12],
    ramp:RAMP_PDP,
    labels:["<2%","4%","6%","8%","10%",">12%"]
  },
  borra_ucr:{
    nom:"Borratina radical (Gallo → Bonifacio)",
    sub:"198/198 circuitos · Porcentaje de votantes de Gallo que tacharon al 8.º candidato radical (Benjamín Bonifacio). Ciudad: 16,7 %.",
    val:u=>(u.gallo-u.bonifacio)/u.gallo,
    fmtv:u=>pc((u.gallo-u.bonifacio)/u.gallo),
    cuts:[.08,.11,.14,.17,.20,.24],
    ramp:RAMP_BOR_UCR,
    labels:["<8%","11%","14%","17%","20%",">24%"]
  },
  borra_ps:{
    nom:"Borratina socialista (Justo → Penelón)",
    sub:"198/198 circuitos · Porcentaje de votantes de Justo que tacharon al 8.º candidato socialista (José F. Penelón). Ciudad: 11,6 %.",
    val:u=>(u.justo-u.penelon)/u.justo,
    fmtv:u=>pc((u.justo-u.penelon)/u.justo),
    cuts:[.05,.08,.11,.14,.18,.22],
    ramp:RAMP_BOR_PS,
    labels:["<5%","8%","11%","14%","18%",">22%"]
  },
  corte_pal:{
    nom:"Corte pro-Palacios (Palacios vs. lista PSA)",
    sub:"102/198 circuitos (11 secciones) · Proporción de votos a Palacios por encima de Mantecón / Otros amarillos. Ciudad: 71,5 %.",
    val:u=>(u.palacios&&u.otros_am!=null)?(u.palacios-u.otros_am)/u.palacios:null,
    fmtv:u=>(u.palacios&&u.otros_am!=null)?pc((u.palacios-u.otros_am)/u.palacios):"Sin desglose",
    cuts:[.50,.60,.68,.74,.80,.86],
    ramp:RAMP_CORTE,
    labels:["<50%","60%","68%","74%","80%",">86%"]
  },
  padron:{
    nom:"Densidad del padrón 1916 (inscriptos / km²)",
    sub:"198/198 circuitos · Inscriptos del Boletín Oficial (13-mar-1916) sobre superficie de cada circuito. Total: 165.299 varones.",
    val:u=>u.inscr/u.area_km2,
    fmtv:u=>fmt(u.inscr/u.area_km2)+" /km²",
    cuts:[200,600,1200,2000,3000,4000],
    ramp:RAMP_DENS,
    labels:["<200","600","1,2k","2k","3k",">4k /km²"]
  }
};

function bin(v,cuts){let k=0;while(k<cuts.length&&v>=cuts[k])k++;return k}
function el(tag,attrs,parent){const n=document.createElementNS(NS,tag);for(const[k,v]of Object.entries(attrs||{}))n.setAttribute(k,v);if(parent)parent.appendChild(n);return n}

let st={m:"gan",sec:true,barrios:false,circ:false,sel:null,q:""};
let vb={x:0,y:0,w:D.W,h:D.H};
const FULL={x:0,y:0,w:D.W,h:D.H};

// Hash params (#m=ucr, #b=1, #bare-white-m-gan, etc.)
try{
  const h=location.hash.slice(1);
  if(h.startsWith("bare-")){
    document.body.classList.add("bare");
    const mm=h.match(/-m-([a-z_]+)$/);
    if(mm&&MODOS[mm[1]])st.m=mm[1];
  } else if(h){
    const p=new URLSearchParams(h);
    if(p.get("m")&&MODOS[p.get("m")])st.m=p.get("m");
    if(p.get("c"))st.sel=p.get("c");
    if(p.get("b")==="1")st.barrios=true;
    if(p.get("s")==="0")st.sec=false;
    if(p.get("z"))st.z=p.get("z");
  }
}catch(e){}

const svg=$("svg");
svg.setAttribute("viewBox",`0 0 ${D.W} ${D.H}`);
const gPolys=el("g",{id:"gPolys"},svg);
const gSecs=el("g",{id:"gSecs"},svg);
const gBarrios=el("g",{id:"gBarrios",class:st.barrios?"":"oculto"},svg);
const gCont=el("g",{id:"gCont"},svg);
const gSecLbl=el("g",{id:"gSecLbl"},svg);
const gBarrioLbl=el("g",{id:"gBarrioLbl",class:st.barrios?"":"oculto"},svg);
const gCircLbl=el("g",{id:"gCircLbl",class:"oculto"},svg);

const uMap=new Map();
const pEls=new Map();

D.units.forEach(u=>{
  uMap.set(u.id,u);
  const p=el("path",{d:u.d,class:"u","data-id":u.id},gPolys);
  p.addEventListener("mouseenter",()=>{if(!st.sel)renderFicha(u)});
  p.addEventListener("click",ev=>{
    ev.stopPropagation();
    st.sel=(st.sel===u.id)?null:u.id;
    syncSel();
    if(st.sel)renderFicha(u);
  });
  pEls.set(u.id,p);
  const lbl=u.sec===1?u.cid.split(" ")[0].slice(0,5):u.cid;
  const t=el("text",{x:u.cx,y:u.cy,class:"circLbl"},gCircLbl);
  t.textContent=lbl;
});
svg.addEventListener("click",()=>{if(st.sel){st.sel=null;syncSel()}});

Object.entries(D.secciones).forEach(([s,o])=>{
  el("path",{d:o.d,class:"secBorde"},gSecs);
  const t=el("text",{x:o.cx,y:o.cy,class:"secLbl"},gSecLbl);
  t.textContent=s+"ª";
});
if(D.barrios_bordes){
  el("path",{d:D.barrios_bordes,class:"barrioHalo"},gBarrios);
  el("path",{d:D.barrios_bordes,class:"barrioBorde"},gBarrios);
}
(D.barrios||[]).forEach(b=>{
  const t=el("text",{x:b.cx,y:b.cy,class:"barrioLbl"},gBarrioLbl);
  t.textContent=b.nom;
});
el("path",{d:D.contorno,class:"cont"},gCont);
if(!st.sec){gSecs.classList.add("oculto");gSecLbl.classList.add("oculto");$("tSec").classList.remove("on");$("tSec").setAttribute("aria-pressed","false");}
if(st.barrios){$("tBarrios").classList.add("on");$("tBarrios").setAttribute("aria-pressed","true");}

// Panel ciudad (Acta oficial 21-P-1916 + Canton)
(()=>{
  const a=D.acta_21p, sc=D.sumas_ciudad;
  $("metCiudad").innerHTML=`
    <span>Inscriptos BO <b>${fmt(sc.inscr_bora)}</b></span>
    <span>Cantón <b>${fmt(sc.inscr_canton)}</b></span>
    <span>Votantes <b>${fmt(sc.vot_canton)}</b> (${pc(sc.vot_canton/sc.inscr_canton)})</span>
    <span>Mesas <b>${a.urnas}</b></span>`;
  const rows=[
    {nom:"Unión Cívica Radical (Gallo)",v:a.gallo,col:COL.UCR,extra:`165 circs. · Bonifacio ${fmt(a.bonifacio)}`},
    {nom:"Partido Socialista (Justo)",v:a.justo,col:COL.PS,extra:`33 circs. · Penelón ${fmt(a.penelon)}`},
    {nom:"Socialista Argentino (Palacios)",v:a.palacios,col:COL.PSA,extra:`Mantecón ${fmt(a.mantecon)}`},
    {nom:"Demócrata Progresista (Ibarguren)",v:a.ibarguren,col:COL.PDP,extra:`Virasoro ${fmt(a.virasoro)}`},
  ];
  const mx=a.gallo;
  $("resCiudad").innerHTML=rows.map(r=>`
    <div class="bar">
      <span class="sw" style="background:${r.col}"></span>
      <span class="t" title="${r.extra}">${r.nom}</span>
      <span class="v"><b>${fmt(r.v)}</b> · ${pc(r.v/sc.inscr_canton)} pad.</span>
      <span class="track"><i style="width:${(r.v/mx*100).toFixed(1)}%;background:${r.col}"></i></span>
    </div>`).join("");
  $("notas").innerHTML=`
    Suma de los 198 circuitos de <i>La Vanguardia</i> vs. Acta oficial <code>21-P-1916</code>:
    <b>Gallo</b> ${fmt(sc.gallo_lv_sum)} vs. ${fmt(a.gallo)} (${sc.gallo_lv_sum-a.gallo});
    <b>Justo</b> ${fmt(sc.justo_lv_sum)} vs. ${fmt(a.justo)} (${sc.justo_lv_sum-a.justo}).
    Los porcentajes por fuerza usan como denominador los <b>inscriptos del BO (13-mar-1916)</b> porque el diario no publicó el PDP por circuito desde la 7.ª sección ni el total de votantes por circuito.`;
})();

function colorDe(u,m){
  const cfg=MODOS[m];
  if(cfg.color)return cfg.color(u);
  const v=cfg.val(u);
  if(v==null||!isFinite(v))return "var(--beige)";
  return cfg.ramp[bin(v,cfg.cuts)];
}

function renderMapa(){
  const cfg=MODOS[st.m];
  $("hSub").textContent=cfg.sub;
  $("leyTit").textContent=cfg.nom;
  document.querySelectorAll("#barraModos [data-m]").forEach(b=>b.classList.toggle("on",b.dataset.m===st.m));
  D.units.forEach(u=>{
    const p=pEls.get(u.id);
    p.style.fill=colorDe(u,st.m);
  });
  // Leyenda
  if(cfg.tipo==="gan"){
    $("ley").innerHTML=`
      <div class="key"><span class="sw" style="background:${COL.UCR}"></span><b>Unión Cívica Radical</b> · 165 circuitos (83,3 %)</div>
      <div class="ramp">${RAMP_UCR.map(c=>`<span style="background:${c}"></span>`).join("")}</div>
      <div class="rl"><span>50%</span><span>54%</span><span>58%</span><span>62%</span><span>66%</span><span>70%</span><span>>74%</span></div>
      <div class="key" style="margin-top:8px"><span class="sw" style="background:${COL.PS}"></span><b>Partido Socialista</b> · 33 circuitos (16,7 %)</div>
      <div class="ramp">${RAMP_PS.map(c=>`<span style="background:${c}"></span>`).join("")}</div>
      <div class="rl"><span>50%</span><span>54%</span><span>58%</span><span>62%</span><span>66%</span><span>70%</span><span>>74%</span></div>
      <div class="fnota">Intensidad según porcentaje bipartidario <code>ganador / (Gallo + Justo)</code>.</div>`;
  } else {
    const sinDato=D.units.filter(u=>cfg.val(u)==null).length;
    $("ley").innerHTML=`
      <div class="ramp">${cfg.ramp.map(c=>`<span style="background:${c}"></span>`).join("")}</div>
      <div class="rl">${cfg.labels.map(l=>`<span>${l}</span>`).join("")}</div>
      ${sinDato?`<div class="key" style="margin-top:6px"><span class="sw" style="background:var(--beige);border:1px solid var(--color-rule)"></span>Sin desglose por circuito en <i>La Vanguardia</i> (${sinDato} circuitos)</div>`:""}`;
  }
  // Extremos del modo
  const validos=D.units.map(u=>({u,v:cfg.val(u)})).filter(x=>x.v!=null&&isFinite(x.v)).sort((a,b)=>b.v-a.v);
  if(validos.length){
    const hi=validos.slice(0,3), lo=validos.slice(-3).reverse();
    $("topbox").innerHTML=`
      <div class="tcard"><b>Más alto</b>${hi.map(x=>`<div style="cursor:pointer" data-jump="${x.u.id}">${x.u.nom} (${x.u.sec}ª) <span>${cfg.fmtv(x.u)}</span></div>`).join("")}</div>
      <div class="tcard"><b>Más bajo</b>${lo.map(x=>`<div style="cursor:pointer" data-jump="${x.u.id}">${x.u.nom} (${x.u.sec}ª) <span>${cfg.fmtv(x.u)}</span></div>`).join("")}</div>`;
    $("topbox").querySelectorAll("[data-jump]").forEach(el=>{
      el.addEventListener("click",()=>{
        const u=uMap.get(el.dataset.jump);
        if(u){st.sel=u.id;syncSel();renderFicha(u);}
      });
    });
  }
  syncSel();
  if(st.sel&&uMap.has(st.sel))renderFicha(uMap.get(st.sel));
}

function renderFicha(u){
  const secInfo=D.secciones[String(u.sec)];
  const cant=secInfo.canton;
  const bip=u.gallo+u.justo;
  const bUcr=(u.gallo-u.bonifacio)/u.gallo;
  const bPs=(u.justo-u.penelon)/u.justo;
  const cPal=(u.palacios&&u.otros_am!=null)?(u.palacios-u.otros_am)/u.palacios:null;
  const wCol=u.gan==="UCR"?COL.UCR:COL.PS;
  const c209Txt=u.c209.length===1?`C.${u.c209[0]}`:`C.${u.c209[0]}–${u.c209[u.c209.length-1]}`;
  const notas=[...(u.notas_bora||[])];
  if(u.nota_lv)notas.push(u.nota_lv);
  if(u.id==="s03_13")notas.push("Errata impresa de La Vanguardia: Bonifacio figura con 197 (probable 177).");
  if(u.id==="s15_135")notas.push("Errata impresa de La Vanguardia: Justo figura con 511 (probable 551; Penelón 515).");
  if(u.id==="s06_44"||u.id==="s06_45")notas.push("Aviso de auditoría (Sec. 6.ª): en La Vanguardia, Circ. 44 suma solo 26,5 % del padrón (1.572 inscr.) y Circ. 45 suma 119,0 % (1.029 inscr.), mientras que juntos promedian 63,1 % (igual al resto de la 6.ª). Probable traslado o mezcla de mesas entre ambas columnas en el escrutinio publicado; se conservan literales.");
  const bTxt=(u.barrios&&u.barrios.length)?` · Barrio actual: <b>${u.barrios.join(" / ")}</b>`:"";

  $("ficha").innerHTML=`
    <div class="ftit"><span>${u.nom} · Sec. ${u.sec}ª (${u.sec_nom})</span><span class="badge" style="background:${wCol}">${u.gan}</span></div>
    <div class="fsub">Padrón BO: <b>${fmt(u.inscr)}</b> · ${u.mesas} mesas (urnas ${u.urnas[0]}–${u.urnas[1]}) · ${u.area_km2.toLocaleString("es-AR")} km² (${fmt(u.inscr/u.area_km2)} /km²) · Mapa 209: ${c209Txt}${bTxt}</div>
    <table>
      <thead><tr><th>Candidato / Fuerza</th><th>Votos</th><th>% padrón</th><th>Nota</th></tr></thead>
      <tbody>
        <tr class="${u.gan==='UCR'?'w':''}"><td><span class="sw" style="display:inline-block;width:9px;height:9px;background:${COL.UCR};margin-right:5px"></span>UCR · Gallo</td><td>${fmt(u.gallo)}</td><td>${pc(u.gallo/u.inscr)}</td><td>${pc(u.gallo/bip)} bip.</td></tr>
        <tr class="subrow"><td>Cantilo / Bonifacio</td><td>${fmt(u.cantilo)} / ${fmt(u.bonifacio)}</td><td>${pc(u.bonifacio/u.inscr)}</td><td>borra ${pc(bUcr)}</td></tr>
        <tr class="${u.gan==='PS'?'w':''}"><td><span class="sw" style="display:inline-block;width:9px;height:9px;background:${COL.PS};margin-right:5px"></span>PS · Justo</td><td>${fmt(u.justo)}</td><td>${pc(u.justo/u.inscr)}</td><td>${pc(u.justo/bip)} bip.</td></tr>
        <tr class="subrow"><td>Penelón (8.º lista)</td><td>${fmt(u.penelon)}</td><td>${pc(u.penelon/u.inscr)}</td><td>borra ${pc(bPs)}</td></tr>
        <tr><td><span class="sw" style="display:inline-block;width:9px;height:9px;background:${COL.PSA};margin-right:5px"></span>PSA · Palacios</td><td>${u.palacios!=null?fmt(u.palacios):"s/d"}</td><td>${u.palacios!=null?pc(u.palacios/u.inscr):"–"}</td><td>${u.palacios!=null?(cPal!=null?"corte "+pc(cPal):"solo Palacios"):"Sec. "+u.sec+"ª: "+fmt(cant["SOCIALISTA ARGENTINO"])}</td></tr>
        ${u.otros_am!=null?`<tr class="subrow"><td>${u.otros_am_cand||"Otros amarillos"}</td><td>${fmt(u.otros_am)}</td><td>${pc(u.otros_am/u.inscr)}</td><td>lista PSA</td></tr>`:""}
        <tr><td><span class="sw" style="display:inline-block;width:9px;height:9px;background:${COL.PDP};margin-right:5px"></span>PDP · Ibarguren</td><td>${u.pdp!=null?fmt(u.pdp):"s/d"}</td><td>${u.pdp!=null?pc(u.pdp/u.inscr):"–"}</td><td>${u.pdp!=null?"Virasoro "+fmt(u.virasoro):"Sec. "+u.sec+"ª: "+fmt(cant["DEM. PROG."])}</td></tr>
      </tbody>
    </table>
    <div class="fdirs"><b>Local Mesa 1 (BO 13-mar-1916):</b> ${u.dirs.join(" · ")}</div>
    ${notas.length?`<div class="fnota">${notas.join(" · ")}</div>`:""}`;
}

function norm(s){return (s||"").normalize("NFD").replace(/[\u0300-\u036f]/g,"").toLowerCase();}
function syncSel(){
  const q=norm(st.q.trim());
  D.units.forEach(u=>{
    const p=pEls.get(u.id);
    p.classList.toggle("sel",st.sel===u.id);
    if(q){
      const hay=norm(`${u.nom} ${u.sec} ${u.sec_nom} ${(u.barrios||[]).join(" ")} ${u.dirs.join(" ")} c${u.cid}`);
      p.classList.toggle("dim",!hay.includes(q));
    } else {
      p.classList.remove("dim");
    }
  });
}

// Controles barra
document.querySelectorAll("#barraModos [data-m]").forEach(b=>b.addEventListener("click",()=>{
  st.m=b.dataset.m;
  if(!document.body.classList.contains("bare"))history.replaceState(null,"","#m="+st.m+(st.sel?"&c="+st.sel:""));
  renderMapa();
}));
$("tSec").addEventListener("click",()=>{
  st.sec=!st.sec;
  $("tSec").classList.toggle("on",st.sec);
  $("tSec").setAttribute("aria-pressed",st.sec);
  gSecs.classList.toggle("oculto",!st.sec);
  gSecLbl.classList.toggle("oculto",!st.sec);
});
$("tBarrios").addEventListener("click",()=>{
  st.barrios=!st.barrios;
  $("tBarrios").classList.toggle("on",st.barrios);
  $("tBarrios").setAttribute("aria-pressed",st.barrios);
  gBarrios.classList.toggle("oculto",!st.barrios);
  gBarrioLbl.classList.toggle("oculto",!st.barrios);
});
$("tCirc").addEventListener("click",()=>{
  st.circ=!st.circ;
  $("tCirc").classList.toggle("on",st.circ);
  $("tCirc").setAttribute("aria-pressed",st.circ);
  gCircLbl.classList.toggle("oculto",!st.circ);
});
$("buscar").addEventListener("input",e=>{st.q=e.target.value;syncSel()});
$("tema").addEventListener("click",()=>{
  const dark=document.documentElement.dataset.theme==="dark"||(!document.documentElement.dataset.theme&&matchMedia("(prefers-color-scheme:dark)").matches);
  const next=dark?"light":"dark";
  document.documentElement.dataset.theme=next;
  try{localStorage.setItem("tema",next)}catch(e){}
  $("tema").textContent=next==="dark"?"Modo claro":"Modo oscuro";
});
(()=>{
  const dark=document.documentElement.dataset.theme==="dark"||(!document.documentElement.dataset.theme&&matchMedia("(prefers-color-scheme:dark)").matches);
  $("tema").textContent=dark?"Modo claro":"Modo oscuro";
})();

// Zoom & Pan SVG
function setVB(x,y,w,h){
  w=Math.max(110,Math.min(FULL.w,w));
  h=w*(FULL.h/FULL.w);
  x=Math.max(-40,Math.min(FULL.w-w+40,x));
  y=Math.max(-40,Math.min(FULL.h-h+40,y));
  vb={x,y,w,h};
  svg.setAttribute("viewBox",`${x.toFixed(1)} ${y.toFixed(1)} ${w.toFixed(1)} ${h.toFixed(1)}`);
  const z=FULL.w/w;
  $("mapBadge").textContent=z>1.05?`Zoom ${z.toFixed(1)}× · arrastrá para mover`:"Rueda o botones para zoom · clic para fijar un circuito";
}
function zoomAt(factor,cx,cy){
  const nw=vb.w*factor, nh=vb.h*factor;
  setVB(cx-(cx-vb.x)*factor,cy-(cy-vb.y)*factor,nw,nh);
}
$("zIn").onclick=()=>zoomAt(0.7,vb.x+vb.w/2,vb.y+vb.h/2);
$("zOut").onclick=()=>zoomAt(1.4,vb.x+vb.w/2,vb.y+vb.h/2);
$("zReset").onclick=()=>setVB(FULL.x,FULL.y,FULL.w,FULL.h);
$("zCentro").onclick=()=>setVB(D.W*0.44,D.H*0.24,D.W*0.48,D.H*0.48);
$("zBoca").onclick=()=>setVB(D.W*0.36,D.H*0.46,D.W*0.56,D.H*0.56);

svg.addEventListener("wheel",e=>{
  e.preventDefault();
  const r=svg.getBoundingClientRect();
  const px=vb.x+(e.clientX-r.left)/r.width*vb.w;
  const py=vb.y+(e.clientY-r.top)/r.height*vb.h;
  zoomAt(e.deltaY>0?1.22:0.82,px,py);
},{passive:false});

let drag=null;
svg.addEventListener("pointerdown",e=>{
  if(e.button!==0)return;
  drag={sx:e.clientX,sy:e.clientY,vx:vb.x,vy:vb.y,moved:false};
  svg.setPointerCapture(e.pointerId);
});
svg.addEventListener("pointermove",e=>{
  if(!drag)return;
  const dx=e.clientX-drag.sx, dy=e.clientY-drag.sy;
  if(Math.abs(dx)>4||Math.abs(dy)>4){drag.moved=true;svg.classList.add("panning");}
  if(!drag.moved)return;
  const r=svg.getBoundingClientRect();
  setVB(drag.vx-dx/r.width*vb.w,drag.vy-dy/r.height*vb.h,vb.w,vb.h);
});
svg.addEventListener("pointerup",e=>{
  if(!drag)return;
  svg.classList.remove("panning");
  drag=null;
});

renderMapa();
if(st.z==="centro")setVB(D.W*0.44,D.H*0.24,D.W*0.48,D.H*0.48);
else if(st.z==="sur")setVB(D.W*0.36,D.H*0.46,D.W*0.56,D.H*0.56);
</script>
</body>
</html>
"""


def main():
    data = json.load(open(DATASET_PATH, encoding="utf-8"))
    html = TEMPLATE.replace("/*__DATA__*/null", json.dumps(data, ensure_ascii=False, separators=(",", ":")))
    open(OUT_HTML, "w", encoding="utf-8").write(html)
    kb = os.path.getsize(OUT_HTML) / 1024
    print(f"Generado {OUT_HTML} ({kb:.1f} KB)")


if __name__ == "__main__":
    main()
