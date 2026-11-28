"""Download selected real photographs and activate local WebP files. Python 3 + Pillow."""
import io, json, re, sys, time, urllib.request, urllib.parse
from pathlib import Path
from PIL import Image, ImageOps
ROOT=Path(__file__).resolve().parent
DEST=ROOT/'assets/images/destinations'
SOURCES=json.loads((ROOT/'photo-sources.json').read_text(encoding='utf8'))
UA='eTravelsHUB-PhotoInstaller/1.0 (https://etravelshub.com; info@etravelshub.com)'
def get(url):
    req=urllib.request.Request(url,headers={'User-Agent':UA})
    with urllib.request.urlopen(req,timeout=90) as r:
        return r.read(50_000_001)
def acquire(row):
    manual=ROOT/'photo-originals'/row['file']
    if manual.is_file(): return manual.read_bytes()
    query=urllib.parse.urlencode({'action':'query','format':'json','titles':'File:'+row['file'],'prop':'imageinfo','iiprop':'url','iiurlwidth':1280})
    data=json.loads(get('https://commons.wikimedia.org/w/api.php?'+query))
    info=next(iter(data['query']['pages'].values()))['imageinfo'][0]
    # Prefer a Wikimedia thumbnail; fall back to the original on thumbnail failure.
    try: return get(info.get('thumburl') or info['url'])
    except Exception: return get(info['url'])
def write_photo(image,path,max_width,target_bytes):
    image=image.copy(); image.thumbnail((max_width,max_width),Image.Resampling.LANCZOS)
    for size_factor in (1,.85,.7):
        candidate=image.copy(); candidate.thumbnail((int(max_width*size_factor),int(max_width*size_factor)),Image.Resampling.LANCZOS)
        for q in (78,72,65,58,50,42):
            buffer=io.BytesIO(); candidate.save(buffer,'WEBP',quality=q,method=6)
            if len(buffer.getvalue())<=target_bytes:
                path.write_bytes(buffer.getvalue()); return
    path.write_bytes(buffer.getvalue())
def install():
    failures=[]
    for row in SOURCES:
        slug=row['slug']; out=DEST/(slug+'.webp')
        if out.exists() and (slug!='kashmir' or (DEST/'hero-kashmir.webp').exists()):
            try:
                with Image.open(out) as img: img.verify()
                print('Already installed:',slug); continue
            except Exception: pass
        try:
            for attempt in range(3):
                try: raw=acquire(row); break
                except Exception:
                    if attempt==2: raise
                    time.sleep(3*(attempt+1))
            if len(raw)>50_000_000: raise ValueError('Source exceeds 50 MB')
            with Image.open(io.BytesIO(raw)) as source:
                image=ImageOps.exif_transpose(source).convert('RGB')
            if slug=='kashmir': write_photo(image,DEST/'hero-kashmir.webp',1280,140_000)
            write_photo(image,out,800,65_000)
            print(f'{slug}: {out.stat().st_size/1024:.1f} KB')
        except Exception as exc:
            failures.append(slug); print(f'FAILED {slug}: {exc}',file=sys.stderr)
        time.sleep(1)
    if failures:
        print('Some photos could not be downloaded; existing visual fallbacks remain:', ', '.join(failures)); return 1
    print('Complete: local WebP photographs installed. The website detects them automatically; no source files changed.')
    return 0
if __name__=='__main__': sys.exit(install())
