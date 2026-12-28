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
    'pomiary-stan': ('karty', [('profil-stan.jpg', 1530, 2600, []), ('profil-stan.jpg', 3370, 4300, [(500, 3790, 830, 3880)])]),
    'kuweta': ('karty', [('kuweta.jpg', 280, 650, []), ('kuweta.jpg', 2205, 3345, [])]),
    'terminy-historia': ('karty', [('profil-terminy.jpg', 2080, 3060, []), ('profil-terminy.jpg', 4930, 5600, [])]),
    'opieka': ('karty', [('pulpit.jpg', 1095, 1775, []), ('opiekun.jpg', 255, 950, [])]),
    'przypomnienia': ('karty', [('pulpit.jpg', 2760, 3720, []), ('ust-przypomnienia.jpg', 2290, 3200, [])]),
    'kalendarz-kopia': ('kol', [('pulpit-kalendarz.jpg', 4640, 6440, []), ('ust-kopia.jpg', 500, 2120, [])]),
    'wspolpraca': ('karty', [('ust-wspolpraca.jpg', 500, 810, []), ('ust-wspolpraca.jpg', 2220, 2760, [])]),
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
        H = 540 - 2 * 34 - 14
        ks = [H / (y1 - y0) for _, y0, y1, _ in frs]
        ws = [1080 * k for k in ks]; gap = 26
        x = (540 - sum(w + 14 for w in ws) - gap) / 2
        for (f, y0, y1, hl), k, w in zip(frs, ks, ws):
            out += (f'<div class="ph" style="left:{x}px;top:34px;width:{w}px;height:{H}px"><div class="sc" style="height:{H}px">'
                    f'<img src="{img(f, y0, y1)}" style="width:{w}px">{marks(hl, y0, k)}</div></div>')
            x += w + 14 + gap
    elif lay == 'karty':
        gap = 16; avail = 540 - 2 * 30 - gap; tot = sum(y1 - y0 for _, y0, y1, _ in frs)
        w = min(470, avail / tot * 1080); k = w / 1080
        top = (540 - tot * k - gap) / 2
        for f, y0, y1, hl in frs:
            h = (y1 - y0) * k
            out += f'<div class="fr" style="top:{top}px;left:{(540-w)/2}px;width:{w}px;height:{h}px"><img src="{img(f, y0, y1)}" style="width:{w}px">{marks(hl, y0, k)}</div>'
            top += h + gap
    else:  # 'kol'
        gap = 18; H = 540 - 2 * 30
        ks = [min(H / (y1 - y0), (540 - 2 * 24 - gap) / 2 / 1080) for _, y0, y1, _ in frs]
        ws = [1080 * k for k in ks]; x = (540 - sum(ws) - gap) / 2
        for (f, y0, y1, hl), k, w in zip(frs, ks, ws):
            h = (y1 - y0) * k
            out += f'<div class="fr" style="top:{(540-h)/2}px;left:{x}px;width:{w}px;height:{h}px"><img src="{img(f, y0, y1)}" style="width:{w}px">{marks(hl, y0, k)}</div>'
            x += w + gap
    return out

shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    pg = b.new_page(viewport={'width': 540, 'height': 540}, device_scale_factor=2)
    for i, (slug, (lay, frs)) in enumerate(S.items(), 1):
        pg.set_content(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="c">{PAWS}{body(lay, frs)}</div></body></html>')
        pg.wait_for_timeout(150)
        pg.screenshot(path=f'{OUT}/{i:02d}_{slug}.jpg', type='jpeg', quality=92)
    b.close()
print(len(S), 'grafik w', OUT)
