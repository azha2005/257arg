"""Prepara y valida los datos de Capital Federal 1916 por circuito.

Fuentes:
- Boletin Oficial de la Republica Argentina, 13 de marzo de 1916 (N. 6645, pp. 245-249):
  209 circuitos/radios, 826 mesas, inscriptos y direcciones.
- La Vanguardia, 6 al 14 de abril de 1916 (paginas 45, 53, 62, 69, 77, 84, 92, 97, 103):
  198 circuitos (agrupando los 5 barrios de la 1.a, 38+39 y los tres 128), diputados nacionales.
- Acta de proclamacion Junta Escrutadora (exp. 21-P-1916, pp. 6-8) y Canton-Jorrat CD planilla 35.
- Geometria: caba_circuitos.shp (209 circuitos historicos pre-2008, EPSG:22193).

Salida:
- mapas/mapa1916capcircuitos/datos/bora_1916_03_13.json
- mapas/mapa1916capcircuitos/datos/lavanguardia_1916_circuitos.json
- mapas/mapa1916capcircuitos/dataset_1916_cap_circuitos.json
- mapas/mapa1916capcircuitos/CONTROL_1916_CAP_CIRCUITOS.json
"""
import csv
import json
import math
import os
import shutil

import numpy as np
import shapefile
from pyproj import Transformer
from shapely import transform as shp_transform_vec
from shapely.affinity import translate
from shapely.geometry import LineString, MultiLineString, MultiPolygon, Polygon, shape
from shapely.ops import linemerge, polylabel, unary_union

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
DATOS_DIR = os.path.join(AQUI, "datos")
SCRATCH = r"C:\Users\JC\.gemini\antigravity\brain\ab8357b6-4c65-4a1f-bc76-3fb6e8fac1b4\scratch"
SHP_209 = os.path.join(
    RAIZ,
    "geometria",
    "catalogo_shp",
    "sin_fecha_verificada",
    "circuitos_y_auxiliares",
    "caba_circuitos_a537d25927",
    "caba_circuitos.shp",
)
CANTON_CSV = os.path.join(RAIZ, "datos", "canton_ciudad", "cd_largo.csv")

# Ajuste de datum Campo Inchauspe Faja 3 del shapefile 2003 (sin .prj) respecto de EPSG:22193 de PROJ:
# medido sobre 26 intersecciones exactas de tres barrios/circuitos en los 4 cuadrantes (RMS = 3,69 m; Mataderos IoU = 0,9981).
BARRIOS_DX = 52.01
BARRIOS_DY = -54.45

BARRIO_NOMBRES = {
    "Agronomia": "Agronomía",
    "Constitucion": "Constitución",
    "Nuñez": "Núñez",
    "San Cristobal": "San Cristóbal",
    "San Nicolas": "San Nicolás",
    "Velez Sarsfield": "Vélez Sársfield",
    "Villa Del Parque": "Villa del Parque",
    "Villa Ortuzar": "Villa Ortúzar",
    "Villa Pueyrredon": "Villa Pueyrredón",
}

SECCIONES_1916 = {
    1: "Vélez Sársfield",
    2: "San Cristóbal Sud",
    3: "Santa Lucía",
    4: "San Juan Evangelista",
    5: "San José de Flores",
    6: "San Carlos Sud",
    7: "San Carlos Norte",
    8: "San Cristóbal Norte",
    9: "Balvanera Oeste",
    10: "Balvanera Sud",
    11: "Balvanera Norte",
    12: "Concepción",
    13: "Monserrat",
    14: "San Nicolás",
    15: "San Bernardo",
    16: "Belgrano",
    17: "Palermo",
    18: "Las Heras",
    19: "Pilar",
    20: "Socorro",
}

# Totales oficiales de la Capital Federal (Acta de Proclamacion 15-abr-1916, exp. 21-P-1916, pp. 7-8)
ACTA_21P = {
    "urnas": 826,
    "gallo": 58983,
    "melo": 58562,
    "saguier": 57743,
    "cantilo": 57387,
    "molina": 56796,
    "lagos": 56549,
    "goyeneche": 55003,
    "bonifacio": 49143,
    "justo": 42726,
    "bunge": 41835,
    "dickmann": 41122,
    "de_andreis": 40821,
    "lemos": 40360,
    "grosso": 40326,
    "vidal": 39649,
    "penelon": 37776,
    "palacios": 33644,
    "ibarguren": 13617,
    "rosa": 11822,
    "aldao": 11670,
    "virasoro": 11564,
    "roldan": 11381,
    "mantecon": 9573,
}


def cargar_fuentes():
    os.makedirs(DATOS_DIR, exist_ok=True)
    bora_dst = os.path.join(DATOS_DIR, "bora_1916_03_13.json")
    lv_dst = os.path.join(DATOS_DIR, "lavanguardia_1916_circuitos.json")

    if not os.path.exists(bora_dst):
        b1 = json.load(open(os.path.join(SCRATCH, "bora_1_3.json"), encoding="utf-8"))
        b2 = json.load(open(os.path.join(SCRATCH, "bora_4_5.json"), encoding="utf-8"))
        bora = [x for x in b1 if x["seccion"] < 14] + b2
        json.dump(bora, open(bora_dst, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    else:
        bora = json.load(open(bora_dst, encoding="utf-8"))

    if not os.path.exists(lv_dst):
        lv1 = json.load(open(os.path.join(SCRATCH, "lv_1_9.json"), encoding="utf-8"))
        lv2 = json.load(open(os.path.join(SCRATCH, "lv_10_20.json"), encoding="utf-8"))
        lv = {str(s): (lv1[str(s)] if str(s) in lv1 else lv2[str(s)]) for s in range(1, 21)}
        json.dump(lv, open(lv_dst, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    else:
        lv = json.load(open(lv_dst, encoding="utf-8"))

    canton = {}
    with open(CANTON_CSV, encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            if r["archivo"] == "(35) CF1916DIV.XLS" and r["unidad_num"].isdigit():
                s = int(r["unidad_num"])
                v = r["valor"].strip()
                canton.setdefault(s, {})[r["columna"]] = int(v) if v.isdigit() else v
    return bora, lv, canton


def circs_209_para(sec, cid):
    """Devuelve la lista de codigos CIRC (enteros 1..209) de caba_circuitos.shp para cada unidad 1916."""
    if sec == 1:
        mapa1 = {
            "Vélez Sársfield": list(range(1, 8)),
            "Mataderos": [8],
            "Liniers": [9],
            "V. Riachuelo": [10],
            "Nueva Pompeya": [11, 12, 13],
        }
        return mapa1[cid]
    n = int(cid)
    if 4 <= n <= 127:
        if n == 38:
            # Circuito 39 (poligono 49) votaba en la 3.a mesa del circuito 38 (poligono 48)
            return [48, 49]
        return [n + 10]
    if sec == 15:
        if n == 128:
            return [138, 139, 140]
        return [n + 12]
    # Secciones 16 a 20: circuitos 139..197 -> 151..209 (+12 exacto)
    return [n + 12]


def main():
    bora, lv, canton = cargar_fuentes()
    assert len(bora) == 209, f"Esperaba 209 circuitos en BORA, hay {len(bora)}"
    assert sum(x["mesas"] for x in bora) == 826, "Las mesas de BORA deben sumar 826"

    # Agrupar BORA a las 198 unidades de La Vanguardia
    bora_by_key = {}
    for x in bora:
        sec = x["seccion"]
        c = x["circuito"]
        if sec == 1:
            if c.startswith("Radio ") and c[-1] in "ABCDEFG":
                key = (1, "Vélez Sársfield")
            elif c == "Radio H":
                key = (1, "Mataderos")
            elif c == "Radio I":
                key = (1, "Liniers")
            elif c == "2":
                key = (1, "V. Riachuelo")
            else:
                key = (1, "Nueva Pompeya")
        elif sec == 5 and c in ("38", "39"):
            key = (5, "38")
        elif sec == 15 and c.startswith("128"):
            key = (15, "128")
        else:
            key = (sec, c)
        e = bora_by_key.setdefault(
            key,
            {"mesas": 0, "inscriptos": 0, "dirs": [], "sub": [], "notas": [], "urna_ini": 9999, "urna_fin": 0},
        )
        e["mesas"] += x["mesas"]
        e["inscriptos"] += x["inscriptos"]
        e["dirs"].append(f"{c}: {x['dir_1']}" if len(c) > 3 or sec == 1 or sec == 15 and c.startswith("128") else x["dir_1"])
        e["sub"].append(c)
        if x.get("nota"):
            e["notas"].append(f"{c}: {x['nota']}")
        if x["urna_ini"]:
            e["urna_ini"] = min(e["urna_ini"], x["urna_ini"])
        if x["urna_fin"]:
            e["urna_fin"] = max(e["urna_fin"], x["urna_fin"])

    assert len(bora_by_key) == 198, f"Esperaba 198 unidades BORA agrupadas, hay {len(bora_by_key)}"

    # Cargar geometria de los 209 circuitos (EPSG:22193, metros planos)
    sf = shapefile.Reader(SHP_209, encoding="latin1")
    geoms_209 = {}
    for sr in sf.iterShapeRecords():
        c = int(sr.record["CIRC"])
        if c == 0:
            continue
        g = shape(sr.shape.__geo_interface__).buffer(0)
        geoms_209[c] = g
    assert len(geoms_209) == 209, f"Esperaba 209 poligonos en SHP, hay {len(geoms_209)}"

    # Unir los 198 poligonos + contornos de las 20 secciones + contorno de la ciudad
    usados = set()
    units = []
    sec_geoms = {s: [] for s in range(1, 21)}

    for s in range(1, 21):
        sec = lv[str(s)]
        cols = sec["cols"]
        idx_map = []
        for i, col in enumerate(cols):
            if s == 1:
                key = (1, col)
            else:
                num = col.replace("Circ.", "").replace("Cir.", "").replace("C.", "").strip()
                if num == "21b":
                    continue
                if num == "21a":
                    idx_map.append(((4, "21"), [i, i + 1]))
                    continue
                key = (s, num)
            idx_map.append((key, [i]))

        for key, idxs in idx_map:
            b = bora_by_key[key]
            c209 = circs_209_para(key[0], key[1])
            for c in c209:
                assert c not in usados, f"Poligono {c} duplicado!"
                usados.add(c)
            g = unary_union([geoms_209[c] for c in c209]).buffer(0)
            sec_geoms[key[0]].append(g)

            def getv(field):
                arr = sec.get(field)
                if arr is None:
                    return None
                return sum(arr[j] for j in idxs)

            uid = f"s{key[0]:02d}_{key[1].lower().replace(' ', '_').replace('.', '')}"
            etiqueta = key[1] if key[0] == 1 else (f"Circ. {key[1]} (+39)" if key == (5, "38") else f"Circ. {key[1]}")
            if key == (4, "21"):
                etiqueta = "Circ. 21 (21a+21b)"
            elif key == (15, "128"):
                etiqueta = "Circ. 128 (S/N/O)"

            u = {
                "id": uid,
                "sec": key[0],
                "sec_nom": SECCIONES_1916[key[0]],
                "cid": key[1],
                "nom": etiqueta,
                "c209": c209,
                "area_km2": round(g.area / 1e6, 3),
                "inscr": b["inscriptos"],
                "mesas": b["mesas"],
                "urnas": [b["urna_ini"], b["urna_fin"]],
                "dirs": b["dirs"],
                "sub_bora": b["sub"],
                "notas_bora": b["notas"],
                "gallo": getv("Gallo"),
                "cantilo": getv("Cantilo"),
                "bonifacio": getv("Bonifacio"),
                "justo": getv("Justo"),
                "penelon": getv("Penelon"),
                "palacios": getv("Palacios"),
                "otros_am": getv("Otros_amarillos"),
                "otros_am_cand": sec.get("Otros_amarillos_cand", "Otros amarillos") if sec.get("Otros_amarillos") is not None else None,
                "pdp": getv("PDP"),
                "virasoro": getv("Virasoro"),
                "geom": g,
            }
            if key == (4, "21"):
                u["nota_lv"] = f"Suma de Circ. 21a (Justo {sec['Justo'][idxs[0]]}, Gallo {sec['Gallo'][idxs[0]]}, Palacios {sec['Palacios'][idxs[0]]}) y 21b (Justo {sec['Justo'][idxs[1]]}, Gallo {sec['Gallo'][idxs[1]]}, Palacios {sec['Palacios'][idxs[1]]})."
            elif key == (5, "38"):
                u["nota_lv"] = "Incluye los 98 inscriptos del circuito 39, que por decreto votaban en la 3.a mesa del circuito 38."
            units.append(u)

    assert len(usados) == 209, f"Quedaron poligonos sin usar: {set(range(1, 210)) - usados}"
    assert len(units) == 198, f"Esperaba 198 unidades, hay {len(units)}"

    # Proyeccion SVG limpia (metros -> pixeles 780 de ancho)
    todo = unary_union([u["geom"] for u in units]).buffer(0)
    x0, y0, x1, y1 = todo.bounds
    W = 780.0
    pad = 14.0
    esc = (W - 2 * pad) / (x1 - x0)
    H = round((y1 - y0) * esc + 2 * pad, 1)

    def to_svg_pt(x, y):
        return f"{pad + (x - x0) * esc:.1f},{pad + (y1 - y) * esc:.1f}"

    def geom_to_path(g, tol=8.0):
        gs = g.simplify(tol, preserve_topology=True)
        polys = list(gs.geoms) if isinstance(gs, MultiPolygon) else [gs]
        out = []
        for p in polys:
            if not isinstance(p, Polygon):
                continue
            for ring in [p.exterior] + list(p.interiors):
                cs = list(ring.coords)
                if len(cs) < 4:
                    continue
                out.append("M" + "L".join(to_svg_pt(x, y) for x, y in cs) + "Z")
        return "".join(out)

    def lines_to_path(g, tol=6.0):
        gs = g.simplify(tol, preserve_topology=False)
        parts = list(gs.geoms) if isinstance(gs, MultiLineString) else ([gs] if isinstance(gs, LineString) else [])
        out = []
        for ls in parts:
            cs = list(ls.coords)
            if len(cs) < 2:
                continue
            out.append("M" + "L".join(to_svg_pt(x, y) for x, y in cs))
        return "".join(out)

    def visual_center(g):
        p = max(g.geoms, key=lambda x: x.area) if isinstance(g, MultiPolygon) else g
        if isinstance(p, Polygon):
            return polylabel(p, tolerance=15.0)
        return g.representative_point()

    # Cargar barrios actuales (GCBA, 48 barrios, WGS84 -> EPSG:22193 + ajuste datum +52.01/-54.45 m,
    # recortados al contorno 1916; bordes interiores unicos sin doble trazo)
    barrios_path = os.path.join(DATOS_DIR, "barrios_caba.geojson")
    barrios_svg = []
    barrios_bordes = ""
    barrios_geoms = []
    if os.path.exists(barrios_path):
        gj_b = json.load(open(barrios_path, encoding="utf-8"))
        tr_b = Transformer.from_crs("EPSG:4326", "EPSG:22193", always_xy=True)

        def _tf_b(coords):
            xs, ys = tr_b.transform(coords[:, 0], coords[:, 1])
            return np.column_stack([xs, ys])

        for feat in gj_b["features"]:
            raw_b = feat["properties"].get("nombre") or feat["properties"].get("BARRIO") or ""
            nom_b = BARRIO_NOMBRES.get(raw_b, raw_b)
            gb = shp_transform_vec(shape(feat["geometry"]), _tf_b).buffer(0)
            gb = translate(gb, xoff=BARRIOS_DX, yoff=BARRIOS_DY)
            gb_clip = gb.intersection(todo).buffer(0)
            if gb_clip.is_empty or gb_clip.area < 50000:
                continue
            barrios_geoms.append((nom_b, gb_clip))
            vc = visual_center(gb_clip)
            barrios_svg.append({
                "nom": nom_b,
                "cx": round(pad + (vc.x - x0) * esc, 1),
                "cy": round(pad + (y1 - vc.y) * esc, 1),
            })

        # Extraer bordes interiores compartidos exactamente una sola vez (evita trazos punteados dobles).
        # Se usa buffer(3.0) en el vecino para absorber micro-rendijas (<1 m) del GeoJSON del GCBA
        # (especialmente en Pompeya, Soldati, Parque Patricios, Barracas y La Boca) sin duplicar trazos.
        segs = []
        n_b = len(barrios_geoms)
        for i in range(n_b):
            gi = barrios_geoms[i][1]
            bi = gi.bounds
            for j in range(i + 1, n_b):
                gj = barrios_geoms[j][1]
                bj = gj.bounds
                if bi[2] + 5.0 < bj[0] or bj[2] + 5.0 < bi[0] or bi[3] + 5.0 < bj[1] or bj[3] + 5.0 < bi[1]:
                    continue
                if gi.distance(gj) > 3.0:
                    continue
                inter = gi.boundary.intersection(gj.buffer(3.0))
                for part in (list(inter.geoms) if hasattr(inter, "geoms") else [inter]):
                    if isinstance(part, LineString) and part.length > 2.0:
                        segs.append(part)
        if segs:
            barrios_bordes = lines_to_path(linemerge(unary_union(segs)), tol=6.0)

    # Extraer paths, barrios actuales y eliminar objeto Shapely antes de serializar
    for u in units:
        g = u.pop("geom")
        u["d"] = geom_to_path(g, tol=7.0)
        rp = g.representative_point()
        u["cx"] = round(pad + (rp.x - x0) * esc, 1)
        u["cy"] = round(pad + (y1 - rp.y) * esc, 1)
        # Barrio(s) actual(es) con >= 15% del area del circuito (ordenados por superficie)
        ov = []
        ga = g.area
        for nom_b, gb in barrios_geoms:
            if not g.intersects(gb):
                continue
            ia = g.intersection(gb).area
            if ia / ga >= 0.15:
                ov.append((ia, nom_b))
        ov.sort(reverse=True)
        u["barrios"] = [nb for _, nb in ov[:3]]

    secciones_svg = {}
    for s in range(1, 21):
        sg = unary_union(sec_geoms[s]).buffer(1.0).buffer(-1.0)
        rp = sg.representative_point()
        secciones_svg[str(s)] = {
            "nom": SECCIONES_1916[s],
            "d": geom_to_path(sg, tol=10.0),
            "cx": round(pad + (rp.x - x0) * esc, 1),
            "cy": round(pad + (y1 - rp.y) * esc, 1),
            "canton": canton[s],
        }

    contorno_ciudad = geom_to_path(todo.buffer(2.0).buffer(-2.0), tol=10.0)

    # Controles y estadisticas
    wins = {}
    pal_wins = []
    ties = []
    outliers = []
    for u in units:
        cands = [("UCR", u["gallo"]), ("PS", u["justo"])]
        if u["palacios"] is not None:
            cands.append(("PSA", u["palacios"]))
        if u["pdp"] is not None:
            cands.append(("PDP", u["pdp"]))
        mx = max(v for _, v in cands)
        ws = [k for k, v in cands if v == mx]
        w = "EMPATE" if len(ws) > 1 else ws[0]
        u["gan"] = w
        wins[w] = wins.get(w, 0) + 1
        if w == "EMPATE":
            ties.append({"id": u["id"], "nom": u["nom"], "sec": u["sec"], "cands": cands})
        if w == "PSA":
            pal_wins.append({"id": u["id"], "nom": u["nom"], "sec": u["sec"], "cands": cands})
        if u["bonifacio"] > u["gallo"]:
            outliers.append({"tipo": "bonifacio>gallo", "id": u["id"], "gallo": u["gallo"], "bonifacio": u["bonifacio"]})
        if u["penelon"] > u["justo"]:
            outliers.append({"tipo": "penelon>justo", "id": u["id"], "justo": u["justo"], "penelon": u["penelon"]})

    # Cierres por seccion: suma LV vs total impreso LV vs Canton vs BORA
    cierres_sec = []
    for s in range(1, 21):
        us = [u for u in units if u["sec"] == s]
        c = canton[s]
        row = {
            "sec": s,
            "nom": SECCIONES_1916[s],
            "n_circs": len(us),
            "mesas_bora": sum(u["mesas"] for u in us),
            "inscr_bora": sum(u["inscr"] for u in us),
            "inscr_canton": c["INSCRIPTOS"],
            "vot_canton": c["VOTANTES"],
            "gallo_lv_sum": sum(u["gallo"] for u in us),
            "gallo_lv_tot": lv[str(s)]["Gallo_tot"],
            "ucr_canton": c["U.C.R"],
            "justo_lv_sum": sum(u["justo"] for u in us),
            "justo_lv_tot": lv[str(s)]["Justo_tot"],
            "ps_canton": c["SOCIALISTA"],
            "palacios_lv_sum": sum(u["palacios"] for u in us) if us[0]["palacios"] is not None else None,
            "palacios_canton": c["SOCIALISTA ARGENTINO"],
            "pdp_lv_sum": sum(u["pdp"] for u in us) if us[0]["pdp"] is not None else None,
            "pdp_canton": c["DEM. PROG."],
        }
        cierres_sec.append(row)

    sumas_ciudad = {
        "inscr_bora": sum(u["inscr"] for u in units),
        "inscr_canton": sum(canton[s]["INSCRIPTOS"] for s in range(1, 21)),
        "vot_canton": sum(canton[s]["VOTANTES"] for s in range(1, 21)),
        "gallo_lv_sum": sum(u["gallo"] for u in units),
        "cantilo_lv_sum": sum(u["cantilo"] for u in units),
        "bonifacio_lv_sum": sum(u["bonifacio"] for u in units),
        "justo_lv_sum": sum(u["justo"] for u in units),
        "penelon_lv_sum": sum(u["penelon"] for u in units),
        "palacios_con_circuito": sum(1 for u in units if u["palacios"] is not None),
        "otros_am_con_circuito": sum(1 for u in units if u["otros_am"] is not None),
        "pdp_con_circuito": sum(1 for u in units if u["pdp"] is not None),
    }

    dataset = {
        "W": W,
        "H": H,
        "contorno": contorno_ciudad,
        "secciones": secciones_svg,
        "barrios": barrios_svg,
        "barrios_bordes": barrios_bordes,
        "units": units,
        "acta_21p": ACTA_21P,
        "sumas_ciudad": sumas_ciudad,
        "wins": wins,
    }
    json.dump(dataset, open(os.path.join(AQUI, "dataset_1916_cap_circuitos.json"), "w", encoding="utf-8"), ensure_ascii=False)

    control = {
        "poligonos_shp_usados": len(usados),
        "unidades_mapa": len(units),
        "mesas_bora": sum(u["mesas"] for u in units),
        "ganadores": wins,
        "empates": ties,
        "victorias_palacios": pal_wins,
        "outliers_lista": outliers,
        "sumas_ciudad": sumas_ciudad,
        "acta_21p": ACTA_21P,
        "cierres_por_seccion": cierres_sec,
    }
    json.dump(control, open(os.path.join(AQUI, "CONTROL_1916_CAP_CIRCUITOS.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)

    print("=== VALIDACION COMPLETADA ===")
    print("Unidades:", len(units), "| Poligonos 209 usados:", len(usados), "| Mesas:", control["mesas_bora"])
    print("Ganadores:", wins)
    print("Empates:", ties)
    print("Palacios wins:", pal_wins)
    print("Outliers lista:", outliers)
    print("Ciudad BORA inscr:", sumas_ciudad["inscr_bora"], "vs Canton:", sumas_ciudad["inscr_canton"])
    print("Ciudad Gallo LV sum:", sumas_ciudad["gallo_lv_sum"], "vs Acta 21-P:", ACTA_21P["gallo"])
    print("Ciudad Justo LV sum:", sumas_ciudad["justo_lv_sum"], "vs Acta 21-P:", ACTA_21P["justo"])
    print("Ciudad Bonifacio LV sum:", sumas_ciudad["bonifacio_lv_sum"], "vs Acta 21-P:", ACTA_21P["bonifacio"])
    print("Ciudad Penelon LV sum:", sumas_ciudad["penelon_lv_sum"], "vs Acta 21-P:", ACTA_21P["penelon"])
    print("Cobertura circuitos: UCR/PS=198, Palacios=", sumas_ciudad["palacios_con_circuito"], "OtrosAm=", sumas_ciudad["otros_am_con_circuito"], "PDP=", sumas_ciudad["pdp_con_circuito"])

    def stats(label, vals):
        vals = sorted(vals)
        n = len(vals)
        print(f"  {label:24s} (n={n:3d}): min={vals[0]*100:5.1f}% p10={vals[n//10]*100:5.1f}% med={vals[n//2]*100:5.1f}% p90={vals[9*n//10]*100:5.1f}% max={vals[-1]*100:5.1f}%")

    stats("UCR / inscriptos", [u["gallo"] / u["inscr"] for u in units])
    stats("PS  / inscriptos", [u["justo"] / u["inscr"] for u in units])
    stats("PSA / inscriptos", [u["palacios"] / u["inscr"] for u in units if u["palacios"] is not None])
    stats("PDP / inscriptos", [u["pdp"] / u["inscr"] for u in units if u["pdp"] is not None])
    stats("UCR / (UCR+PS)", [u["gallo"] / (u["gallo"] + u["justo"]) for u in units])
    stats("Borra UCR (G-B)/G", [(u["gallo"] - u["bonifacio"]) / u["gallo"] for u in units])
    stats("Borra PS  (J-P)/J", [(u["justo"] - u["penelon"]) / u["justo"] for u in units])
    stats("Corte Pal (Pal-Otr)/Pal", [(u["palacios"] - u["otros_am"]) / u["palacios"] for u in units if u["palacios"] and u["otros_am"] is not None])
    dens = sorted([u["inscr"] / u["area_km2"] for u in units])
    print(f"  {'Densidad inscr/km2':24s} (n={len(dens):3d}): min={dens[0]:.0f} p10={dens[len(dens)//10]:.0f} med={dens[len(dens)//2]:.0f} p90={dens[9*len(dens)//10]:.0f} max={dens[-1]:.0f}")


if __name__ == "__main__":
    main()
