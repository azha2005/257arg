import json, pathlib, urllib.request
from concurrent.futures import ThreadPoolExecutor
import pymupdf as fitz
from PIL import Image

BASE = pathlib.Path('e:/dataeleccproyecto/fuentes/digital_1809_1870/06_1862_1870/bnmm')
urls = json.loads((BASE / 'bnmm_urls_06.json').read_text(encoding='utf-8'))

def pick(col_id, year, ranges):
    yr_urls = urls[col_id]['years'].get(str(year), [])
    out = []
    import re
    for u in yr_urls:
        m = re.search(r'_(\d{8})N', u)
        if not m:
            continue
        d = m.group(1)
        dt = f'{d[:4]}-{d[4:6]}-{d[6:8]}'
        if any(a <= dt <= b for a, b in ranges):
            nid = u.split('/')[-1].split('.pdf')[0]
            out.append({'date': dt, 'id': nid, 'url': u})
    return out

jobs = []
for it in pick('001197468', 1866, [('1866-07-21','1866-07-28'),('1866-08-01','1866-08-06')]):
    jobs.append(('001197468_lna', 'previews_lna', it))
for it in pick('001343522', 1868, [('1868-05-01','1868-05-08')]):
    jobs.append(('001343522_patria', 'previews_patria', it))
for it in pick('001197445', 1870, [('1870-01-04','1870-01-10'),('1870-03-28','1870-04-06'),('1870-05-05','1870-05-08')]):
    jobs.append(('001197445_nacion', 'previews_nacion1870', it))
for it in pick('001197809', 1870, [('1870-01-04','1870-01-07'),('1870-04-07','1870-04-10'),('1870-04-17','1870-04-19'),('1870-05-05','1870-05-08')]):
    jobs.append(('001197809_prensa', 'previews_prensa', it))

print('TOTAL JOBS:', len(jobs))

def dl_and_preview(job):
    folder, prev_folder, it = job
    pdir = BASE / folder
    vdir = BASE / prev_folder
    pdir.mkdir(parents=True, exist_ok=True)
    vdir.mkdir(parents=True, exist_ok=True)
    dt = it['date'].replace('-', '')
    pdf_path = pdir / f"{it['id']}.pdf"
    prev_path = vdir / f"{dt}_p23.png"
    if not pdf_path.exists():
        req = urllib.request.Request(it['url'], headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=60) as r:
            pdf_path.write_bytes(r.read())
    if not prev_path.exists():
        doc = fitz.open(pdf_path)
        pages = [doc[i].get_pixmap(dpi=55, colorspace=fitz.csRGB) for i in (1, 2) if i < len(doc)]
        if pages:
            imgs = [Image.frombytes('RGB', [px.width, px.height], px.samples) for px in pages]
            w = sum(i.width for i in imgs)
            h = max(i.height for i in imgs)
            comb = Image.new('RGB', (w, h), (255, 255, 255))
            x = 0
            for im in imgs:
                comb.paste(im, (x, 0))
                x += im.width
            comb.save(prev_path)
        doc.close()
    return dt

def safe_job(j):
    try:
        return ('ok', dl_and_preview(j))
    except Exception as e:
        d = j[2]['date']
        return ('err', f'{j[0]} {d}: {e}')

if __name__ == '__main__':
    ok = errs = 0
    with ThreadPoolExecutor(max_workers=6) as ex:
        for status, msg in ex.map(safe_job, jobs):
            if status == 'ok':
                ok += 1
            else:
                errs += 1
                print(msg)
    print(f'DONE OK={ok} ERR={errs}')
