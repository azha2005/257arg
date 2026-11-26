"""Datos para el video de los quiebres de partidos de Buenos Aires (1869-2022).
Correr con el Python del venv de Mosaic (geopandas). Escribe video/src/datos.json."""
import json, math, unicodedata, re
from pathlib import Path
import geopandas as gpd
from shapely.geometry import box
from shapely.ops import unary_union

RAIZ = Path(__file__).resolve().parents[2]
BASE = RAIZ / "geometria" / "Base deptos 1869-2022"
SHP = {1869: "Departamentos_1869", 1895: "Departamentos_1895", 1914: "Departamentos_1914",
       1947: "Departamentos_1947_2026v2", 1960: "Departamentos_1960_2026v2", 1970: "Departamentos_1970",
       1980: "Departamentos_1980", 1991: "Departamentos_1991", 2001: "Departamentos_2001",
       2010: "Departamentos_2010", 2022: "Departamentos_2022_INDEC"}
EQ = 5347  # POSGAR 2007 / Argentina 5, para áreas

def norm(s):
    s = re.sub(r"\(.*?\)", "", s)
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"[^a-z0-9]", "", s)
    for a, b in (("gnral", "general"), ("crnel", "coronel"), ("nueve", "9"), ("leonardo", "l"), ("trenquelauquen", "trenquelauquen")):
        s = s.replace(a, b)
    return s

def nombres_dbf(ruta, campo):
    """Lee un campo del DBF como bytes y decodifica cada valor (utf-8, si no cp1252):
    los SHP mezclan codificaciones."""
    import struct
    b = ruta.read_bytes()
    n, hl, rl = struct.unpack("<IHH", b[4:12])
    campos, off = [], 32
    while b[off] != 0x0D:
        nm = b[off:off + 11].split(bytes(1))[0].decode(); ln = b[off + 16]
        campos.append((nm, ln)); off += 32
    pos = 1
    for nm, ln in campos:
        if nm.lower() == campo.lower(): break
        pos += ln
    out = []
    for i in range(n):
        raw = b[hl + i * rl + pos: hl + i * rl + pos + ln].strip()
        try: out.append(raw.decode("utf-8"))
        except UnicodeDecodeError: out.append(raw.decode("cp1252"))
    return out

def cargar(an):
    g = gpd.read_file(BASE / (SHP[an] + ".shp"), encoding="latin1")
    if an == 2022:
        g = g.rename(columns={"cpr": "PROV_COD", "nam": "DEPTO"})
    g["DEPTO"] = [x.strip() for x in nombres_dbf(BASE / (SHP[an] + ".dbf"), "nam" if an == 2022 else "DEPTO")]
    g["PROV_COD"] = g.PROV_COD.astype(str).str.zfill(2)
    g["geometry"] = g.geometry.buffer(0)
    pba = g[g.PROV_COD == "06"].dissolve(by="DEPTO", as_index=False)[["DEPTO", "geometry"]]
    cap = unary_union(g[g.PROV_COD == "02"].geometry)
    return pba, cap

# Proyección común: equirectangular con cos(lat0)
LAT0 = -37.0
K = math.cos(math.radians(LAT0))
def proj_factory(bb, x0, y0, w, h):
    minx, miny, maxx, maxy = bb
    sx = w / ((maxx - minx) * K); sy = h / (maxy - miny); s = min(sx, sy)
    ox = x0 + (w - (maxx - minx) * K * s) / 2; oy = y0 + (h - (maxy - miny) * s) / 2
    return lambda lon, lat: (ox + (lon - minx) * K * s, oy + (maxy - lat) * s)

def path(geom, P, tol):
    if geom is None or geom.is_empty: return ""
    geom = geom.simplify(tol, preserve_topology=True)
    polys = [geom] if geom.geom_type == "Polygon" else [g for g in getattr(geom, "geoms", []) if g.geom_type == "Polygon"]
    out = []
    for p in polys:
        for ring in [p.exterior, *p.interiors]:
            pts = [P(x, y) for x, y in ring.coords]
            if len(pts) < 4: continue
            out.append("M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + "Z")
    return "".join(out)

datos = {an: cargar(an) for an in SHP}
pba22 = datos[2022][0]
bb = pba22.total_bounds
MAIN = proj_factory(bb, 0, 0, 900, 900)       # caja del mapa principal (se ubica en el video)
AMBA_BB = (-59.25, -35.15, -58.05, -34.25)
AMBA = proj_factory(AMBA_BB, 0, 0, 640, 600)
ambabox = box(*AMBA_BB)

def lindo(s):
    """Nombre para mostrar: sin abreviaturas, con el nombre de 2022 si es el mismo partido."""
    s = re.sub(r"Gnral\.? ?", "General ", s); s = re.sub(r"Crnel\.? ?", "Coronel ", s)
    s = s.replace("Crnel de marina Leonardo Rosales", "Coronel de Marina L. Rosales").replace("N.Alem", "N. Alem")
    s = re.sub(r" +", " ", s).strip()
    return NOMBRES22.get(norm(s), s)

NOMBRES22 = {norm(n): n for n in pba22.DEPTO}
NOMBRES22[norm("Coronel de Marina L. Rosales")] = "Coronel de Marina L. Rosales"

salida = []
prev = None
for an in SHP:
    pba, cap = datos[an]
    pe = pba.to_crs(EQ); pe["area"] = pe.area
    unidades = []
    nuevos = {}
    renombres = {}
    origen = {}
    if prev is not None:
        pp = prev.to_crs(EQ)
        inter = gpd.overlay(pe[["DEPTO", "geometry"]].rename(columns={"DEPTO": "hijo"}),
                            pp[["DEPTO", "geometry"]].rename(columns={"DEPTO": "madre"}), keep_geom_type=True)
        inter["a"] = inter.area
        ah = dict(zip(pe.DEPTO, pe.area)); am = dict(zip(pp.DEPTO, pp.area))
        inter = inter[((inter.a > 0.03 * inter.hijo.map(ah)) | (inter.a > 0.3 * inter.madre.map(am))) & (inter.a > 3e6)]
        # continuador de cada madre: hijo con el mismo nombre, si no el que más superficie le toma
        cont = {}
        for m, sub in inter.groupby("madre"):
            mismo = sub[sub.hijo.map(norm) == norm(m)]
            cont[m] = (mismo if len(mismo) else sub).sort_values("a").iloc[-1].hijo
        continuadores = set(cont.values())
        for h, sub in inter.groupby("hijo"):
            madres = list(sub.sort_values("a", ascending=False).madre)
            if h not in continuadores:
                nuevos[h] = madres
                origen[h] = an
            else:
                m0 = [m for m, c in cont.items() if c == h]
                origen[h] = min(origen_prev[m] for m in m0)
                if all(norm(m) != norm(h) for m in m0):
                    renombres[h] = m0
    for _, r in pba.iterrows():
        g = r.geometry
        c = g.representative_point()
        ga = g.intersection(ambabox)
        unidades.append({
            "n": lindo(r.DEPTO), "d": path(g, MAIN, 0.01),
            "a": path(ga, AMBA, 0.002) if not ga.is_empty else "",
            "c": [round(v, 1) for v in MAIN(c.x, c.y)],
            "ca": [round(v, 1) for v in AMBA(c.x, c.y)] if ambabox.contains(c) else None,
            "nuevo": r.DEPTO in nuevos, "madres": [lindo(m) for m in nuevos.get(r.DEPTO, [])],
            "o": origen.get(r.DEPTO, 1869),
        })
    salida.append({"anio": an, "total": len(pba), "unidades": unidades,
                   "capital": path(cap, MAIN, 0.005), "capitalA": path(cap.intersection(ambabox), AMBA, 0.001),
                   "nuevos": [{"n": lindo(h), "madres": [lindo(x) for x in m]} for h, m in sorted(nuevos.items())],
                   "renombres": renombres})
    print(an, len(pba), "nuevos", len(nuevos), "renombres", len(renombres))
    for h, m in sorted(nuevos.items()): print("   +", h, "<-", ", ".join(m))
    for h, m in renombres.items(): print("   =", h, "<-", ", ".join(m))
    prev = pba
    origen_prev = {r.DEPTO: origen.get(r.DEPTO, 1869) for _, r in pba.iterrows()}

dest = Path(__file__).parent / "video" / "src"; dest.mkdir(parents=True, exist_ok=True)
(dest / "datos.json").write_text(json.dumps(salida, ensure_ascii=False), encoding="utf-8")
print("ok", (dest / "datos.json").stat().st_size // 1024, "KB")
