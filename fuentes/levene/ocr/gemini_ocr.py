"""OCR de los índices del Ministerio de Gobierno (AHPBA) con Gemini vía la CLI agy.

Uso: python gemini_ocr.py [--n 12] [--lote 5] [--modelo gemini-3.8-flash-low] [--filtro 1880]
Lee img/*.jpg (hojas generadas con pdftoppm) y escribe tsv/<hoja>.tsv, una por hoja.
Columnas: ficha, anio, legajo, expediente, fojas, tema, lugar, asunto.
Una hoja sin tabla se escribe con la línea «#VACIA». Se puede cortar y relanzar: saltea lo hecho.
"""
import argparse, concurrent.futures as cf, os, re, subprocess, sys, time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
IMG, TSV, LOG = AQUI / "img", AQUI / "tsv", AQUI / "logs"
AGY = r"C:\Users\JC\AppData\Local\agy\bin\agy.exe"

PROMPT = """Leé estas imágenes (hojas escaneadas de un índice mecanografiado del Archivo Histórico de la Provincia de Buenos Aires, fondo Ministerio de Gobierno): {lista}

Para CADA imagen, en ese orden, escribí una línea «=== nombre_del_archivo» y debajo TODAS las filas de su tabla como TSV (separadas por tabulador), una fila por línea, sin encabezado, con estas columnas:
ficha, anio, legajo, expediente, fojas, tema, lugar, asunto
- Columna sin dato: vacía. Filas de continuación (solo ficha y lugar): igual van.
- Copiá el asunto completo, tal como está escrito; si hay correcciones manuscritas legibles, agregalas entre corchetes.
- Si la hoja no tiene tabla (portada, instructivo, hoja en blanco), escribí solo «#VACIA».
- No crees ni modifiques archivos. No uses comandos salvo para ver las imágenes. Respondé solo con lo pedido."""


def correr(lote, modelo, intento=0):
    lista = ", ".join(p.name for p in lote)
    t0 = time.time()
    try:
        r = subprocess.run(
            [AGY, "-p", PROMPT.format(lista=lista), "--model", modelo, "--add-dir", str(IMG),
             "--sandbox", "--dangerously-skip-permissions", "--disable-slash-commands",
             "--print-timeout", "600s"],
            cwd=IMG, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=700)
        out = r.stdout
    except subprocess.TimeoutExpired:
        out = ""
    (LOG / f"{lote[0].stem}.log").write_text(out, encoding="utf-8")
    partes = re.split(r"^===\s*(\S+?)\s*$", out, flags=re.M)
    hechos = set()
    for nombre, cuerpo in zip(partes[1::2], partes[2::2]):
        stem = Path(nombre).stem
        if not any(p.stem == stem for p in lote):
            continue
        filas = [l for l in cuerpo.strip().splitlines() if l.strip() and not l.startswith("```")]
        if not filas:
            continue
        (TSV / f"{stem}.tsv").write_text("\n".join(filas) + "\n", encoding="utf-8")
        hechos.add(stem)
    faltan = [p for p in lote if p.stem not in hechos]
    if faltan and intento < 2:
        # reintento hoja por hoja
        for p in faltan:
            correr([p], modelo, intento + 1)
    return len(lote) - len(faltan), time.time() - t0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=12)
    ap.add_argument("--lote", type=int, default=5)
    ap.add_argument("--modelo", default="gemini-3.8-flash-low")
    ap.add_argument("--filtro", default="")
    ap.add_argument("--max", type=int, default=0)
    a = ap.parse_args()
    TSV.mkdir(exist_ok=True); LOG.mkdir(exist_ok=True)
    pend = sorted(p for p in IMG.glob("*.jpg")
                  if a.filtro in p.stem and not (TSV / f"{p.stem}.tsv").exists())
    if a.max:
        pend = pend[: a.max]
    # lotes dentro del mismo tomo
    lotes, cur = [], []
    for p in pend:
        if cur and (len(cur) == a.lote or cur[0].stem.split("_p")[0] != p.stem.split("_p")[0]):
            lotes.append(cur); cur = []
        cur.append(p)
    if cur:
        lotes.append(cur)
    print(f"{len(pend)} hojas en {len(lotes)} lotes, {a.n} procesos", flush=True)
    hechas, t0 = 0, time.time()
    with cf.ThreadPoolExecutor(a.n) as ex:
        for i, (ok, dt) in enumerate(ex.map(lambda l: correr(l, a.modelo), lotes), 1):
            hechas += ok
            if i % 10 == 0 or i == len(lotes):
                print(f"{i}/{len(lotes)} lotes, {hechas} hojas, {time.time()-t0:.0f} s", flush=True)
    resto = [p for p in pend if not (TSV / f"{p.stem}.tsv").exists()]
    print(f"listo; sin transcribir: {len(resto)}", flush=True)
    for p in resto:
        print("  ", p.name)


if __name__ == "__main__":
    main()
