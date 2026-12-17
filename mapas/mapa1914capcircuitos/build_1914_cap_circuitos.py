"""Constructor del atlas interactivo de Capital Federal 1914 por circuito.

Uso:
  python transcripciones/busqueda1914/lv1914_circuitos/consolidar.py
  python mapas/mapa1914capcircuitos/preparar_datos.py
  python mapas/mapa1914capcircuitos/build_1914_cap_circuitos.py

Genera mapas/mapa1914capcircuitos/atlas_1914_capital_circuitos.html (estilo del atlas 1916 por circuito).
"""
import json
import os

AQUI = os.path.dirname(os.path.abspath(__file__))
DATASET_PATH = os.path.join(AQUI, "dataset_1914_cap_circuitos.json")
OUT_HTML = os.path.join(AQUI, "atlas_1914_capital_circuitos.html")

TEMPLATE = r"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Capital Federal 1914 por circuito · Diputados nacionales</title>
<meta name="description" content="Mapa electoral de la Capital Federal en las elecciones de diputados nacionales del 22 de marzo de 1914 por circuito, desde los cuadros de La Vanguardia.">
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
 --beige:#e7dcc4;--tie:#b897c8;--borde:#ffffff;--borde-sec:#181817;
 --c-ucr:#e10019;--c-ps:#ff9900;--c-psa:#e65100;--c-pdp:#005c9e;
}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){color-scheme:dark;
 --color-paper:#141619;--color-paper-2:#1c1f24;--color-paper-3:#252930;
 --color-ink:#f2f2ee;--color-ink-2:#d5d5ce;--color-muted:#9ca0a8;
 --color-rule:#2f343d;--color-accent:#38bdf8;--color-accent-ink:#141619;
 --beige:#4a4335;--tie:#9b7fb0;--borde:#141619;--borde-sec:#f2f2ee;
}}
:root[data-theme="dark"]{color-scheme:dark;
 --color-paper:#141619;--color-paper-2:#1c1f24;--color-paper-3:#252930;
 --color-ink:#f2f2ee;--color-ink-2:#d5d5ce;--color-muted:#9ca0a8;
 --color-rule:#2f343d;--color-accent:#38bdf8;--color-accent-ink:#141619;
 --beige:#4a4335;--tie:#9b7fb0;--borde:#141619;--borde-sec:#f2f2ee;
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
h1 .y{color:#ff9900}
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
  <span class="marca">Capital Federal 1914</span>
  <button class="pill on" data-m="gan">Ganó</button>
  <button class="pill" data-m="margen">PS vs. UCR</button>
  <button class="pill dot" style="--dcol:#ff9900" data-m="ps">PS</button>
  <button class="pill dot" style="--dcol:#e10019" data-m="ucr">UCR</button>
  <button class="pill dot" style="--dcol:#3a3a3a" data-m="uc">Unión Cívica</button>
  <button class="pill dot" style="--dcol:#30d5c8" data-m="pc">Constitucional</button>
  <button class="pill" data-m="borra_ps">Borratina PS</button>
  <button class="pill" data-m="borra_ucr">Borratina UCR</button>
  <button class="pill" data-m="aud">Auditoría</button>
  <span class="sep"></span>
  <button class="pill on" id="tSec" aria-pressed="true">Secciones 1–20</button>
  <button class="pill" id="tBarrios" aria-pressed="false">Barrios actuales</button>
  <button class="pill" id="tCirc" aria-pressed="false">N.º circuito</button>
  <input id="buscar" type="search" placeholder="Buscar circuito, barrio, candidato..." aria-label="Buscar circuito, barrio o candidato">
  <button class="pill" id="tema">Modo oscuro</button>
 </div>
</header>

<div class="cab">
 <h1>Capital Federal, <span class="y">1914</span> · Diputados nacionales por circuito</h1>
 <p class="sub" id="hSub"></p>
</div>

<main>
 <div id="mapaWrap">
  <svg id="svg" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Mapa electoral de Capital Federal 1914 por circuito"></svg>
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
  <h2>Ciudad · cabeza de cada lista</h2>
  <div class="met" id="metCiudad"></div>
  <div id="resCiudad"></div>

  <h2>Referencias · <span id="leyTit" style="text-transform:none;letter-spacing:0;color:var(--color-ink)"></span></h2>
  <div id="ley"></div>

  <h2>Circuito seleccionado</h2>
  <div id="ficha"><span class="fnota">Pasá el cursor o hacé clic sobre un circuito para ver los votos de los 28 candidatos.</span></div>

  <h2>Extremos del modo</h2>
  <div class="topbox" id="topbox"></div>

  <h2>Fuentes y auditoría</h2>
  <div class="fnota" id="notas"></div>
 </aside>
</main>

<footer class="pie">
 <p><b>Votos por circuito:</b> <i>La Vanguardia</i>, «El escrutinio», tapas del 25 de marzo al 2 de abril de 1914 (PDF del CEHTI), un cuadro por sección con los 28 candidatos de las cuatro listas (Partido Socialista, Unión Cívica Radical, Unión Cívica y Partido Constitucional) y el total de la sección. Transcripción a ojo, auditada fila por fila contra el total impreso de cada candidato; las celdas releídas o inferidas para que la fila cierre se ven en el modo «Auditoría» y en la ficha.</p>
 <p><b>Cobertura y huecos:</b> los 195 circuitos cubren los 209 polígonos históricos (<code>caba_circuitos.shp</code>, la misma base del atlas de 1916). El circuito 35 (5.ª) tuvo sus mesas anuladas el 22 de marzo y se carga desde la elección complementaria del 5 de abril (urna 206, <i>La Vanguardia</i> 6-7 abr. pp. 4-5). Los circuitos 40 a 43 (6.ª) no salieron en cuadro y se muestran juntos, como total de la sección menos los circuitos 44 a 48. El panel de ciudad muestra el acta oficial definitiva de la Junta (6-abr-1914, exp. 13-D-1914, con las 19 urnas complementarias); inscriptos y votantes por sección son de Cantón y Jorrat (CD, planilla 34, donde Unión Cívica en la 20.ª tiene una errata de +1.000: 2.300 frente a ~1.300).</p>
</footer>

<script>
const D = /*__DATA__*/null;
const $=id=>document.getElementById(id);
const NS="http://www.w3.org/2000/svg";
const fmt=x=>x==null?"–":Math.round(x).toLocaleString("es-AR");
const pc=(x,d=1)=>x==null||!isFinite(x)?"–":(x*100).toLocaleString("es-AR",{minimumFractionDigits:d,maximumFractionDigits:d})+" %";

const P=["PS","UCR","UC","PC"];
const NOMP={PS:"Partido Socialista",UCR:"Unión Cívica Radical",UC:"Unión Cívica",PC:"Partido Constitucional"};
const COL={PS:"#ff9900",UCR:"#e10019",UC:"#3a404a",PC:"#30d5c8"};
const RAMP={
 PS:["#ffebc2","#ffd585","#ffbf47","#ffaa0f","#ee8800","#c46c00","#8c4900"],
 UCR:["#f8cfd3","#f2a3ab","#eb737f","#e44353","#e10019","#b40014","#7d000e"],
 UC:["#cfd3da","#aeb5c0","#8b93a1","#697280","#4a525e","#2e343d","#16191f"],
 PC:["#d4f6f3","#a8ece6","#77e0d7","#43d1c6","#24b3a8","#178a81","#0c5f59"]
};
const RAMP_DIV=["#990011","#e10019","#eb737f","#ece7dc","#ffbf47","#ee8800","#8c4900"]; // UCR -> PS
const RAMP_BOR=["#f3e2f0","#e0b7d9","#cb88bf","#b258a3","#8f2f80","#6a1d5e","#450f3d"];
const RAMP_AUD=["#e6efe6","#f4d58d","#f2a65a","#e0613a","#a8201a"];
const sh=(u,p)=>u.cab[p]/u.tot;
const bip=u=>u.cab.PS/(u.cab.PS+u.cab.UCR);
const ok=u=>!!u.cab;

const nW=Object.fromEntries(P.map(p=>[p,D.units.filter(u=>u.gan===p).length]));
const nCon=D.units.filter(ok).length;
const ganSub=`${nCon} circuitos con votos · `+P.filter(p=>nW[p]).map(p=>`${NOMP[p]} ${nW[p]}`).join(", ")+(D.wins.EMPATE?`, empate ${D.wins.EMPATE}`:"")+". Tono según el porcentaje del ganador sobre las cuatro cabezas de lista.";

const MODOS={
 gan:{nom:"Ganador por circuito",sub:ganSub,tipo:"gan",
   val:u=>ok(u)?sh(u,u.gan==="EMPATE"?"PS":u.gan):null,
   fmtv:u=>ok(u)?(u.gan+" "+pc(sh(u,u.gan==="EMPATE"?"PS":u.gan))):"s/d",
   color:u=>{if(!ok(u))return "var(--beige)";if(u.gan==="EMPATE")return "var(--tie)";return RAMP[u.gan][bin(sh(u,u.gan),[.34,.40,.46,.52,.58,.64])]}},
 margen:{nom:"Duelo PS vs. UCR (% bipartidario)",sub:"Cabeza PS / (cabeza PS + cabeza UCR). Escala divergente del radicalismo (rojo) al socialismo (naranja).",
   val:u=>ok(u)?bip(u):null,fmtv:u=>ok(u)?pc(bip(u))+" PS":"s/d",cuts:[.34,.42,.48,.52,.58,.66],ramp:RAMP_DIV,labels:["<34%","42%","48%","52%","58%",">66% PS"]},
 ps:{nom:"Partido Socialista (% de las cuatro listas)",sub:"Cabeza de la lista socialista sobre la suma de las cuatro cabezas de lista.",
   val:u=>ok(u)?sh(u,"PS"):null,fmtv:u=>ok(u)?pc(sh(u,"PS")):"s/d",cuts:[.20,.28,.34,.40,.46,.52],ramp:RAMP.PS,labels:["<20%","28%","34%","40%","46%",">52%"]},
 ucr:{nom:"Unión Cívica Radical (% de las cuatro listas)",sub:"Cabeza de la lista radical sobre la suma de las cuatro cabezas de lista.",
   val:u=>ok(u)?sh(u,"UCR"):null,fmtv:u=>ok(u)?pc(sh(u,"UCR")):"s/d",cuts:[.20,.26,.30,.34,.38,.44],ramp:RAMP.UCR,labels:["<20%","26%","30%","34%","38%",">44%"]},
 uc:{nom:"Unión Cívica (% de las cuatro listas)",sub:"Cabeza de la lista de la Unión Cívica sobre la suma de las cuatro cabezas de lista.",
   val:u=>ok(u)?sh(u,"UC"):null,fmtv:u=>ok(u)?pc(sh(u,"UC")):"s/d",cuts:[.08,.12,.16,.20,.26,.32],ramp:RAMP.UC,labels:["<8%","12%","16%","20%","26%",">32%"]},
 pc:{nom:"Partido Constitucional (% de las cuatro listas)",sub:"Cabeza de la lista constitucional sobre la suma de las cuatro cabezas de lista.",
   val:u=>ok(u)?sh(u,"PC"):null,fmtv:u=>ok(u)?pc(sh(u,"PC")):"s/d",cuts:[.06,.09,.12,.15,.19,.24],ramp:RAMP.PC,labels:["<6%","9%","12%","15%","19%",">24%"]},
 borra_ps:{nom:"Borratina socialista (más votado → menos votado)",sub:"Diferencia entre el candidato socialista más y menos votado del circuito, sobre el más votado.",
   val:u=>ok(u)?(u.cab.PS-u.cola.PS)/u.cab.PS:null,fmtv:u=>ok(u)?pc((u.cab.PS-u.cola.PS)/u.cab.PS):"s/d",cuts:[.03,.05,.07,.09,.12,.16],ramp:RAMP_BOR,labels:["<3%","5%","7%","9%","12%",">16%"]},
 borra_ucr:{nom:"Borratina radical (más votado → menos votado)",sub:"Diferencia entre el candidato radical más y menos votado del circuito, sobre el más votado.",
   val:u=>ok(u)?(u.cab.UCR-u.cola.UCR)/u.cab.UCR:null,fmtv:u=>ok(u)?pc((u.cab.UCR-u.cola.UCR)/u.cab.UCR):"s/d",cuts:[.05,.08,.11,.14,.18,.24],ramp:RAMP_BOR,labels:["<5%","8%","11%","14%","18%",">24%"]},
 aud:{nom:"Auditoría de la transcripción",sub:"Cantidad de celdas del circuito releídas o inferidas para que cada candidato cierre con el total impreso de la sección.",
   val:u=>ok(u)?u.notas.filter(n=>n.includes("→")).length:null,fmtv:u=>ok(u)?u.notas.filter(n=>n.includes("→")).length+" celdas":"s/d",cuts:[1,2,3,5],ramp:RAMP_AUD,labels:["0","1","2","3-4","5+"]}
};

function bin(v,cuts){let k=0;while(k<cuts.length&&v>=cuts[k])k++;return k}
function el(tag,attrs,parent){const n=document.createElementNS(NS,tag);for(const[k,v]of Object.entries(attrs||{}))n.setAttribute(k,v);if(parent)parent.appendChild(n);return n}

let st={m:"gan",sec:true,barrios:false,circ:false,sel:null,q:""};
let vb={x:0,y:0,w:D.W,h:D.H};
const FULL={x:0,y:0,w:D.W,h:D.H};
try{
  const h=location.hash.slice(1);
  if(h.startsWith("bare-")){document.body.classList.add("bare");const mm=h.match(/-m-([a-z_]+)$/);if(mm&&MODOS[mm[1]])st.m=mm[1];}
  else if(h){const p=new URLSearchParams(h);if(p.get("m")&&MODOS[p.get("m")])st.m=p.get("m");if(p.get("c"))st.sel=p.get("c");if(p.get("b")==="1")st.barrios=true;if(p.get("s")==="0")st.sec=false;if(p.get("z"))st.z=p.get("z");}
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
const uMap=new Map(), pEls=new Map();
D.units.forEach(u=>{
  uMap.set(u.id,u);
  const p=el("path",{d:u.d,class:"u","data-id":u.id},gPolys);
  p.addEventListener("mouseenter",()=>{if(!st.sel)renderFicha(u)});
  p.addEventListener("click",ev=>{ev.stopPropagation();st.sel=(st.sel===u.id)?null:u.id;syncSel();if(st.sel)renderFicha(u);});
  pEls.set(u.id,p);
  const t=el("text",{x:u.cx,y:u.cy,class:"circLbl"},gCircLbl);
  t.textContent=u.sec===1?u.nom.split(" ")[0].slice(0,5):u.cid;
});
svg.addEventListener("click",()=>{if(st.sel){st.sel=null;syncSel()}});
Object.entries(D.secciones).forEach(([s,o])=>{el("path",{d:o.d,class:"secBorde"},gSecs);const t=el("text",{x:o.cx,y:o.cy,class:"secLbl"},gSecLbl);t.textContent=s+"ª";});
if(D.barrios_bordes){el("path",{d:D.barrios_bordes,class:"barrioHalo"},gBarrios);el("path",{d:D.barrios_bordes,class:"barrioBorde"},gBarrios);}
(D.barrios||[]).forEach(b=>{const t=el("text",{x:b.cx,y:b.cy,class:"barrioLbl"},gBarrioLbl);t.textContent=b.nom;});
el("path",{d:D.contorno,class:"cont"},gCont);
if(!st.sec){gSecs.classList.add("oculto");gSecLbl.classList.add("oculto");$("tSec").classList.remove("on");}
if(st.barrios){$("tBarrios").classList.add("on");}

(()=>{
  const c=D.ciudad, lv=c.lv_capital, ac=c.acta_13d||c.canton;
  $("metCiudad").innerHTML=`<span>Inscriptos <b>${fmt(c.inscr_canton)}</b></span><span>Votantes <b>${fmt(c.vot_canton)}</b> (${pc(c.vot_canton/c.inscr_canton)})</span><span>Acta 13-D-1914</span>`;
  const cabN=p=>{const o=D.orden[p];let b=o[0],bv=-1;o.forEach(n=>{const v=c.lv_capital_cands[n]||0;if(v>bv){bv=v;b=n}});return b.split(" ").slice(-1)[0]};
  const mx=Math.max(...P.map(p=>ac[p]));
  $("resCiudad").innerHTML=P.map(p=>`<div class="bar"><span class="sw" style="background:${COL[p]}"></span><span class="t">${NOMP[p]} (${cabN(p)})</span><span class="v"><b>${fmt(ac[p])}</b> · ${pc(ac[p]/c.vot_canton)}</span><span class="track"><i style="width:${(ac[p]/mx*100).toFixed(1)}%;background:${COL[p]}"></i></span></div>`).join("");
  $("notas").innerHTML=`Barras: acta oficial definitiva de la Junta (6-abr-1914, exp. <code>13-D-1914</code>, con las 19 urnas complementarias), sobre votantes de Cantón-Jorrat. Suma de las cabezas de lista por circuito en <i>La Vanguardia</i> (25-mar a 2-abr + urna 206 en Circ. 35): `+P.map(p=>`<b>${p}</b> ${fmt(c.suma_circuitos[p])}`).join(" · ")+`; recuadro «Totales» del diario (2-abr, antes de complementarias): `+P.map(p=>`<b>${p}</b> ${fmt(lv[p])}`).join(" · ")+`. Los porcentajes por circuito usan como denominador la suma de las cuatro cabezas de lista, porque el diario no publicó votantes ni inscriptos por circuito.`;
})();

function colorDe(u,m){const cfg=MODOS[m];if(cfg.color)return cfg.color(u);const v=cfg.val(u);if(v==null||!isFinite(v))return "var(--beige)";return cfg.ramp[bin(v,cfg.cuts)];}

function renderMapa(){
  const cfg=MODOS[st.m];
  $("hSub").textContent=cfg.sub;
  $("leyTit").textContent=cfg.nom;
  document.querySelectorAll("#barraModos [data-m]").forEach(b=>b.classList.toggle("on",b.dataset.m===st.m));
  D.units.forEach(u=>{pEls.get(u.id).style.fill=colorDe(u,st.m)});
  const sinDato=D.units.filter(u=>!ok(u)).length;
  if(cfg.tipo==="gan"){
    $("ley").innerHTML=P.filter(p=>nW[p]).map(p=>`<div class="key" style="margin-top:6px"><span class="sw" style="background:${COL[p]}"></span><b>${NOMP[p]}</b> · ${nW[p]} circuito${nW[p]===1?"":"s"}</div><div class="ramp">${RAMP[p].map(c=>`<span style="background:${c}"></span>`).join("")}</div><div class="rl"><span>&lt;34%</span><span>40%</span><span>46%</span><span>52%</span><span>58%</span><span>&gt;64%</span></div>`).join("")
      +(D.wins.EMPATE?`<div class="key"><span class="sw" style="background:var(--tie)"></span>Empate PS / UCR (${D.wins.EMPATE})</div>`:"")
      +(sinDato?`<div class="key"><span class="sw" style="background:var(--beige);border:1px solid var(--color-rule)"></span>Sin columna en el diario (${sinDato})</div>`:"");
  } else {
    $("ley").innerHTML=`<div class="ramp">${cfg.ramp.map(c=>`<span style="background:${c}"></span>`).join("")}</div><div class="rl">${cfg.labels.map(l=>`<span>${l}</span>`).join("")}</div>`
      +(sinDato?`<div class="key" style="margin-top:6px"><span class="sw" style="background:var(--beige);border:1px solid var(--color-rule)"></span>Sin columna en el diario (${sinDato})</div>`:"");
  }
  const validos=D.units.map(u=>({u,v:cfg.val(u)})).filter(x=>x.v!=null&&isFinite(x.v)).sort((a,b)=>b.v-a.v);
  if(validos.length){
    const hi=validos.slice(0,3), lo=validos.slice(-3).reverse();
    $("topbox").innerHTML=`<div class="tcard"><b>Más alto</b>${hi.map(x=>`<div style="cursor:pointer" data-jump="${x.u.id}">${x.u.nom} (${x.u.sec}ª) <span>${cfg.fmtv(x.u)}</span></div>`).join("")}</div><div class="tcard"><b>Más bajo</b>${lo.map(x=>`<div style="cursor:pointer" data-jump="${x.u.id}">${x.u.nom} (${x.u.sec}ª) <span>${cfg.fmtv(x.u)}</span></div>`).join("")}</div>`;
    $("topbox").querySelectorAll("[data-jump]").forEach(e=>e.addEventListener("click",()=>{const u=uMap.get(e.dataset.jump);if(u){st.sel=u.id;syncSel();renderFicha(u);}}));
  }
  syncSel();
  if(st.sel&&uMap.has(st.sel))renderFicha(uMap.get(st.sel));
}

function renderFicha(u){
  const s=D.secciones[String(u.sec)], ca=s.canton;
  const bTxt=(u.barrios&&u.barrios.length)?` · Barrio actual: <b>${u.barrios.join(" / ")}</b>`:"";
  const c209=u.c209.length===1?`C.${u.c209[0]}`:`C.${u.c209[0]}–${u.c209[u.c209.length-1]}`;
  const notas=(u.notas||[]).length?`<div class="fnota">${u.notas.join(" · ")}</div>`:"";
  if(!ok(u)){
    $("ficha").innerHTML=`<div class="ftit"><span>${u.nom} · Sec. ${u.sec}ª (${u.sec_nom})</span></div><div class="fsub">${u.area_km2.toLocaleString("es-AR")} km² · Mapa 209: ${c209}${bTxt}</div>${notas}`;
    return;
  }
  const wCol=COL[u.gan]||"#888";
  const filas=P.map(p=>{
    const cands=D.orden[p].map(n=>[n,u.cands[n]]);
    const head=`<tr class="${u.gan===p?'w':''}"><td><span class="sw" style="display:inline-block;width:9px;height:9px;background:${COL[p]};margin-right:5px"></span>${NOMP[p]}</td><td>${fmt(u.cab[p])}</td><td>${pc(sh(u,p))}</td></tr>`;
    return head+cands.map(([n,v])=>`<tr class="subrow"><td>${n}</td><td>${fmt(v)}</td><td></td></tr>`).join("");
  }).join("");
  $("ficha").innerHTML=`
    <div class="ftit"><span>${u.nom} · Sec. ${u.sec}ª (${u.sec_nom})</span><span class="badge" style="background:${wCol}">${u.gan}</span></div>
    <div class="fsub">${u.area_km2.toLocaleString("es-AR")} km² · Mapa 209: ${c209}${bTxt} · Sección (Cantón): ${fmt(ca.INSCRIPTOS)} inscriptos, ${fmt(ca.VOTANTES)} votantes</div>
    <table><thead><tr><th>Lista / candidato</th><th>Votos</th><th>% 4 listas</th></tr></thead><tbody>${filas}</tbody></table>${notas}`;
}

function norm(x){return (x||"").normalize("NFD").replace(/[\u0300-\u036f]/g,"").toLowerCase();}
function syncSel(){
  const q=norm(st.q.trim());
  D.units.forEach(u=>{
    const p=pEls.get(u.id);
    p.classList.toggle("sel",st.sel===u.id);
    if(q){const hay=norm(`${u.nom} ${u.sec} ${u.sec_nom} ${(u.barrios||[]).join(" ")} c${u.cid}`);p.classList.toggle("dim",!hay.includes(q));}
    else p.classList.remove("dim");
  });
}
document.querySelectorAll("#barraModos [data-m]").forEach(b=>b.addEventListener("click",()=>{st.m=b.dataset.m;if(!document.body.classList.contains("bare"))history.replaceState(null,"","#m="+st.m+(st.sel?"&c="+st.sel:""));renderMapa();}));
$("tSec").addEventListener("click",()=>{st.sec=!st.sec;$("tSec").classList.toggle("on",st.sec);gSecs.classList.toggle("oculto",!st.sec);gSecLbl.classList.toggle("oculto",!st.sec);});
$("tBarrios").addEventListener("click",()=>{st.barrios=!st.barrios;$("tBarrios").classList.toggle("on",st.barrios);gBarrios.classList.toggle("oculto",!st.barrios);gBarrioLbl.classList.toggle("oculto",!st.barrios);});
$("tCirc").addEventListener("click",()=>{st.circ=!st.circ;$("tCirc").classList.toggle("on",st.circ);gCircLbl.classList.toggle("oculto",!st.circ);});
$("buscar").addEventListener("input",e=>{st.q=e.target.value;syncSel()});
$("tema").addEventListener("click",()=>{const dark=document.documentElement.dataset.theme==="dark"||(!document.documentElement.dataset.theme&&matchMedia("(prefers-color-scheme:dark)").matches);const next=dark?"light":"dark";document.documentElement.dataset.theme=next;try{localStorage.setItem("tema",next)}catch(e){};$("tema").textContent=next==="dark"?"Modo claro":"Modo oscuro";});
(()=>{const dark=document.documentElement.dataset.theme==="dark"||(!document.documentElement.dataset.theme&&matchMedia("(prefers-color-scheme:dark)").matches);$("tema").textContent=dark?"Modo claro":"Modo oscuro";})();

function setVB(x,y,w,h){w=Math.max(110,Math.min(FULL.w,w));h=w*(FULL.h/FULL.w);x=Math.max(-40,Math.min(FULL.w-w+40,x));y=Math.max(-40,Math.min(FULL.h-h+40,y));vb={x,y,w,h};svg.setAttribute("viewBox",`${x.toFixed(1)} ${y.toFixed(1)} ${w.toFixed(1)} ${h.toFixed(1)}`);const z=FULL.w/w;$("mapBadge").textContent=z>1.05?`Zoom ${z.toFixed(1)}× · arrastrá para mover`:"Rueda o botones para zoom · clic para fijar un circuito";}
function zoomAt(f,cx,cy){setVB(cx-(cx-vb.x)*f,cy-(cy-vb.y)*f,vb.w*f,vb.h*f);}
$("zIn").onclick=()=>zoomAt(0.7,vb.x+vb.w/2,vb.y+vb.h/2);
$("zOut").onclick=()=>zoomAt(1.4,vb.x+vb.w/2,vb.y+vb.h/2);
$("zReset").onclick=()=>setVB(FULL.x,FULL.y,FULL.w,FULL.h);
$("zCentro").onclick=()=>setVB(D.W*0.44,D.H*0.24,D.W*0.48,D.H*0.48);
$("zBoca").onclick=()=>setVB(D.W*0.36,D.H*0.46,D.W*0.56,D.H*0.56);
svg.addEventListener("wheel",e=>{e.preventDefault();const r=svg.getBoundingClientRect();zoomAt(e.deltaY>0?1.22:0.82,vb.x+(e.clientX-r.left)/r.width*vb.w,vb.y+(e.clientY-r.top)/r.height*vb.h);},{passive:false});
let drag=null;
svg.addEventListener("pointerdown",e=>{if(e.button!==0)return;drag={sx:e.clientX,sy:e.clientY,vx:vb.x,vy:vb.y,moved:false};svg.setPointerCapture(e.pointerId);});
svg.addEventListener("pointermove",e=>{if(!drag)return;const dx=e.clientX-drag.sx,dy=e.clientY-drag.sy;if(Math.abs(dx)>4||Math.abs(dy)>4){drag.moved=true;svg.classList.add("panning");}if(!drag.moved)return;const r=svg.getBoundingClientRect();setVB(drag.vx-dx/r.width*vb.w,drag.vy-dy/r.height*vb.h,vb.w,vb.h);});
svg.addEventListener("pointerup",()=>{if(!drag)return;svg.classList.remove("panning");drag=null;});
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
    print(f"Generado {OUT_HTML} ({os.path.getsize(OUT_HTML) / 1024:.1f} KB)")


if __name__ == "__main__":
    main()
