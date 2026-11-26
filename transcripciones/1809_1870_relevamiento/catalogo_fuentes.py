import json
import os
import re
import ssl
import urllib.parse
import urllib.request

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}


def fetch(url, timeout=20):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=timeout, context=ctx) as r:
        return r.read().decode("utf-8", "ignore")


def fetch_json(url, timeout=20):
    return json.loads(fetch(url, timeout=timeout))


def parse_bnmm_collection(col_id, slug_hint="", years_filter=None):
    base_url = f"https://hemerotecadigital.bn.gob.ar/collection/{col_id}"
    if slug_hint:
        base_url += f"/{slug_hint}"
    info = {"id": col_id, "slug": slug_hint, "url": base_url, "years": {}, "error": None}
    try:
        html = fetch(base_url)
    except Exception as e:
        info["error"] = str(e)
        return info

    # Extract title
    m_title = re.search(r"<title>([^<]+)</title>", html)
    if m_title:
        info["title"] = m_title.group(1).strip()

    # Extract canonical/year links
    year_links = re.findall(
        rf'href="(https://hemerotecadigital\.bn\.gob\.ar/collection/{col_id}/([^"/]+)/year/(\d{{4}}))"',
        html,
    )
    if year_links and not slug_hint:
        info["slug"] = year_links[0][1]
    years_found = sorted(set(y for _, _, y in year_links))
    # Also check current page for year in title/canonical
    m_can = re.search(rf'/collection/{col_id}/([^"/]+)', html)
    if m_can and not info["slug"]:
        info["slug"] = m_can.group(1)

    if not years_found:
        # Maybe the collection itself lists render.php directly
        renders = re.findall(r'render\.php\?url=([^&"\']+)(?:&amp;|&)system=' + col_id, html)
        if renders:
            info["years"]["root"] = [
                f"https://hemerotecadigital.bn.gob.ar/render.php?url={u}&system={col_id}"
                for u in sorted(set(renders))
            ]
        return info

    slug = info["slug"] or slug_hint
    for y in years_found:
        if years_filter and int(y) not in years_filter:
            continue
        y_url = f"https://hemerotecadigital.bn.gob.ar/collection/{col_id}/{slug}/year/{y}"
        try:
            yh = fetch(y_url)
            renders = re.findall(r'render\.php\?url=([^&"\']+)(?:&amp;|&)system=' + col_id, yh)
            info["years"][y] = [
                f"https://hemerotecadigital.bn.gob.ar/render.php?url={u}&system={col_id}"
                for u in sorted(set(renders))
            ]
        except Exception as e:
            info["years"][y] = {"error": str(e)}
    return info


def discover_bnmm_collections_1809_1870():
    # Probe pagination / search on BNMM for collections in 1809-1870
    found = {}
    for page in range(1, 25):
        u = f"https://hemerotecadigital.bn.gob.ar/collections?page={page}"
        try:
            html = fetch(u, timeout=12)
        except Exception:
            break
        cols = re.findall(r'/collection/(\d+)/([^"\'\s<>/?#]+)', html)
        if not cols:
            break
        new_any = False
        for cid, slug in cols:
            if cid not in found:
                found[cid] = slug
                new_any = True
        if not new_any:
            break
    # Also test advanced-search or year filter if /collections didn't paginate
    if len(found) <= 15:
        for kw in ["181", "182", "183", "184", "185", "186", "187", "gaceta", "nacional", "tribuna", "prensa", "argos", "diario", "sesiones", "comercio", "reforma"]:
            try:
                u = f"https://hemerotecadigital.bn.gob.ar/search?q={urllib.parse.quote(kw)}"
                html = fetch(u, timeout=12)
                for cid, slug in re.findall(r'/collection/(\d+)/([^"\'\s<>/?#]+)', html):
                    found[cid] = slug
            except Exception:
                pass
    return found


def probe_csjn():
    out = {}
    for item_id in range(1400, 1407):
        u = f"http://www.bibliotecadigital.gob.ar/items/show/{item_id}"
        try:
            html = fetch(u, timeout=15)
            title_m = re.search(r"<h1[^>]*>(.*?)</h1>", html, re.S)
            title = re.sub(r"<[^>]+>", "", title_m.group(1)).strip() if title_m else ""
            # Dublin Core title / date
            dc_title = re.findall(r'<div id="dublin-core-title".*?<div class="element-text">(.*?)</div>', html, re.S)
            dc_desc = re.findall(r'<div id="dublin-core-description".*?<div class="element-text">(.*?)</div>', html, re.S)
            pdfs = re.findall(r'href="(https?://www\.bibliotecadigital\.gob\.ar/files/original/[^"]+\.pdf)"', html, re.I)
            if not pdfs:
                pdfs = re.findall(r'href="([^"]*files/original/[^"]+\.pdf)"', html, re.I)
            out[str(item_id)] = {
                "url": u,
                "h1": title,
                "dc_title": [re.sub(r"<[^>]+>", "", x).strip() for x in dc_title],
                "dc_desc": [re.sub(r"<[^>]+>", "", x).strip()[:200] for x in dc_desc],
                "pdfs": pdfs,
            }
        except Exception as e:
            out[str(item_id)] = {"url": u, "error": str(e)}
    return out


def probe_ravignani():
    out = {}
    for code, idx in [
        ("asa1", "https://ravignanidigital.com.ar/asambleas/asa1/asa1_indice.htm"),
        ("asa2", "https://ravignanidigital.com.ar/asambleas/asa2/asa2_indice.htm"),
        ("asa3", "https://ravignanidigital.com.ar/asambleas/asa3/asa3_indice.htm"),
        ("asa4", "https://ravignanidigital.com.ar/asambleas/asa4/asa4_indice.htm"),
        ("asa61", "https://ravignanidigital.com.ar/asambleas/asa61/asa61_indice.htm"),
    ]:
        try:
            html = fetch(idx, timeout=15)
            links = re.findall(r'href="([^"]+\.html[^"]*)"[^>]*>(.*?)</a>', html, re.S | re.I)
            cleaned = [
                (href.replace("&amp;", "&"), re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", txt)).strip())
                for href, txt in links[:60]
            ]
            out[code] = {"index_url": idx, "entries_sample": cleaned, "total_links": len(links)}
        except Exception as e:
            out[code] = {"index_url": idx, "error": str(e)}
    # Check how a page renders
    try:
        sample_html = fetch("https://ravignanidigital.com.ar/asambleas/asa1/asa1100000.html", timeout=15)
        out["sample_page_scripts"] = re.findall(r"<script[^>]*src=[\"']([^\"']+)[\"']", sample_html)
        out["sample_page_imgs"] = re.findall(r"<img[^>]*src=[\"']([^\"']+)[\"']", sample_html)
        out["sample_page_snippet"] = sample_html[:1500]
    except Exception as e:
        out["sample_page_error"] = str(e)
    return out


def probe_ia():
    out = {}
    # 1. Check laprensa_ia_fechas.txt for 1857, 1869, 1870
    lp_path = r"e:\dataeleccproyecto\transcripciones\laprensa_ia_fechas.txt"
    if os.path.exists(lp_path):
        dates = open(lp_path, encoding="utf-8").read().splitlines()
        out["laprensa_1857_dates"] = [d for d in dates if d.startswith("1857")][:20]
        out["laprensa_1869_dates"] = [d for d in dates if d.startswith("1869")]
        out["laprensa_1870_dates"] = [d for d in dates if d.startswith("1870")]

    # 2. Check key IA items metadata
    ia_ids = [
        "LaPrensa_BuenosAires_18570731",
        "LaPrensa_BuenosAires_18700301",
        "acuerdosdelextin06buen",
        "gacetadebuenosai06acad",
        "tomo-i-registro-oficial-de-la-provincia-de-santa-fe-1815-al-an-o-1847-santa-fe-1888",
        "registro-estadistico-de-buenos-aires-tomo-primero-1867",
        "bub_gb_I1xOAAAAYAAJ",
        "diariodesesione06reprgoog",
        "diariodesesiones1862arge",
        "diariodesesiones1886arge",
    ]
    out["items"] = {}
    for iid in ia_ids:
        try:
            meta = fetch_json(f"https://archive.org/metadata/{iid}", timeout=15)
            m = meta.get("metadata", {})
            files = [f.get("name") for f in meta.get("files", []) if f.get("name", "").endswith((".pdf", "_djvu.txt", ".txt"))]
            out["items"][iid] = {
                "title": m.get("title"),
                "date": m.get("date"),
                "year": m.get("year"),
                "files": files[:15],
            }
        except Exception as e:
            out["items"][iid] = {"error": str(e)}

    # 3. Search IA for Acuerdos del Extinguido Cabildo 1810-1812, El Argos, Diario de Sesiones 1820-1870
    queries = {
        "cabildo_acuerdos": "title:(acuerdos del extinguido cabildo) AND (1810 OR 1811 OR IV)",
        "diario_sesiones_arg": 'title:("diario de sesiones") AND (diputados OR senadores OR representantes OR parana OR buenos aires) AND year:[1820 TO 1872]',
        "registro_oficial_sf_er_cba": 'title:("registro oficial" OR "compilacion de leyes") AND (santa fe OR entre rios OR cordoba OR buenos aires) AND year:[1820 TO 1890]',
    }
    out["searches"] = {}
    for k, q in queries.items():
        try:
            u = f"https://archive.org/advancedsearch.php?q={urllib.parse.quote(q)}&fl[]=identifier&fl[]=title&fl[]=year&rows=25&output=json"
            res = fetch_json(u, timeout=20)
            out["searches"][k] = res.get("response", {}).get("docs", [])
        except Exception as e:
            out["searches"][k] = {"error": str(e)}
    return out


def main():
    catalog = {
        "bnmm_known": {},
        "bnmm_discovered_raw": {},
        "csjn_gaceta": {},
        "ravignani": {},
        "internet_archive": {},
        "academic_pdfs": {
            "tiovallejo_dt": "https://historiapolitica.com/datos/biblioteca/tiovallejo_dt.pdf",
            "galimberti_2020_iehs": "https://ojs2.fch.unicen.edu.ar/ojs-3.1.0/index.php/anuario-ies/article/download/982/862/2547",
            "galimberti_2021_tyc": "https://www.trabajosycomunicaciones.fahce.unlp.edu.ar/article/download/tyce153/14186/37090",
            "taccone_2023_dialnet": "https://dialnet.unirioja.es/descarga/articulo/8791648.pdf",
            "galimberti_2023_sedici": "https://sedici.unlp.edu.ar/bitstream/handle/10915/163341/Documento_completo.pdf?sequence=1",
            "galimberti_mundoagrario": "https://www.mundoagrario.unlp.edu.ar/article/view/MAe315",
            "schmit_er1870": "https://historiapolitica.com/datos/biblioteca/espacioslegschmit.pdf",
        },
        "wikisource": {
            "cabildo_abierto_1810": "https://es.wikisource.org/wiki/Actas_capitulares_desde_el_21_hasta_el_25_de_mayo_de_1810_en_Buenos_Aires",
        },
    }

    known_bnmm = [
        ("001184878", "argos-de-buenos-ayres", set(range(1821, 1826))),
        ("000981043", "diario-de-sesiones-de-la-honorable-junta-de-representantes-de-la-provincia-de-buenos-aires", {1822, 1823, 1828}),
        ("001347775", "", {1829}),
        ("000038659", "nacional-argentino", set(range(1852, 1861))),
        ("001317119", "comercio", set(range(1852, 1861))),
        ("001303853", "tribuna", set(range(1853, 1871))),
        ("001198020", "reforma-pacifica", set(range(1856, 1862))),
        ("001196596", "", {1862}),
    ]
    for cid, slug, yrs in known_bnmm:
        print("Probing BNMM", cid, flush=True)
        catalog["bnmm_known"][cid] = parse_bnmm_collection(cid, slug, yrs)

    print("Discovering additional BNMM collections...", flush=True)
    raw_cols = discover_bnmm_collections_1809_1870()
    catalog["bnmm_discovered_raw"] = raw_cols
    # Check years for newly discovered collections (not already in bnmm_known)
    catalog["bnmm_discovered_1809_1870"] = {}
    for cid, slug in sorted(raw_cols.items()):
        if cid in catalog["bnmm_known"]:
            continue
        try:
            h = fetch(f"https://hemerotecadigital.bn.gob.ar/collection/{cid}/{slug}", timeout=10)
            yrs = sorted(set(re.findall(rf'/collection/{cid}/[^"/]+/year/(\d{{4}})', h)))
            if any(1809 <= int(y) <= 1870 for y in yrs):
                m_t = re.search(r"<title>([^<]+)</title>", h)
                catalog["bnmm_discovered_1809_1870"][cid] = {
                    "slug": slug,
                    "title": m_t.group(1).strip() if m_t else slug,
                    "years": yrs,
                }
        except Exception:
            pass

    print("Probing CSJN...", flush=True)
    catalog["csjn_gaceta"] = probe_csjn()

    print("Probing Ravignani...", flush=True)
    catalog["ravignani"] = probe_ravignani()

    print("Probing Internet Archive...", flush=True)
    catalog["internet_archive"] = probe_ia()

    out_path = r"e:\dataeleccproyecto\transcripciones\1809_1870_relevamiento\catalogo_fuentes.json"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(catalog, f, ensure_ascii=False, indent=2)
    print("Wrote", out_path)


if __name__ == "__main__":
    main()
