"""Kwadratowe grafiki KitkuApp (1080×1080) – po dwa ekrany albo fragmenty na jednym obrazku, bez tekstów,
tło jak w galeria.py. Zrzuty w tools/galeria-src/ (poza repo).
    python3 tools/kwadraty.py
→ tools/promo-out/kwadraty/NN_slug.jpg (poza repo)."""
import os, base64, shutil
from PIL import Image
from playwright.sync_api import sync_playwright
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
SRC = os.path.join(ROOT, 'tools/galeria-src'); OUT = os.path.join(ROOT, 'tools/promo-out/kwadraty')

# slug → (układ, [(plik, y0, y1, [wyróżnienia (x0, y0, x1, y1)])]) – piksele zrzutu
#   'tel'  – dwa ekrany w ramkach telefonu obok siebie
#   'karty' – dwa fragmenty jeden pod drugim
#   'kol'  – dwa fragmenty obok siebie
S = {
    'pulpit-zwierzaki': ('tel', [('pulpit.jpg', 100, 2330, []), ('zwierzaki.jpg', 100, 2330, [])]),
    'wyniki-import': ('tel', [('wyniki.jpg', 100, 2330, []), ('dane.jpg', 100, 2330, [(45, 640, 1035, 760)])]),
    # 'siatka' – dwie kolumny po dwa fragmenty (pierwsze dwa = lewa kolumna)
    'pomiary-stan-kuweta': ('siatka', [('profil-stan.jpg', 1530, 2600, []), ('profil-stan.jpg', 3370, 4300, [(500, 3790, 830, 3880)]),
                                       ('kuweta.jpg', 280, 650, []), ('kuweta.jpg', 2205, 3345, [])]),
    'terminy-przypomnienia': ('siatka', [('profil-terminy.jpg', 2080, 3060, []), ('profil-terminy.jpg', 4930, 5600, []),
                                         ('pulpit.jpg', 2760, 3720, []), ('ust-przypomnienia.jpg', 2290, 3200, [])]),
    'opieka-wspolpraca': ('siatka', [('pulpit.jpg', 1095, 1775, []), ('opiekun.jpg', 255, 950, []),
                                     ('ust-wspolpraca.jpg', 500, 810, []), ('ust-wspolpraca.jpg', 2220, 2760, [])]),
    'kalendarz-kopia': ('kol', [('pulpit-kalendarz.jpg', 4640, 6440, []), ('ust-kopia.jpg', 500, 2120, [])]),
}

PAW = 'M12 13c-2.8 0-5 2.4-5 4.4 0 1.5 1.2 2.1 2.6 2.1 1 0 1.6-.4 2.4-.4s1.4.4 2.4.4c1.4 0 2.6-.6 2.6-2.1 0-2-2.2-4.4-5-4.4zM6.5 12.5a2 2.4 0 1 0 0-.01zM9.5 8.5a2 2.6 0 1 0 0-.01zM14.5 8.5a2 2.6 0 1 0 0-.01zM17.5 12.5a2 2.4 0 1 0 0-.01z'
PAWS = ''.join(f'<svg style="position:absolute;left:{x}px;top:{y}px;width:{s}px;transform:rotate({r}deg);opacity:.08" viewBox="0 0 24 24"><path fill="#fff" d="{PAW}"/></svg>'
               for x, y, r, s in [(14, 20, -20, 40), (488, 14, 25, 36), (492, 470, -15, 44), (6, 484, 18, 40)])
def img(f, y0, y1):
    im = Image.open(os.path.join(SRC, f)).convert('RGB').crop((0, y0, 1080, min(y1, Image.open(os.path.join(SRC, f)).height)))
    p = '/tmp/kwadrat-crop.jpg'; im.save(p, quality=93)
    return 'data:image/jpeg;base64,' + base64.b64encode(open(p, 'rb').read()).decode()
def marks(hl, y0, k):
    return ''.join(f'<div class="hl" style="left:{a*k-4}px;top:{(b-y0)*k-4}px;width:{(c-a)*k+8}px;height:{(d-b)*k+8}px"></div>' for a, b, c, d in hl)

CSS = '''html,body{margin:0}.c{width:540px;height:540px;position:relative;overflow:hidden;
background:radial-gradient(ellipse at 15% 0%,rgba(20,120,130,.55),transparent 60%),radial-gradient(ellipse at 100% 100%,rgba(194,123,152,.35),transparent 55%),linear-gradient(135deg,#0B5A64,#123A52 55%,#172040)}
.ph{position:absolute;background:#0C1220;border-radius:30px;padding:7px;box-shadow:0 20px 50px rgba(0,0,0,.45),inset 0 0 0 2px rgba(255,255,255,.12)}
.sc{position:relative;border-radius:24px;overflow:hidden}img{display:block}
.fr{position:absolute;border-radius:18px;overflow:hidden;box-shadow:0 16px 40px rgba(0,0,0,.45),0 0 0 2px rgba(255,255,255,.14)}
.hl{position:absolute;border:3px solid #E0AFC0;border-radius:12px;box-shadow:0 0 0 4px rgba(224,175,192,.35)}'''

def body(lay, frs):
    out = ''
    if lay == 'tel':
        H = 540 - 2 * 44 - 14
        ks = [H / (y1 - y0) for _, y0, y1, _ in frs]
        ws = [1080 * k for k in ks]; gap = 26
        x = (540 - sum(w + 14 for w in ws) - gap) / 2
        for (f, y0, y1, hl), k, w in zip(frs, ks, ws):
            out += (f'<div class="ph" style="left:{x}px;top:44px;width:{w}px;height:{H}px"><div class="sc" style="height:{H}px">'
                    f'<img src="{img(f, y0, y1)}" style="width:{w}px">{marks(hl, y0, k)}</div></div>')
            x += w + 14 + gap
    elif lay == 'karty':
        gap = 16; avail = 540 - 2 * 42 - gap; tot = sum(y1 - y0 for _, y0, y1, _ in frs)
        w = min(440, avail / tot * 1080); k = w / 1080
        top = (540 - tot * k - gap) / 2
        for f, y0, y1, hl in frs:
            h = (y1 - y0) * k
            out += f'<div class="fr" style="top:{top}px;left:{(540-w)/2}px;width:{w}px;height:{h}px"><img src="{img(f, y0, y1)}" style="width:{w}px">{marks(hl, y0, k)}</div>'
            top += h + gap
    elif lay == 'siatka':
        gap = 14; colw = (540 - 2 * 42 - gap) / 2; H = 540 - 2 * 42
        cols = [frs[:2], frs[2:]]
        k = min(min(colw / 1080, (H - gap) / sum(y1 - y0 for _, y0, y1, _ in c)) for c in cols)
        w = 1080 * k; x = (540 - 2 * w - gap) / 2
        for c in cols:
            hs = [(y1 - y0) * k for _, y0, y1, _ in c]; top = (540 - sum(hs) - gap) / 2
            for (f, y0, y1, hl), h in zip(c, hs):
                out += f'<div class="fr" style="top:{top}px;left:{x}px;width:{w}px;height:{h}px;border-radius:14px"><img src="{img(f, y0, y1)}" style="width:{w}px">{marks(hl, y0, k)}</div>'
                top += h + gap
            x += w + gap
    else:  # 'kol'
        gap = 18; H = 540 - 2 * 42
        ks = [min(H / (y1 - y0), (540 - 2 * 42 - gap) / 2 / 1080) for _, y0, y1, _ in frs]
        ws = [1080 * k for k in ks]; x = (540 - sum(ws) - gap) / 2
        for (f, y0, y1, hl), k, w in zip(frs, ks, ws):
            h = (y1 - y0) * k
            out += f'<div class="fr" style="top:{(540-h)/2}px;left:{x}px;width:{w}px;height:{h}px"><img src="{img(f, y0, y1)}" style="width:{w}px">{marks(hl, y0, k)}</div>'
            x += w + gap
    return out

def asset(f, y0=None, y1=None, x0=0, x1=None):
    im = Image.open(os.path.join(SRC if f != 'ikona.png' else ROOT, f)).convert('RGB')
    if y0 is not None: im = im.crop((x0, y0, x1 or im.width, y1))
    p = '/tmp/kwadrat-asset.jpg'; im.save(p, quality=93)
    return 'data:image/jpeg;base64,' + base64.b64encode(open(p, 'rb').read()).decode()
def photo(y0, y1, x0=682, x1=995):
    return f'<img src="{asset("zwierzaki.jpg", y0, y1, x0, x1)}" style="width:96px;height:96px;border-radius:50%;object-fit:cover;display:inline-block;vertical-align:middle;box-shadow:0 10px 26px rgba(0,0,0,.4),0 0 0 4px #E0AFC0;margin:0 -7px">'
ICON = lambda s: (f'<div style="width:{s}px;height:{s}px;border-radius:{s*.24}px;overflow:hidden;margin:0 auto;box-shadow:0 18px 40px rgba(0,0,0,.4),0 0 0 2px rgba(255,255,255,.18);'
                  f'background:linear-gradient(135deg,#0B5A64,#172040)"><img src="{asset("ikona.png")}" style="width:{s*1.5}px;margin:-{s*.25}px"></div>')
CHIP = 'display:inline-block;background:rgba(255,255,255,.12);color:#fff;border:1.5px solid rgba(255,255,255,.28);border-radius:999px;padding:6px 12px;font-size:14px;font-weight:600;margin:3px'
COVER = f'''<div style="position:absolute;top:50%;left:0;right:0;transform:translateY(-50%);text-align:center">{ICON(84)}
<div style="color:#fff;font-size:44px;font-weight:800;letter-spacing:-1px;margin-top:16px;font-family:Inter,system-ui,sans-serif">KitkuApp</div>
<div style="color:#E8C1CE;font-size:20px;line-height:1.3;margin-top:6px;font-weight:600;font-family:Inter,system-ui,sans-serif">Zdrowie kotów i psów<br>w jednym miejscu</div>
<div style="margin-top:22px">{photo(487, 800)}{photo(1012, 1320)}{photo(1530, 1838)}</div>
<div style="margin-top:20px;font-family:Inter,system-ui,sans-serif"><span style="{CHIP}">Za darmo</span><span style="{CHIP}">Bez reklam</span><span style="{CHIP}">Dane w telefonie</span></div></div>'''
END = f'''<div style="position:absolute;top:50%;left:0;right:0;transform:translateY(-50%);text-align:center;font-family:Inter,system-ui,sans-serif">{ICON(96)}
<div style="color:#fff;font-size:34px;font-weight:800;letter-spacing:-.5px;margin-top:22px;line-height:1.15">Zadbaj o zdrowie<br>swojego stada</div>
<div style="color:#E8C1CE;font-size:17px;margin-top:12px">Aplikacja na Androida · za darmo · bez reklam</div>
<div style="display:inline-block;margin-top:24px;background:#fff;color:#123A52;font-size:18px;font-weight:700;padding:12px 22px;border-radius:999px;box-shadow:0 14px 34px rgba(0,0,0,.35)">pspik.github.io/kitkuapp</div>
<div style="color:#fff;font-size:20px;font-weight:700;margin-top:16px">Link w bio ↑</div></div>'''
shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    pg = b.new_page(viewport={'width': 540, 'height': 540}, device_scale_factor=2)
    for name, inner in (('00_okladka', COVER), (f'{len(S) + 1:02d}_koniec', END)):
        pg.set_content(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="c">{PAWS}{inner}</div></body></html>')
        pg.wait_for_timeout(150); pg.screenshot(path=f'{OUT}/{name}.jpg', type='jpeg', quality=92)
    for i, (slug, (lay, frs)) in enumerate(S.items(), 1):
        pg.set_content(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="c">{PAWS}{body(lay, frs)}</div></body></html>')
        pg.wait_for_timeout(150)
        pg.screenshot(path=f'{OUT}/{i:02d}_{slug}.jpg', type='jpeg', quality=92)
    b.close()
print(len(S), 'grafik w', OUT)
