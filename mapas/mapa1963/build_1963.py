#!/usr/bin/env python3
"""Atlas electoral de las elecciones presidenciales de Argentina de 1963 (7 de julio).

    python mapas/mapa1963/build_1963.py

Salidas en mapas/mapa1963/:
  - atlas_1963.html
  - dataset_1963.json
  - faltantes_1963.json
  - units_raw.pkl (caché de Departamentos_1960)
"""
import base64
import csv
import io
import json
import os
import pickle
import re
import sys
import unicodedata
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "comun"))
sys.path.insert(0, os.path.join(ROOT, "transcripciones", "canton5865"))

import numpy as np
import shapely
from shapely.ops import unary_union
import geom60
import insets99
from outline_clean import clean_outline, clean_holes
import logos_al_ras

Y = 1963
LOGOS = os.path.join(ROOT, "logos")
TEMPLATE_SRC = os.path.join(ROOT, ".claude", "skills", "mapa-electoral-wikipedia-1999", "assets", "template.html")
MDIR = os.path.join(ROOT, "transcripciones", "canton5865", "busqueda_1957_1963", "1963_multimodal")
CD_CSV = os.path.join(ROOT, "datos", "canton_ciudad", "cd_largo.csv")
WIKI_JSON = os.path.join(HERE, "wiki_nacional_1963.json")

# ---------------------------------------------------------------- configuración de bloques y modos
# 10 fuerzas ganadoras de al menos una unidad territorial en 1963 (ordenadas por voto nacional Wikipedia)
CAND_CFG = {
    "UCRP": dict(n="Arturo Umberto Illia", sub="UCR del Pueblo", base="#e10019", logo="UCRP", img="UCRP_escudo.svg"),
    "UCRI": dict(n="Oscar Alende", sub="UCR Intransigente", base="#f4845f", logo="UCRI", img="Escudo_UCRI_1963_plano.svg"),
    "ARA":  dict(n="Pedro E. Aramburu", sub="UDELPA · PDP", base="#00708b", logo="ARA"),
    "FNPC": dict(n="Emilio Olmos (h)", sub="Fed. de Partidos de Centro", base="#1f2f6b", logo="FNPC", img="Logo_de_la_FdC.png"),
    "TB":   dict(n="Partido Tres Banderas", sub="Mendoza y Entre Ríos", base="#318ce7", logo="TB"),
    "PBL":  dict(n="Partido Blanco", sub="Mendoza", base="#8e6bd8", logo="PBL"),
    "UCRB": dict(n="UCR Bloquista", sub="San Juan", base="#44944a", logo="UCRB", img="Estrella_bloquista.png"),
    "MFD":  dict(n="Mov. Federal Democrático", sub="Salta", base="#f59e0b", bar="#d98a00", txt="#b86f00", logo="MFD"),
    "UCCR": dict(n="Cruzada Renovadora", sub="San Juan", base="#004d40", logo="CR", img="Cruzada_Renovadora_San_Juan.png"),
    "MPN":  dict(n="Mov. Popular Neuquino", sub="Neuquén", base="#14306e", logo="MPN", img="Logo_MPN.png"),
}
BLOCS = list(CAND_CFG)
CHORO_MODES = [
    ("ucrp", "UCRP", "UCRP", "#e10019", [0, 15, 25, 35, 45, 55, 65], "% Illia (UCRP)"),
    ("ucri", "UCRI", "UCRI", "#f4845f", [0, 10, 15, 20, 30, 40, 50], "% Alende (UCRI)"),
    ("ara",  "ARA",  "ARA",  "#00708b", [0, 10, 15, 20, 25, 30, 35], "% Aramburu (UDELPA · PDP)"),
]
GREY_NE, GREY_SD, GREY_N, GREY_MAL, GREY_PAD = "#cfcfcf", "#e6dcc3", "#8c8c8c", "#a9a9a9", "#dadada"
KEYS = [
    [GREY_NE, "Sin elección propia (territorio nacional)"],
    [GREY_SD, "Sin dato departamental propio"],
]
TDF_NOTE = (
    "Tierra del Fuego era territorio nacional: no elegía presidente por distrito separado "
    "y Cantón (t. I, p. 227) junto con la Wikipedia suman sus votos dentro de «Capital Federal y Tierra del Fuego»."
)

# ---------------------------------------------------------------- proyección e utilidades geométricas
S, X0, Y0 = 44.0, 643.0, 150.0
LON0, LAT1 = -73.5708041, -21.7807776


def norm(s):
    s = unicodedata.normalize("NFD", str(s).lower()).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9 ]", "", s).strip()


def proj(a):
    a = np.asarray(a, float).copy()
    a[:, 0] = (a[:, 0] - LON0) * geom60.KX * S + X0
    a[:, 1] = (LAT1 - a[:, 1]) * S + Y0
    return a


def ll(lon, lat):
    return ((lon - LON0) * geom60.KX * S + X0, (LAT1 - lat) * S + Y0)


def f2(x):
    return ("%.2f" % x).rstrip("0").rstrip(".")


def ring_d(c):
    pts = list(c.coords)
    return "M" + "L".join("%s %s" % (f2(x), f2(y)) for x, y in pts[:-1]) + "Z"


def geom_d(g):
    if g.is_empty:
        return ""
    out = []
    for p in (g.geoms if hasattr(g, "geoms") else [g]):
        if p.geom_type != "Polygon":
            continue
        out.append(ring_d(p.exterior))
        for h in p.interiors:
            out.append(ring_d(h))
    return "".join(out)


def line_d(g):
    out = []
    for l in (g.geoms if hasattr(g, "geoms") else [g]):
        pts = list(l.coords)
        if len(pts) >= 2:
            out.append("M" + "L".join("%s %s" % (f2(x), f2(y)) for x, y in pts))
    return "".join(out)


def fmt_n(v):
    return "{:,}".format(int(v)).replace(",", ".")


def fmt_p(v):
    return ("%.1f" % v).replace(".", ",")


# ---------------------------------------------------------------- mapeo exacto 122 polígonos PBA 1960 -> Sección 1..8 (Ley 5109)
PBA_SECCIONES = {
    1: {"Campana", "Escobar", "Gnral.Las Heras", "Gnral.Rodriguez", "Gnral.San Martín", "Gnral.Sarmiento",
        "Luján", "Marcos Paz", "Mercedes", "Merlo", "Moreno", "Morón", "Navarro", "Pilar",
        "San Fernando", "San Isidro", "Suipacha", "Tigre", "Tres de Febrero", "Vicente López"},
    2: {"Baradero", "Bartolomé Mitre", "Capitán Sarmiento", "Carmen de Areco", "Colón", "Exaltación de la Cruz",
        "Pergamino", "Ramallo", "Rojas", "Salto", "San Andrés de Giles", "San Antonio de Areco",
        "San Nicolás", "San Pedro", "Zárate"},
    3: {"Almirante Brown", "Avellaneda", "Berazategui", "Berisso", "Brandsen", "Cañuelas", "Ensenada",
        "Esteban Echeverria", "Florencio Varela", "La Matanza", "Lanus", "Lobos", "Lomas de Zamora",
        "Magdalena", "Quilmes", "San Vicente", "Zona Nacional Puerto La Plata"},
    4: {"Alberti", "Bragado", "Carlos Casares", "Carlos Tejedor", "Chacabuco", "Chivilcoy", "Gnral Viamonte",
        "Gnral Villegas", "Gnral. Pinto", "Gnral.Arenales", "Hipólito Yrigoyen", "Junín", "Leandro N.Alem",
        "Lincoln", "Nueve de julio", "Pehuajo", "Rivadavia", "Trenquelauquén"},
    5: {"Ayacucho", "Balcarce", "Castelli", "Chascomus", "Dolores", "General Conesa", "Gnral. Alvarado",
        "Gnral. Guido", "Gnral.Belgrano", "Gnral.Juan Madariaga", "Gnral.Lavalle", "Gnral.Paz",
        "Gnral.Pueyrredon", "Las Flores", "Lobería", "Maipu", "Mar Chiquita", "Monte", "Necochea",
        "Pila", "Rauch", "San Cayetano", "Tandil"},
    6: {"Adolfo Alsina", "Adolfo Gonzáles Chaves", "Bahia Blanca", "Benito Juarez",
        "Crnel de marina Leonardo Rosales", "Crnel Suarez", "Crnel. Dorrego", "Crnel.Pringles",
        "Daireaux", "Guamini", "Gnral.La Madrid", "La Prida", "Patagones", "Pellegrini", "Puan",
        "Saavedra", "Tornquist", "Tres Arroyos", "Villarino"},
    7: {"25 de Mayo", "Azul", "Bolivar", "Gnral. Alvear", "Olavarría", "Roque Pérez", "Saladillo", "Tapalque"},
    8: {"Isla Martín García", "La Plata"},
}
PBA_NAMES = {
    1: "1.ª Sección Electoral", 2: "2.ª Sección Electoral", 3: "3.ª Sección Electoral", 4: "4.ª Sección Electoral",
    5: "5.ª Sección Electoral", 6: "6.ª Sección Electoral", 7: "7.ª Sección Electoral", 8: "8.ª Sección Electoral",
}

# ---------------------------------------------------------------- carga y disolución de geometría
PKL = os.path.join(HERE, "units_raw.pkl")
if not os.path.exists(PKL):
    pickle.dump(geom60.load(Y), open(PKL, "wb"))
U_raw = pickle.load(open(PKL, "rb"))

# Disolver los 122 polígonos bonaerenses en las 8 Secciones Electorales
sec_lookup = {name: sec for sec, names in PBA_SECCIONES.items() for name in names}
pba_raw = [u for u in U_raw if u["prov"] == "Buenos Aires"]
assert len(pba_raw) == 122 and set(u["name"] for u in pba_raw) == set(sec_lookup), "Mismatch en unidades de PBA 1960"

sec_buckets = defaultdict(list)
for u in pba_raw:
    sec_buckets[sec_lookup[u["name"]]].append(u["geom"])

U = [u for u in U_raw if u["prov"] != "Buenos Aires"]
for sec in range(1, 9):
    # Pequeño cierre morfológico en grados (~150 m) para eliminar rendijas entre partidos de 1960
    dissolved = unary_union([g.buffer(0.0015) for g in sec_buckets[sec]]).buffer(-0.0015)
    U.append(dict(
        prov="Buenos Aires",
        name=PBA_NAMES[sec],
        kind="sección electoral",
        link=None,
        geom=dissolved,
        sec_num=sec,
        n_partidos=len(sec_buckets[sec]),
    ))
U.sort(key=lambda u: (u["prov"], u.get("sec_num", 0), u["name"]))

G_raw = [shapely.transform(u["geom"], proj) for u in U]
G = list(shapely.coverage_simplify(np.array(G_raw, dtype=object), 0.3))
PROVS = sorted(set(u["prov"] for u in U))
prov_geom = {}
for p in PROVS:
    prov_geom[p] = unary_union([G[i].buffer(0.12) for i, u in enumerate(U) if u["prov"] == p]).buffer(-0.12)
country = unary_union(list(prov_geom.values())).buffer(0.1).buffer(-0.1)
prov_geom = {p: g.simplify(0.12) for p, g in prov_geom.items()}
country = clean_outline(country.simplify(0.12))
prov_geom = {p: clean_holes(g, name=p) for p, g in prov_geom.items()}
prov_mini = {p: g.simplify(0.7) for p, g in prov_geom.items()}

# ---------------------------------------------------------------- datos provinciales exactos (Cantón, t. I, pp. 227-232)
# Todas las cifras cierran exactamente con w1963.txt (positivos = 7.651.985; votantes = 9.710.116; inscriptos = 11.356.240)
CANTON_T1 = {
    "Capital Federal": dict(
        P=[
            ("UCR del Pueblo", 421505, "UCRP"), ("UDELPA", 205319, "ARA"), ("PDP", 181498, "ARA"),
            ("UCR Intransigente", 292297, "UCRI"), ("Socialista Argentino", 87091, None),
            ("Demócrata Cristiano", 75401, None), ("Socialista Democrático", 73120, None),
            ("Demócrata Conservador", 32897, "FNPC"), ("Demócrata Conservador Popular", 10480, None),
            ("Del Pueblo", 9371, None), ("Mov. del Frente Nacional", 5343, None),
            ("Laborista", 4769, None), ("De la Justicia Social", 4695, None),
            ("Independiente Nacional", 3226, None), ("Unión Nacional", 2428, None),
            ("Cruzada Acción Nacional", 2354, None), ("Socialista Arg. de Vanguardia", 87, None),
        ], bla=231903, nul=14376, vot=1658160, ins=1842875),
    "Buenos Aires": dict(
        P=[
            ("UCR del Pueblo", 844956, "UCRP"), ("UCR Intransigente", 644237, "UCRI"),
            ("UDELPA", 247839, "ARA"), ("PDP", 167885, "ARA"),
            ("Socialista Democrático", 153198, None), ("Socialista Argentino", 148094, None),
            ("Unión Conservadora", 133199, "FNPC"), ("Demócrata Cristiano", 130389, None),
            ("Social Agrario", 37630, None), ("De la Justicia Social", 17393, None),
            ("Laborista", 14931, None), ("Cruzada Acción Nacional", 13069, None),
            ("Mov. del Frente Nacional", 12782, None), ("Socialista Arg. de Vanguardia", 388, None),
        ], bla=655107, nul=74821, vot=3295918, ins=3752479),
    "Catamarca": dict(
        P=[
            ("UCR del Pueblo", 24455, "UCRP"), ("UCR Intransigente", 10694, "UCRI"),
            ("Demócrata Cristiano", 6292, None), ("UCRI Popular", 5301, None),
            ("UDELPA", 4984, "ARA"), ("Demócrata Conservador", 3732, "FNPC"),
            ("De la Justicia Social", 3481, None), ("Socialista Argentino", 514, None),
            ("Socialista Democrático", 471, None),
        ], bla=10995, nul=2563, vot=73482, ins=91983),
    "Córdoba": dict(
        P=[
            ("UCR del Pueblo", 385946, "UCRP"), ("Demócrata", 70406, "FNPC"),
            ("UCR Intransigente", 61583, "UCRI"), ("UDELPA", 59383, "ARA"),
            ("PDP", 27617, "ARA"), ("Demócrata Cristiano", 34347, None),
            ("Socialista Argentino", 9458, None), ("Mov. del Frente Nacional", 9384, None),
            ("Socialista Democrático", 8496, None), ("Cruzada Acción Nacional", 2370, None),
        ], bla=268130, nul=7583, vot=944703, ins=1083512),
    "Corrientes": dict(
        P=[
            ("UCR Intransigente", 80827, "UCRI"), ("Liberal de Corrientes", 59696, None),
            ("Autonomista de Corrientes", 38907, None), ("UCR del Pueblo", 15164, "UCRP"),
            ("Colorado", 10929, None), ("PDP", 10927, "ARA"),
            ("Demócrata Cristiano", 8952, None), ("Demócrata Autonomista (JRN)", 1337, None),
            ("Mov. del Frente Nacional", 1, None),
        ], bla=13162, nul=334, vot=240236, ins=312115),
    "Chaco": dict(
        P=[
            ("Conservador del Chaco", 68687, "FNPC"), ("UCR del Pueblo", 42362, "UCRP"),
            ("UCR Intransigente", 27806, "UCRI"), ("UDELPA", 11858, "ARA"),
            ("PDP", 10041, "ARA"), ("Socialista del Chaco", 5540, None),
            ("Demócrata Cristiano", 4313, None),
        ], bla=29854, nul=2513, vot=202974, ins=272958),
    "Chubut": dict(
        P=[
            ("UCR del Pueblo", 14932, "UCRP"), ("UCR Intransigente", 6163, "UCRI"),
            ("UDELPA", 5029, "ARA"), ("PDP", 2962, "ARA"),
            ("Demócrata Cristiano", 2845, None),
        ], bla=10472, nul=3787, vot=46190, ins=66897),
    "Entre Ríos": dict(
        P=[
            ("UCR del Pueblo", 112281, "UCRP"), ("UCR Intransigente", 93348, "UCRI"),
            ("Partido Tres Banderas", 41657, "TB"), ("Demócrata Unido", 27459, "FNPC"),
            ("UDELPA", 24451, "ARA"), ("Demócrata Cristiano", 18693, None),
            ("PDP", 10582, "ARA"), ("Socialista Democrático", 4496, None),
            ("Unión Nacional", 2739, None),
        ], bla=42984, nul=12384, vot=391074, ins=476101),
    "Formosa": dict(
        P=[
            ("UCR del Pueblo", 19520, "UCRP"), ("UCR Intransigente", 13559, "UCRI"),
            ("Demócrata Cristiano", 3515, None), ("UDELPA-PDP", 1801, "ARA"),
            ("Socialista Argentino", 1028, None), ("Unión Cívica Formoseña", 945, None),
            ("Demócrata", 821, "FNPC"),
        ], bla=7666, nul=72, vot=48927, ins=64523),
    "Jujuy": dict(
        P=[
            ("UCR Intransigente", 14410, "UCRI"), ("UCR del Pueblo", 5529, "UCRP"),
            ("Demócrata Popular", 5088, "FNPC"), ("UDELPA", 4868, "ARA"),
            ("Demócrata Cristiano", 3779, None), ("Conservador Obrero Provincial", 185, None),
        ], bla=46640, nul=3266, vot=83765, ins=103141),
    "La Pampa": dict(
        P=[
            ("UCR Intransigente", 24256, "UCRI"), ("UCR del Pueblo", 18335, "UCRP"),
            ("UDELPA", 7898, "ARA"), ("Demócrata Cristiano", 5303, None),
        ], bla=24963, nul=224, vot=80979, ins=92964),
    "La Rioja": dict(
        P=[
            ("UCR del Pueblo", 17388, "UCRP"), ("Demócrata Liberal", 7592, "FNPC"),
            ("UCR Intransigente", 6558, "UCRI"), ("De la Justicia Social", 6232, None),
            ("UCR de La Rioja", 2705, None), ("UDELPA", 1394, "ARA"),
            ("Demócrata Cristiano", 1301, None), ("Mov. del Frente Nacional", 753, None),
            ("PDP", 437, "ARA"),
        ], bla=12209, nul=214, vot=56783, ins=70801),
    "Mendoza": dict(
        P=[
            ("Demócrata", 92813, "FNPC"), ("UCR del Pueblo", 78804, "UCRP"),
            ("Partido Tres Banderas", 72277, "TB"), ("Partido Blanco", 66989, "PBL"),
            ("UDELPA", 24646, "ARA"), ("Socialista Argentino", 20405, None),
            ("UCR Intransigente", 11217, "UCRI"), ("Demócrata Cristiano", 6580, None),
            ("PDP", 3216, "ARA"), ("Cruzada Acción Nacional", 245, None),
            ("Demócrata Conservador Popular", 13, None),
        ], bla=25658, nul=1189, vot=404052, ins=453900),
    "Misiones": dict(
        P=[
            ("UCR del Pueblo", 19250, "UCRP"), ("UCR Intransigente", 18785, "UCRI"),
            ("Alianza Misionera (UDELPA-PDP)", 14453, "ARA"), ("Demócrata Cristiano", 7832, None),
            ("Unión Cívica Popular Misionera", 4212, None), ("Socialista", 3943, None),
            ("Coalición (AN y UCT)", 1765, None), ("Liberal de Misiones", 1210, "FNPC"),
        ], bla=18764, nul=5765, vot=95979, ins=132053),
    "Neuquén": dict(
        P=[
            ("Movimiento Popular Neuquino", 20648, "MPN"), ("UCR Intransigente", 6124, "UCRI"),
            ("UCR del Pueblo", 3609, "UCRP"), ("PDP", 2367, "ARA"),
            ("Demócrata Cristiano", 1116, None), ("Demócrata", 822, "FNPC"),
        ], bla=4923, nul=899, vot=40508, ins=50727),
    "Río Negro": dict(
        P=[
            ("UCR del Pueblo", 14646, "UCRP"), ("UCR Intransigente", 12576, "UCRI"),
            ("PDP", 7111, "ARA"), ("Demócrata Cristiano", 6284, None),
            ("Demócrata", 3906, "FNPC"),
        ], bla=22807, nul=873, vot=68203, ins=92366),
    "Salta": dict(
        P=[
            ("Mov. Federal Democrático", 42116, "MFD"), ("UCR del Pueblo", 23054, "UCRP"),
            ("Unión Provincial", 15474, "FNPC"), ("UCR Intransigente", 7930, "UCRI"),
            ("Demócrata Cristiano", 3897, None), ("Cruzada Acción Nacional", 613, None),
        ], bla=62620, nul=503, vot=156207, ins=203650),
    "San Juan": dict(
        P=[
            ("UCR Bloquista", 46088, "UCRB"), ("Cruzada Renovadora", 31718, "UCCR"),
            ("UCR del Pueblo", 30835, "UCRP"), ("Concentración Demócrata", 6028, None),
            ("UDELPA", 5086, "ARA"), ("Demócrata Cristiano", 4104, None),
            ("UCR Intransigente", 3173, "UCRI"), ("Laborista", 860, None),
            ("Cruzada Acción Nacional", 681, None), ("Unión Nacional", 277, None),
            ("Partido Tres Banderas", 7, "TB"),
        ], bla=27334, nul=7242, vot=163433, ins=186349),
    "San Luis": dict(
        P=[
            ("Demócrata Liberal", 27952, "FNPC"), ("UCR Intransigente", 17816, "UCRI"),
            ("UCR del Pueblo", 8121, "UCRP"), ("De la Justicia Social", 2362, None),
            ("Demócrata Cristiano", 1810, None), ("Socialista Argentino", 749, None),
            ("Socialista Democrático", 671, None),
        ], bla=18715, nul=7918, vot=86114, ins=103782),
    "Santa Cruz": dict(
        P=[
            ("UCR del Pueblo", 3220, "UCRP"), ("UCR Intransigente", 2554, "UCRI"),
            ("UDELPA", 1901, "ARA"), ("De la Justicia Social", 809, None),
            ("Demócrata Cristiano", 665, None),
        ], bla=3766, nul=687, vot=13602, ins=19688),
    "Santa Fe": dict(
        P=[
            ("UCR del Pueblo", 234801, "UCRP"), ("PDP", 186314, "ARA"),
            ("UCR Intransigente", 179479, "UCRI"), ("UDELPA", 84681, "ARA"),
            ("Demócrata Cristiano", 64527, None), ("Demócrata", 13808, "FNPC"),
            ("Unión Nacional", 13003, None), ("De la Justicia Social", 11878, None),
            ("Socialista Democrático", 11637, None), ("Socialista Argentino", 11517, None),
            ("Independiente Nacional", 3519, None), ("Mov. del Frente Nacional", 340, None),
        ], bla=225242, nul=8917, vot=1049663, ins=1178224),
    "Santiago del Estero": dict(
        P=[
            ("UCR del Pueblo", 66177, "UCRP"), ("Partido Provincial", 16086, None),
            ("UDELPA", 13631, "ARA"), ("Demócrata Cristiano", 10458, None),
            ("UCR Intransigente", 9252, "UCRI"), ("De la Justicia Social", 8557, None),
            ("Azul y Blanco", 3993, None), ("Partido Blanco", 3871, "PBL"),
            ("Demócrata", 2685, "FNPC"), ("Cruzada Acción Nacional", 1082, None),
        ], bla=36882, nul=14639, vot=187313, ins=289204),
    "Tucumán": dict(
        P=[
            ("UCR Intransigente", 48358, "UCRI"), ("UCR del Pueblo", 36174, "UCRP"),
            ("Demócrata Cristiano", 32420, None), ("De la Justicia Social", 27895, None),
            ("UDELPA", 23893, "ARA"), ("Defensa Provincial Bandera Blanca", 23437, None),
            ("Unión Nacional", 12283, None), ("Mov. del Frente Nacional", 11561, None),
            ("PDP", 8524, "ARA"), ("Socialista Democrático", 6698, None),
            ("Demócrata Liberal", 3228, "FNPC"), ("Cruzada Acción Nacional", 814, None),
        ], bla=83639, nul=2927, vot=321851, ins=415948),
}

# ---------------------------------------------------------------- lectura de fuentes subprovinciales
# 1. Capital Federal (Cantón & Jorrat CD, 20 circunscripciones)
CF_PARTIES = {
    "UCR DEL PUEBLO": ("UCR del Pueblo", "UCRP"),
    "UCR INTRANSIGENTE": ("UCR Intransigente", "UCRI"),
    "UNIÓN DEL PUEBLO ARGENTINO": ("UDELPA", "ARA"),
    "DEMÓCRATA PROGRESISTA": ("PDP", "ARA"),
    "DEMÓCRATA CONSERVADOR DE LA CAPITAL": ("Demócrata Conservador", "FNPC"),
    "SOCIALISTA ARGENTINO (CASA DEL PUEBLO)": ("Socialista Argentino", None),
    "SOCIALISTA DEMOCRÁTICO": ("Socialista Democrático", None),
    "DEMÓCRATA CRISTIANO": ("Demócrata Cristiano", None),
    "PARTIDO DEL PUEBLO": ("Del Pueblo", None),
    "SOCIALISTA ARGENTINO DE VANGUARDIA": ("Socialista Arg. de Vanguardia", None),
    "MOV. DEL FRENTE NACIONAL": ("Mov. del Frente Nacional", None),
    "CRUZADA ACCIÓN NACIONAL": ("Cruzada Acción Nacional", None),
    "DEMÓCRATA CONSERVADOR POPULAR": ("Demócrata Conservador Popular", None),
    "DE LA JUSTICIA SOCIAL": ("De la Justicia Social", None),
    "INDEPENDIENTE NACIONAL": ("Independiente Nacional", None),
    "LABORISTA": ("Laborista", None),
    "UNIÓN FEDERAL": ("Unión Federal", None),
    "UNIÓN NACIONAL": ("Unión Nacional", None),
}
cf_data = defaultdict(lambda: dict(parties=[], bla=0, nul=0, ins=0, vot=0))
with open(CD_CSV, encoding="utf8") as f:
    for r in csv.DictReader(f):
        if r["archivo"] != "(69) CF1963PRAS.XLS":
            continue
        cnum = int(r["unidad_num"])
        col = r["columna"].strip()
        v = int(float(r["valor"]))
        rec = cf_data[cnum]
        rec["unit_name"] = r["unidad"].strip()
        if col == "INSCRIPTOS":
            rec["ins"] = v
        elif col == "VOTANTES":
            rec["vot"] = v
        elif col == "BLANCO":
            rec["bla"] = v
        elif col == "NULOS":
            rec["nul"] = v
        elif col in CF_PARTIES:
            pname, bloc = CF_PARTIES[col]
            if v > 0:
                rec["parties"].append((pname, v, bloc))
        else:
            raise ValueError(f"Columna CF desconocida: {col}")

# 2. Buenos Aires (8 Secciones Electorales, Electores provinciales del 7-jul-1963)
PBA_PARTIES = {
    "U.C.R. del Pueblo": ("UCR del Pueblo", "UCRP"),
    "U.C.R. Intransigente": ("UCR Intransigente", "UCRI"),
    "Unión del Pueblo Argentino": ("UDELPA", "ARA"),
    "Partido Demócrata Progresista": ("PDP", "ARA"),
    "Unión Conservadora": ("Unión Conservadora", "FNPC"),
    "Partido Demócrata Cristiano": ("Demócrata Cristiano", None),
    "Partido Socialista Argentino - (Casa del Pueblo)": ("Socialista Argentino", None),
    "Partido Socialista Democrático": ("Socialista Democrático", None),
    "Partido del Pueblo": ("Del Pueblo", None),
    "Partido Social Agrario": ("Social Agrario", None),
    "Partido de la Justicia Social": ("De la Justicia Social", None),
    "Movimiento del Frente Nacional": ("Mov. del Frente Nacional", None),
    "Cruzada Acción Nacional": ("Cruzada Acción Nacional", None),
}
pba_data = defaultdict(lambda: dict(parties=[], bla=0, nul=0, ins=None, vot=None, bancas=""))
with open(os.path.join(MDIR, "pba_1963_secciones.csv"), encoding="utf8") as f:
    for r in csv.DictReader(f):
        if r["cargo_categoria"] != "Electores":
            continue
        sec = int(r["seccion_numero"])
        rec = pba_data[sec]
        rec["bancas"] = r["bancas_a_elegir"]
        if r["tipo_valor"] == "numero":
            pname, bloc = PBA_PARTIES[r["rubro"].strip()]
            v = int(r["votos_num"])
            if v > 0:
                rec["parties"].append((pname, v, bloc))
        elif r["tipo_valor"] == "resumen":
            rub = r["rubro"].strip()
            if rub == "EN BLANCO":
                rec["bla"] = int(r["votos_num"])
            elif rub == "VOTOS_ANULADOS":
                rec["nul"] = int(r["votos_num"])
            elif rub == "TOTAL_VOTOS_EMITIDOS":
                rec["vot"] = int(r["votos_num"])

# 3. Mendoza (18 departamentos, Electores de Presidente y Vice, exp. 38-D-1963)
MZA_PARTIES = {
    "Unión Cívica Radical del Pueblo": ("UCR del Pueblo", "UCRP"),
    "Unión Cívica Radical Intransigente": ("UCR Intransigente", "UCRI"),
    "Unión del Pueblo Argentino": ("UDELPA", "ARA"),
    "Partido Demócrata Progresista": ("PDP", "ARA"),
    "Partido Demócrata": ("Demócrata", "FNPC"),
    "Partido Tres Banderas": ("Partido Tres Banderas", "TB"),
    "Partido Blanco": ("Partido Blanco", "PBL"),
    "Partido Socialista Argentino": ("Socialista Argentino", None),
    "Partido Demócrata Cristiano": ("Demócrata Cristiano", None),
    "Partido Cruzada Acción Nacional": ("Cruzada Acción Nacional", None),
    "Partido Demócrata Conservador Popular": ("Demócrata Conservador Popular", None),
}
MZA_ALIAS = {"LUJAN": "Lujan de Cuyo", "MALARGUE": "Malargue", "GENERAL ALVEAR": "Gnral. Alvear"}
mza_data = defaultdict(lambda: dict(parties=[], bla=0, nul=0, ins=None, vot=None))
with open(os.path.join(MDIR, "mendoza_1963_departamentos.csv"), encoding="utf8") as f:
    agg = defaultdict(lambda: defaultdict(int))
    for r in csv.DictReader(f):
        if r["cargo"] != "Electores de Presidente y Vice":
            continue
        dep = MZA_ALIAS.get(r["departamento"].strip(), r["departamento"].strip())
        pname, bloc = MZA_PARTIES[r["partido_norm"].strip()]
        agg[norm(dep)][(pname, bloc)] += int(r["T"])
    for k, pm in agg.items():
        mza_data[k]["parties"] = [(pn, v, bl) for (pn, bl), v in pm.items() if v > 0]

# 4. San Juan (19 departamentos, Electores de Presidente y Vicepresidente, exp. 13-OV-1963)
SJ_PARTIES = {
    "UNION CIVICA RADICAL BLOQUISTA": ("UCR Bloquista", "UCRB"),
    "UNION CIVICA CRUZADA RENOVADORA": ("Cruzada Renovadora", "UCCR"),
    "UNION CIVICA RADICAL DEL PUEBLO": ("UCR del Pueblo", "UCRP"),
    "CONCENTRACION DEMOCRATA": ("Concentración Demócrata", None),
    "UNION DEL PUEBLO ARGENTINO": ("UDELPA", "ARA"),
    "DEMOCRATA CRISTIANO": ("Demócrata Cristiano", None),
    "UNION CIVICA RADICAL INTRANSIGENTE": ("UCR Intransigente", "UCRI"),
    "LABORISTA": ("Laborista", None),
    "CRUZADA ACCION NACIONAL": ("Cruzada Acción Nacional", None),
    "UNION NACIONAL": ("Unión Nacional", None),
    "TRES BANDERAS": ("Partido Tres Banderas", "TB"),
    "DEMOCRATA - CONSERVADOR POPULAR": ("Demócrata Conservador Popular", None),
    "UNION POPULAR": ("Unión Popular", None),
}
sj_data = defaultdict(lambda: dict(parties=[], bla=0, nul=0, ins=None, vot=None))
with open(os.path.join(MDIR, "sanjuan_1963_departamentos_y_secciones.csv"), encoding="utf8") as f:
    for r in csv.DictReader(f):
        if r["cargo"] != "Electores de Presidente y Vicepresidente" or r["tipo_unidad"] != "departamento":
            continue
        k = norm(r["unidad"])
        pname, bloc = SJ_PARTIES[r["partido"].strip()]
        v = int(r["votos"])
        if v > 0:
            sj_data[k]["parties"].append((pname, v, bloc))

# 5. Santa Fe -> Departamento Rosario (El Litoral, 22-jul-1963, p. 4)
ROS_PARTIES = {
    "UCR del P.": ("UCR del Pueblo", "UCRP"),
    "Dem. Progr.": ("PDP", "ARA"),
    "UDELPA": ("UDELPA", "ARA"),
    "Dem. Crist.": ("Demócrata Cristiano", None),
    "UCRI": ("UCR Intransigente", "UCRI"),
    "U. Nacional": ("Unión Nacional", None),
    "Just. Social": ("De la Justicia Social", None),
    "Soc. Argent.": ("Socialista Argentino", None),
    "P. Demóc.": ("Demócrata", "FNPC"),
    "Soc. Democ.": ("Socialista Democrático", None),
    "Ind. Nacion.": ("Independiente Nacional", None),
    "M. Fte. Nac.": ("Mov. del Frente Nacional", None),
}
ros_data = dict(parties=[], bla=0, nul=0, ins=None, vot=None)
with open(os.path.join(MDIR, "santafe_rosario_1963_litoral.csv"), encoding="utf8") as f:
    for r in csv.DictReader(f):
        if r["cargo"] != "Electores de Presidente" or "Rosario" not in r["ambito"]:
            continue
        rub = r["partido_o_rubro"].strip()
        vstr = r["votos"].strip()
        if not vstr:
            continue
        v = int(vstr)
        if rub == "En Blanco":
            ros_data["bla"] = v
        elif rub == "Anulados":
            ros_data["nul"] = v
        else:
            pname, bloc = ROS_PARTIES[rub]
            if v > 0:
                ros_data["parties"].append((pname, v, bloc))
ros_data["vot"] = sum(v for _, v, _ in ros_data["parties"]) + ros_data["bla"] + ros_data["nul"]

# ---------------------------------------------------------------- construcción de fichas y unidades
PCODE = {}


def pcode(name, bloc):
    k = (name, bloc)
    if k not in PCODE:
        PCODE[k] = "P_%d" % len(PCODE)
    return PCODE[k]


CAND = {b: {k: v for k, v in cfg.items() if k != "img"} for b, cfg in CAND_CFG.items()}


def competidores(parties):
    out = {}
    for n, v, b in parties:
        key = b if b else ("~" + n)
        out[key] = out.get(key, 0) + v
    return out


def rec_from(parties, bla=0, nul=0, ins=None, vot=None, extra=None, part_override=None):
    pos = sum(v for _, v, _ in parties)
    if pos <= 0:
        return None
    lines = [[pcode(n, b), int(v), round(100 * v / pos, 2)] for n, v, b in sorted(parties, key=lambda x: -x[1]) if v > 0]
    E = pos + bla + nul
    if bla:
        lines.append(["P_BLA", int(bla), round(100 * bla / E, 2)])
    if nul:
        lines.append(["P_NUL", int(nul), round(100 * nul / E, 2)])
    met = []
    if ins:
        met.append(["Inscriptos", fmt_n(ins)])
    if vot:
        met.append(["Votantes", fmt_n(vot)])
    if part_override is not None:
        met.append(["Participación", fmt_p(part_override) + " %"])
    elif ins and vot and vot <= ins:
        met.append(["Participación", fmt_p(100 * vot / ins) + " %"])
    met.append(["Votos positivos", fmt_n(pos)])
    comp = competidores(parties)
    w = max(comp, key=comp.get)
    assert w in BLOCS, (w, parties[:4])
    rec = dict(lines=lines, metrics=met, w=w, q=round(100 * comp[w] / pos, 2))
    if extra:
        rec["note"] = extra
    return rec


def bloc_map(parties):
    bl = {}
    for _, v, b in parties:
        if b:
            bl[b] = bl.get(b, 0) + v
    return bl


SOLID_PROVS = sorted(p for p in CANTON_T1 if p not in ("Capital Federal", "Buenos Aires", "Mendoza", "San Juan"))
assert len(SOLID_PROVS) == 19  # 18 completas + Santa Fe (con solidExcept en Rosario)

SOLID_SRC_NOTE = {
    p: (
        "Sin desglose departamental completo: datos provinciales del Ministerio del Interior / Cantón (t. I, pp. 227-232) y Wikipedia."
        if p != "Santa Fe" else
        "Sin detalle departamental para el resto de la provincia (totales provinciales de Cantón, t. I / El Litoral); el Departamento Rosario se muestra con su escrutinio propio."
    )
    for p in SOLID_PROVS
}

AN, unit_rec, disp = {}, {}, {}
MALV = {i for i, u in enumerate(U) if u["name"] == "Islas Malvinas"}
SOLID_EXCEPT = []

for i, u in enumerate(U):
    p = u["prov"]
    if i in MALV:
        unit_rec[i] = dict(lines=[], metrics=[], fill=GREY_MAL,
                           note="Sin dato: islas bajo administración británica (se muestran en gris).")
        continue
    if p == "Tierra del Fuego":
        unit_rec[i] = dict(lines=[], fill=GREY_NE, note=TDF_NOTE)
        continue
    if p == "Capital Federal":
        cnum = int(u["name"].split()[1])
        d = cf_data[cnum]
        disp[i] = "Circunscripción %d · %s" % (cnum, d["unit_name"])
        unit_rec[i] = rec_from(
            d["parties"], d["bla"], d["nul"], d["ins"], d["vot"],
            extra="CD de Cantón y Jorrat, «Elecciones en la ciudad» (t. III, CF1963PRAS)."
        )
        AN[i] = dict(pos=sum(v for _, v, _ in d["parties"]), bloc=bloc_map(d["parties"]), ins=d["ins"], vot=d["vot"])
    elif p == "Buenos Aires":
        sec = u["sec_num"]
        d = pba_data[sec]
        nota_pba = (
            "Sección Electoral %d.ª (%d partidos de 1960). Escrutinio de la Junta Electoral bonaerense para "
            "Electores provinciales (7 de julio de 1963, %s bancas), categoría disponible por sección con idéntico total emitido provincial (3.295.918)."
            % (sec, u["n_partidos"], d["bancas"])
        )
        unit_rec[i] = rec_from(d["parties"], d["bla"], d["nul"], None, d["vot"], extra=nota_pba)
        AN[i] = dict(pos=sum(v for _, v, _ in d["parties"]), bloc=bloc_map(d["parties"]), ins=None, vot=d["vot"])
    elif p == "Mendoza":
        d = mza_data[norm(u["name"])]
        assert d["parties"], f"Sin datos Mendoza: {u['name']}"
        nota_mza = (
            "Acta de la Junta Electoral de Mendoza (exp. 38-D-1963): votos positivos de Electores de Presidente y Vice "
            "(cierre provincial exacto = 377.205). Los blancos departamentales del acta (18.596) corresponden a otra categoría y no se incluyen."
        )
        unit_rec[i] = rec_from(d["parties"], 0, 0, None, None, extra=nota_mza)
        AN[i] = dict(pos=sum(v for _, v, _ in d["parties"]), bloc=bloc_map(d["parties"]), ins=None, vot=None)
    elif p == "San Juan":
        d = sj_data[norm(u["name"])]
        assert d["parties"], f"Sin datos San Juan: {u['name']}"
        nota_sj = "Acta de la Junta Electoral de San Juan (exp. 13-OV-1963): votos positivos de Electores de Presidente y Vicepresidente, sin desglose departamental de blancos ni anulados."
        unit_rec[i] = rec_from(d["parties"], 0, 0, None, None, extra=nota_sj)
        AN[i] = dict(pos=sum(v for _, v, _ in d["parties"]), bloc=bloc_map(d["parties"]), ins=None, vot=None)
    elif p == "Santa Fe" and u["name"] == "Rosario":
        SOLID_EXCEPT.append(i)
        nota_ros = "Departamento Rosario: escrutinio de Electores de Presidente publicado en El Litoral (22 de julio de 1963, p. 4); el resto de Santa Fe se muestra en color sólido con el total provincial."
        unit_rec[i] = rec_from(ros_data["parties"], ros_data["bla"], ros_data["nul"], None, ros_data["vot"], extra=nota_ros)
        AN[i] = dict(pos=sum(v for _, v, _ in ros_data["parties"]), bloc=bloc_map(ros_data["parties"]), ins=None, vot=ros_data["vot"])
    else:
        assert p in SOLID_PROVS, (p, u["name"])
        unit_rec[i] = None

# ---------------------------------------------------------------- provincias (para mini-mapa y sólidas)
prov_rec, prov_an = {}, {}
for p in PROVS:
    if p == "Tierra del Fuego":
        prov_rec[p] = dict(lines=[], fill=GREY_NE, note=TDF_NOTE)
        continue
    if p == "Capital Federal":
        agg = defaultdict(int)
        bla = nul = ins = vot = 0
        for d in cf_data.values():
            for n, v, b in d["parties"]:
                agg[(n, b)] += v
            bla += d["bla"]; nul += d["nul"]; ins += d["ins"]; vot += d["vot"]
        pl = [(n, v, b) for (n, b), v in agg.items()]
        nota_cf = (
            "Suma de las 20 circunscripciones de la Capital Federal (CD de Cantón y Jorrat, «Elecciones en la ciudad», t. III). "
            "Cantón (t. I, p. 227) y la Wikipedia reúnen «Capital Federal y Tierra del Fuego» con 1.658.160 votos totales."
        )
        prov_rec[p] = rec_from(pl, bla, nul, ins, vot, extra=nota_cf)
        prov_an[p] = dict(pos=sum(v for _, v, _ in pl), bloc=bloc_map(pl), ins=ins, vot=vot)
        continue
    t1 = CANTON_T1[p]
    extra_p = SOLID_SRC_NOTE.get(p)
    if p == "Buenos Aires":
        extra_p = (
            "Total provincial de Electores de Presidente y Vice (Cantón, t. I, p. 227 / Wikipedia; exp. 4-OV-1963). "
            "En el mapa provincial las 8 secciones muestran los votos de Electores provinciales del mismo 7 de julio de 1963 (3.295.918 emitidos)."
        )
    elif p == "Mendoza":
        extra_p = "Totales provinciales de Cantón (t. I, pp. 227-232) y Wikipedia. El mapa departamental proviene del exp. 38-D-1963."
    elif p == "San Juan":
        extra_p = "Totales provinciales de Cantón (t. I, pp. 230-232) y Wikipedia. El mapa departamental proviene del exp. 13-OV-1963."
    prov_rec[p] = rec_from(t1["P"], t1["bla"], t1["nul"], t1["ins"], t1["vot"], extra=extra_p)
    prov_an[p] = dict(pos=sum(v for _, v, _ in t1["P"]), bloc=bloc_map(t1["P"]), ins=t1["ins"], vot=t1["vot"])

for i in range(len(U)):
    if unit_rec[i] is None:
        r = dict(prov_rec[U[i]["prov"]])
        r["note"] = "Sin detalle departamental. " + SOLID_SRC_NOTE[U[i]["prov"]]
        unit_rec[i] = r

json.dump(
    [dict(prov=U[i]["prov"], unidad=U[i]["name"],
          estado="beige" if r.get("fill") == GREY_SD else "sólido", nota=r.get("note"))
     for i, r in unit_rec.items() if r.get("fill") == GREY_SD or (U[i]["prov"] in SOLID_PROVS and i not in SOLID_EXCEPT)],
    open(os.path.join(HERE, "faltantes_1963.json"), "w", encoding="utf8"),
    ensure_ascii=False, indent=1
)

for (n, b), code in PCODE.items():
    CAND[code] = dict(n=n, base=CAND_CFG[b]["base"] if b in CAND_CFG else "#9a9a9a", minor=True)
CAND["P_BLA"] = dict(n="En blanco", base="#c9c9c9", minor=True)
CAND["P_NUL"] = dict(n="Anulados", base="#b0b0b0", minor=True)


# ---------------------------------------------------------------- logos embebidos
def _logo(fn):
    path = os.path.join(LOGOS, fn)
    if fn.endswith(".svg"):
        t = open(path, encoding="utf8").read()
        t = re.sub(r"<metadata.*?</metadata>", "", t, flags=re.S)
        t = re.sub(r"<!--.*?-->", "", t, flags=re.S)
        m = re.search(r'viewBox="\s*([-\d.]+)[ ,]+([-\d.]+)[ ,]+([-\d.]+)[ ,]+([-\d.]+)', t)
        ar = float(m.group(3)) / float(m.group(4)) if m else 1.0
        return dict(img="data:image/svg+xml;base64," + base64.b64encode(t.encode("utf8")).decode(), ar=ar)
    from PIL import Image
    im = Image.open(path).convert("RGBA")
    bb = im.getchannel("A").getbbox()
    if bb:
        im = im.crop(bb)
    s = 320 / max(im.size)
    im = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS)
    b = io.BytesIO()
    im.save(b, "PNG", optimize=True)
    return dict(img="data:image/png;base64," + base64.b64encode(b.getvalue()).decode(), ar=im.width / im.height)


for b, cfg in CAND_CFG.items():
    if cfg.get("img"):
        CAND[b].update(_logo(cfg["img"]))
        if CAND[b]["ar"] > 1.6:
            CAND[b]["bl"] = 0.62

# ---------------------------------------------------------------- nacional (Wikipedia) + auditoría vs base local
W = json.load(open(WIKI_JSON, encoding="utf8"))
pos_nat = W["positivos"]
cands = [dict(code=b["code"], votes=b["votes"], pct=round(100 * b["votes"] / pos_nat, 2)) for b in W["bloques_mapa"]]
otros_nat = pos_nat - sum(b["votes"] for b in W["bloques_mapa"])
assert otros_nat == W["otros_positivos_sin_victoria_territorial"]
slices = [dict(code=b["code"], v=b["votes"]) for b in W["bloques_mapa"]] + [
    dict(fill="#717274", v=otros_nat)
]
assert sum(s["v"] for s in slices) == pos_nat
NAT_MET = [
    ["Inscriptos", fmt_n(W["inscriptos"])],
    ["Votantes", fmt_n(W["votantes"])],
    ["Participación", fmt_p(W["participacion"]) + " %"],
    ["Votos positivos", fmt_n(pos_nat)],
    ["En blanco", fmt_n(W["blancos"])],
    ["Anulados", fmt_n(W["anulados"])],
]
NAT = dict(cands=cands, slices=slices, partp=W["participacion"], metrics=NAT_MET)

# Auditoría base mapeada vs Wikipedia
wins = {}
base_bloc = defaultdict(int)
for i, r in unit_rec.items():
    if r.get("w"):
        wins[r["w"]] = wins.get(r["w"], 0) + 1
    if i in AN:
        for b, v in AN[i]["bloc"].items():
            base_bloc[b] += v
for p in SOLID_PROVS:
    for _, v, b in CANTON_T1[p]["P"]:
        if b:
            if p == "Santa Fe":
                # Restar Rosario de la suma de Santa Fe sólida (ya sumado vía AN[rosario])
                pass
            else:
                base_bloc[b] += v
# Sumar Santa Fe sólida + provincias detalladas
sf_rest_bloc = {b: v - AN[SOLID_EXCEPT[0]]["bloc"].get(b, 0) for b, v in prov_an["Santa Fe"]["bloc"].items()}
for b, v in sf_rest_bloc.items():
    base_bloc[b] += v

print("1963 unidades ganadas por bloque:", wins, file=sys.stderr)
print("1963 cobertura: CF(20)+PBA(8 sec)+MZA(18)+SJ(19)+Rosario(1)=66 unidades subprovinciales + 18 sólidas + SF resto", file=sys.stderr)
print("1963 bloques mapa (base híbrida) vs Wikipedia:", {b: (base_bloc[b], next(x["votes"] for x in W["bloques_mapa"] if x["code"] == b)) for b in BLOCS}, file=sys.stderr)
assert set(wins) == set(BLOCS), (wins, BLOCS)

NOTE = (
    "Resultados nacionales de Wikipedia («Elecciones presidenciales de Argentina de 1963», rev. %d). "
    "Mapa híbrido: Capital Federal según CD de Cantón y Jorrat (t. III, CF1963PRAS); Buenos Aires disuelta en las 8 secciones electorales "
    "(Electores provinciales del mismo 7 de julio, Junta Electoral); Mendoza (exp. 38-D-1963); San Juan (exp. 13-OV-1963); "
    "Dpto. Rosario según El Litoral (22-jul-1963); resto en color sólido con cifras de Cantón (t. I, pp. 227-232). Geometría: departamentos de 1960."
    % W["revid"]
)


# ---------------------------------------------------------------- construcción de modos
def mix(hexc, t):
    c = [int(hexc[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02x%02x%02x" % tuple(round(255 + (c[k] - 255) * t) for k in range(3))


def stops_for(base, edges):
    ts = [0.12 + 0.88 * i / (len(edges) - 1) for i in range(len(edges))]
    return [mix(base, t) for t in ts], ["%d%%" % e for e in edges[:-1]] + ["+%d%%" % edges[-1]]


def bin_of(p, edges):
    i = 0
    while i + 1 < len(edges) and p >= edges[i + 1]:
        i += 1
    return i


def mode_choropleth(fn, base, edges, title, keys):
    cols, labels = stops_for(base, edges)
    units = []
    for i in range(len(U)):
        r = unit_rec[i]
        a = AN.get(i)
        v = fn(a) if a else None
        nr = {k: x for k, x in r.items() if k not in ("w", "q", "fill")}
        if v is not None:
            nr["fill"] = cols[bin_of(v, edges)]
        elif a:
            nr["fill"] = GREY_PAD
        else:
            nr["fill"] = r.get("fill", GREY_N)
        if U[i]["prov"] in SOLID_PROVS and i not in SOLID_EXCEPT:
            pv = fn(prov_an[U[i]["prov"]])
            nr["fill"] = cols[bin_of(pv, edges)] if pv is not None else GREY_PAD
        units.append(nr)
    prov = {}
    for p, r in prov_rec.items():
        nr = {k: x for k, x in r.items() if k not in ("w", "q", "fill")}
        v = fn(prov_an[p]) if p in prov_an else None
        nr["fill"] = cols[bin_of(v, edges)] if v is not None else r.get("fill", GREY_PAD)
        prov[p] = nr
    return units, prov, dict(title=title, stops=[[c, l] for c, l in zip(cols, labels)], bars=False, keys=keys)


MODES = [dict(id="gan", tile="GANÓ", note=NOTE, units=[unit_rec[i] for i in range(len(U))], prov=prov_rec, national=NAT, legend=dict(keys=KEYS))]
for mid, tile, b, base, edges, title in CHORO_MODES:
    un, pv, lg = mode_choropleth(lambda a, b=b: 100 * a["bloc"].get(b, 0) / a["pos"] if a["pos"] else None, base, edges, title, KEYS)
    MODES.append(dict(id=mid, tile=tile, note=NOTE, units=un, prov=pv, national=NAT, legend=lg))

_par = lambda a: a.get("part") if a.get("part") else ((100 * a["vot"] / a["ins"]) if (a.get("ins") and a.get("vot") and a["vot"] <= a["ins"]) else None)
un, pv, lg = mode_choropleth(_par, "#2a6f97", [0, 70, 75, 80, 85, 90, 95], "Participación (votantes / inscriptos)",
                             KEYS + [[GREY_PAD, "Sin padrón por unidad en la fuente"]])
MODES.append(dict(id="par", tile="PART", note=NOTE, units=un, prov=pv, national=NAT, legend=lg))

for _m in MODES:
    for _i in MALV:
        _m["units"][_i] = dict(unit_rec[_i])

# ---------------------------------------------------------------- SVG
body = []
for i, u in enumerate(U):
    body.append('<path class="d" data-i="%d" d="%s"%s/>' % (i, geom_d(G[i]), ' style="stroke:#1b1b1b;stroke-width:1px"' if i in MALV else ""))
cap_idx = [i for i, u in enumerate(U) if u["prov"] == "Capital Federal"]
for i in cap_idx:
    body.append('<path class="dc" data-i="%d" d="%s"/>' % (i, geom_d(shapely.simplify(G_raw[i], 0.01))))
for p in PROVS:
    body.append('<path class="pb" data-prov="%s" d="%s"/>' % (p, line_d(prov_geom[p].boundary)))
body.append('<path class="out" d="%s"/>' % line_d(country.boundary))
for txt, lon, lat, rot in (("BOLIVIA", -65.2, -21.55, 0), ("PARAGUAY", -59.3, -22.05, 0), ("BRASIL", -53.2, -25.2, 0),
                           ("URUGUAY", -56.0, -32.2, 0), ("CHILE", -73.9, -39.0, -90)):
    x, y = ll(lon, lat)
    body.append('<text class="cn" x="%s" y="%s" text-anchor="middle"%s>%s</text>' %
                (f2(x), f2(y), (' transform="rotate(%d %s %s)"' % (rot, f2(x), f2(y))) if rot else "", txt))


def bbox_of(idx):
    return shapely.total_bounds([G_raw[i] for i in idx])


def window(b, aspect, pad=0.07):
    x0, y0, x1, y1 = b
    ww, hh = (x1 - x0) * (1 + 2 * pad), (y1 - y0) * (1 + 2 * pad)
    if ww / hh < aspect:
        ww = hh * aspect
    else:
        hh = ww / aspect
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    return [round(mx - ww / 2, 2), round(my - hh / 2, 2), round(ww, 2), round(hh, 2)]


tuc = [i for i, u in enumerate(U) if u["prov"] == "Tucumán"]
caba_b = bbox_of(cap_idx)
cx, cy = (caba_b[0] + caba_b[2]) / 2, (caba_b[1] + caba_b[3]) / 2
gba_w = 62.0
X99 = insets99.build(U, G_raw, window, bbox_of, style95=True, chaco_names={"San Fernando"})
body.append(X99["ant_body"])
INSETS = [
    dict(id="tuc", label="Tucumán", f=[450, 300, 200, 185], win=window(bbox_of(tuc), 200 / 185), show=["d", "pb"], sd=2.6, sp=3.4),
    X99["sj"], X99["mza"], X99["res"],
    dict(id="gba", label="Área Metropolitana de Buenos Aires", f=[1247, 785, 647, 320],
         win=[round(cx - gba_w * 0.42, 2), round(cy - gba_w / (647 / 320) * 0.5, 2), gba_w, round(gba_w / (647 / 320), 2)],
         show=["d", "pb", "out"], sd=1.9, sp=3.0, so=2.6),
    X99["ant"],
    dict(id="caba", label="Capital Federal", f=[1632, 1187, 191, 232], win=window(caba_b, 191 / 232, 0.05),
         show=["dc"], sd=3, fit="meet", noframe=True, lx=1728, noclip=True, so=2.6),
]
marks = [("tuc", INSETS[0]["win"]), ("gba", INSETS[4]["win"])] + X99["marks"]
for _, w in marks:
    body.append('<rect class="mk" x="%s" y="%s" width="%s" height="%s"/>' % tuple(f2(v) for v in w))

KPV = 0.2669
bx0, by0, bx1, by1 = shapely.total_bounds([prov_geom[p] for p in PROVS])
pv_tx, pv_ty = 182 - KPV * (bx0 + bx1) / 2, 600 - KPV * by0
pv = ['<g>']
for p in PROVS:
    pv.append('<path class="pf" data-prov="%s" d="%s"/>' % (p, geom_d(prov_mini[p])))
for _i in MALV:
    pv.append('<path class="pfm" style="fill:#a9a9a9;stroke:#a9a9a9;stroke-width:5px;stroke-linejoin:round" d="%s"/>' % geom_d(G[_i]))
pv.append("</g>")

# ---------------------------------------------------------------- dataset y plantilla HTML
ds = dict(
    slug="elecciones_1963", locale="es-AR", country="Argentina",
    title="Elecciones presidenciales de Argentina de", year="1963",
    labels=dict(pie1="Proporción sobre votos positivos"), exterior=False, candidates=CAND,
    sets={"1": dict(label="1963", subtitle="Varias fuentes · deptos. de 1960")},
    modes=MODES, insets=INSETS, solid=sorted(SOLID_PROVS), solidExcept=sorted(SOLID_EXCEPT),
    territories=[dict(n=disp.get(i, u["name"]), p=u["prov"], k=u["kind"]) for i, u in enumerate(U)],
)
json.dump(ds, open(os.path.join(HERE, "dataset_1963.json"), "w", encoding="utf8"), ensure_ascii=False)

tpl = open(TEMPLATE_SRC, encoding="utf8").read()


def sub(old, new, count=1):
    global tpl
    assert tpl.count(old) == count, (old, tpl.count(old))
    tpl = tpl.replace(old, new)


sub("<title>Atlas electoral</title>", "<title>Elecciones presidenciales 1963</title>")
sub('style="--v-d:inline;--v-dc:inline;--v-pb:inline;--sd:1.5px;--sp:3px;--so:3.2px"',
    'style="--v-d:inline;--v-pb:inline;--v-out:inline;--v-cn:inline;--sd:1.5px;--sp:3px;--so:3.2px"')
sub('<image id="frontiers" href="{{FRONTIERS}}" x="570" y="100" width="840" height="1540"/>', '<g id="frontiers"></g>')
sub('<g id="pv" transform="matrix(0.1448 0 0 0.1448 55.7 599.8)" style="--spf:9.7px">',
    '<g id="pv" transform="matrix(%s 0 0 %s %s %s)" style="--spf:9.7px">' % (KPV, KPV, f2(pv_tx), f2(pv_ty)))
sub("#frontiers,.pb,.out,.out2,.antf,.antg,.mal{pointer-events:none}",
    "#frontiers,.pb,.out,.out2,.antf,.antg,.mal,.cn,.mk{pointer-events:none}\n.cn{display:var(--v-cn,none);fill:#616261;font-size:24px;font-weight:700}\n.mk{display:var(--v-mk,none);fill:none;stroke:#616261;stroke-width:1.4}")
i0 = tpl.index("const INSETS=["); i1 = tpl.index("];", i0) + 2
tpl = tpl[:i0] + "const INSETS=DATA.insets||[];" + tpl[i1:]
sub('<defs><clipPath id="mapclip"><path clip-rule="evenodd" d="M570 100h840v1540h-840z M570 300h80v185h-80z M570 545h79v159h-79z M1247 785h163v320h-163z M1247 1166h163v452h-163z M985 1200h200v320h-200z"/></clipPath></defs>',
    '<defs><clipPath id="mapclip"><path id="clippath" clip-rule="evenodd" d="M570 100h840v1540h-840z"/></clipPath></defs>')
sub("function drawInsets(){", """function clipHoles(){
  const R=[570,100,1410,1640];let d="M570 100h840v1540h-840z";
  for(const I of INSETS){if(I.noclip)continue;const [x,y,w,h]=I.f;const x0=Math.max(x,R[0]),y0=Math.max(y,R[1]),x1=Math.min(x+w,R[2]),y1=Math.min(y+h,R[3]);
    if(x1>x0&&y1>y0)d+=` M${x0} ${y0}h${x1-x0}v${y1-y0}h${x0-x1}z`;}
  $("#clippath").setAttribute("d",d);
}
function drawInsets(){
  clipHoles();""")
sub("    if(I.sf)st+=`;--sf:${(I.sf/sc).toFixed(4)}px`;",
    "    if(I.sf)st+=`;--sf:${(I.sf/sc).toFixed(4)}px`;\n    if(I.so)st+=`;--so:${(I.so/sc).toFixed(4)}px`;")
sub("function drawExterior(){\n  const g=$(\"#exterior\");g.replaceChildren();",
    "function drawExterior(){\n  const g=$(\"#exterior\");g.replaceChildren();\n  if(DATA.exterior===false){$(\"#malv\").replaceChildren();return;}")
sub("""    el("text",{x:104,y:y+36,"font-size":lg.length>2?34:40,fill:"#fff","letter-spacing":-1},g,lg);
    el("rect",{x:104,y:y+41,width:lg.length>2?(lg.length*20):(lg.length*23),height:3,fill:"#fff",opacity:.8},g);""",
    """if(C.img){const ih=h*(C.bl||1.2),iw=ih*(C.ar||1),cv=el("svg",{x:93,y,width:110,height:h,overflow:"hidden"},g);
      el("image",{href:C.img,x:Math.max(3,4+(h*1.2-iw)/2),y:-(ih-h)/2,width:iw,height:ih,preserveAspectRatio:"xMidYMid meet"},cv);}
    else{el("text",{x:104,y:y+36,"font-size":lg.length>2?34:40,fill:"#fff","letter-spacing":-1},g,lg);
    el("rect",{x:104,y:y+41,width:lg.length>2?(lg.length*20):(lg.length*23),height:3,fill:"#fff",opacity:.8},g);}""")
sub("""    y+=h+(idx+1<rows.length&&!LG&&wins[rows[idx+1].code]?5:7);
  });""", """    y+=h+(idx+1<rows.length&&!LG&&wins[rows[idx+1].code]?5:7);
  });
  if(LG&&LG.keys){
    y+=(rows.length?22:14);
    LG.keys.forEach(([col,lab])=>{el("rect",{x:93,y:y-12,width:16,height:14,fill:col,stroke:"#616161","stroke-width":.8},g);el("text",{x:118,y:y,"font-size":15,fill:"#616161"},g,lab);y+=22;});
  }""")
sub("""  const LG=MODES[MODE].legend;                                   // leyenda propia para mapas de color explícito (coropletas)""",
    """  const LG0=MODES[MODE].legend;const LG=(LG0&&LG0.stops)?LG0:null;
  const KEYS=LG0&&LG0.keys?LG0:null;
  const USED=c=>[...document.querySelectorAll('#B .d,#B .dc')].some(e=>(e.getAttribute("fill")||"").toLowerCase()===c.toLowerCase());
  """)
sub("if(LG&&LG.keys){", "if(KEYS){")
sub("LG.keys.forEach(", "KEYS.keys.filter(([k])=>USED(k)).forEach(")
sub("const rows=(LG&&LG.bars===false)?[]:N.cands;", "const rows=(LG0&&LG0.bars===false)?[]:N.cands;")
sub("""$("#pie1").textContent=LAB.pie1;$("#pie2").textContent=LAB.pie2;""",
    """$("#pie1").textContent=LAB.pie1;$("#pie2").textContent=LAB.pie2;$("#pie1").setAttribute("x",184);""")
sub('''el("text",{x:93,y:1266,"font-size":20,fill:"#616161"},g,(LG&&LG.title)||LAB.results);
  let y=1292''',
    '''const MANY=N.cands.length>4,LOTS=N.cands.length>7,HUGE=N.cands.length>9,Y0=LOTS?1000:MANY?1024:1266;
  el("text",{x:93,y:Y0,"font-size":20,fill:"#616161"},g,(LG&&LG.title)||LAB.results);
  let y=Y0+26;''')
sub("const h=50,win=idx===0&&!LG", "const h=HUGE?31:LOTS?38:MANY?42:50,k=h/50,win=idx===0&&!LG")
sub('''el("text",{x:104,y:y+36,"font-size":lg.length>2?34:40,fill:"#fff","letter-spacing":-1},g,lg);
    el("rect",{x:104,y:y+41,''',
    '''el("text",{x:104,y:y+36*k,"font-size":(lg.length>3?26:lg.length>2?30:34)*(MANY?.9:1),fill:"#fff","letter-spacing":-1},g,lg);
    el("rect",{x:104,y:y+41*k,''')
sub('width:lg.length>2?(lg.length*20):(lg.length*23),height:3',
    'width:(lg.length>3?lg.length*15:lg.length>2?(lg.length*18):(lg.length*20))*(MANY?.9:1),height:3')
sub('el("text",{x:424,y:y+21,"font-size":21,', 'el("text",{x:424,y:y+20*k,"font-size":HUGE?15:MANY?18:21,')
sub('if(C.sub)el("text",{x:424,y:y+39,"font-size":15,', 'if(C.sub)el("text",{x:424,y:y+37*k,"font-size":HUGE?11:MANY?13:15,')
sub('el("text",{x:477,y:y+29,"font-size":26,', 'el("text",{x:477,y:y+29*k,"font-size":MANY?23:26,')
sub('el("text",{x:497,y:y+44,"font-size":10,', 'el("text",{x:497,y:y+44*k,"font-size":10,')
sub('el("text",{x:476,y:y+33,"font-size":23,', 'el("text",{x:476,y:y+33*k,"font-size":MANY?20:23,')
sub("return out.slice(0,4);", "return out.slice(0,5);")
sub("xs=[1262,1316,1370,1424]", "xs=[1262,1314,1366,1418,1470]")
sub('<text id="sub" x="1515"', '<text id="sub" x="1536"')

tpl = tpl.replace("{{MAIN_S}}", "1").replace("{{MAIN_TX}}", "0").replace("{{MAIN_TY}}", "0")
html = (tpl.replace("{{MAP}}", "".join(body))
           .replace("{{PV}}", "".join(pv))
           .replace("{{DATA}}", json.dumps(ds, ensure_ascii=False, separators=(",", ":")))
           .replace("{{MODE}}", "gan"))
out = os.path.join(HERE, "atlas_1963.html")
open(out, "w", encoding="utf8", newline="\n").write(html)
logos_al_ras.aplicar(out)
print("escrito", out, round(os.path.getsize(out) / 1e6, 2), "MB", file=sys.stderr)
