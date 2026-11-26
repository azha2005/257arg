import csv, html, re, time, os, subprocess
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path
from urllib.parse import parse_qs,urlsplit
root=Path(__file__).resolve().parent
catalogo=root/'catalogo.html'
items={}
for url in re.findall(r'data-url="([^"]+)"',catalogo.read_text(encoding='utf8')):
    url=html.unescape(url)
    nombre=parse_qs(urlsplit(url).query).get('url',[''])[0]
    m=re.search(r'_(1874\d{4})(N\d+)\.pdf$',nombre)
    if m and '18740412' <= m[1] <= '18740807':
        items[m.groups()]=url
def ok(path):
    if not path.exists() or path.stat().st_size<1000:return False
    with path.open('rb') as f:
        if f.read(5)!=b'%PDF-':return False
        f.seek(-1024,2)
        return b'%%EOF' in f.read()
def guardar():
    with (root/'indice.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f)
        w.writerow(['fecha','numero','archivo','estado','url_bn'])
        for (fecha,num),url in sorted(items.items()):
            path=root/f'{fecha}_{num}.pdf'
            w.writerow([fecha,num,path.name,'descargado' if ok(path) else 'pendiente',url])
guardar()
print('Catalogados',len(items),flush=True)
for (fecha,num),url in sorted(items.items(),key=lambda item:(item[0][0] not in {'18740517','18740807'},item[0])):
    path=root/f'{fecha}_{num}.pdf'
    if ok(path):
        continue
    partial=path.with_suffix('.part')
    headers=root/'respuesta.tmp'
    for intento in range(3):
        r=subprocess.run(['curl.exe','-sSL','--max-time','180','-D',str(headers),
                          '-o',str(partial),'-w','%{http_code}',url],capture_output=True,text=True)
        code=r.stdout.strip()
        if code in ('429','503'):
            valores=re.findall(r'^Retry-After:\s*([^\r\n]+)',headers.read_text(encoding='latin1'),re.I|re.M)
            delay=valores[-1] if valores else ''
            try:
                pausa=int(delay)
            except ValueError:
                try:
                    pausa=(parsedate_to_datetime(delay)-datetime.now(timezone.utc)).total_seconds()
                except (TypeError,ValueError):
                    pausa=0
            pausa=max(pausa,60*2**intento)
            print(code,path.name,'pausa',pausa,flush=True)
            if intento==2:
                raise SystemExit('Límite persistente. Reanudar más tarde.')
            time.sleep(pausa)
            continue
        if code=='200' and r.returncode==0 and ok(partial):
            partial.replace(path)
            guardar()
            print(fecha,num,path.stat().st_size,flush=True)
            break
        print(code,path.name,r.stderr,flush=True)
        if code in ('403','404'):
            break
        time.sleep(20*2**intento)
    partial.unlink(missing_ok=True)
    headers.unlink(missing_ok=True)
    time.sleep(2)
