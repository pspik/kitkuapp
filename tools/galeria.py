"""Stylizowane ekrany KitkuApp z prawdziwych zrzutów telefonu (dane fikcyjne z kopii demo).
Zrzuty w tools/galeria-src/ (poza repo – .gitignore), przeskalowane do szerokości 1080 px; nazwy jak w P poniżej.
    python3 tools/galeria.py
→ img/NN_slug.jpg (540×960) i img/NN_slug-duzy.jpg (1080×1920) + galeria w index.html (strona),
  tools/promo-out/google-play/ (1080×1920, pierwsze 8 = zestaw do sklepu, reszta = dodatkowe),
  tools/promo-out/instagram/ (1080×1350, karuzela: okładka, funkcje, zakończenie) – katalog poza repo."""
import os, re, base64, shutil
from PIL import Image
from playwright.sync_api import sync_playwright
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
SRC = os.path.join(ROOT, 'tools/galeria-src'); OUT = os.path.join(ROOT, 'img'); PROMO = os.path.join(ROOT, 'tools/promo-out')

# Panel: slug → (tytuł, podtytuł, alt, układ). Układy:
#   ('tel', plik, y0, y1, [wyróżnienia], zoom)  – ekran w ramce telefonu (może wychodzić poza dół grafiki);
#        zoom = (x0, y0, x1, y1, etykieta) – powiększony fragment tego samego zrzutu na tle telefonu
#   ('karty', [(plik, y0, y1, [wyróżnienia]), …]) – fragmenty jeden pod drugim
#   ('stary', plik) – gotowy panel 1080×1920 (tylko strona, do czasu nowych zrzutów)
# wyróżnienie: (x0, y0, x1, y1, etykieta) w pikselach zrzutu
P = {
    'pulpit': ('Zdrowie całego stada<br>na jednym ekranie', 'Najpierw to, co wymaga uwagi', 'Pulpit KitkuApp: stan zdrowia wszystkich zwierzaków i zaległe badanie psa',
               ('tel', 'pulpit.jpg', 100, 2600, [], (45, 1985, 1035, 2480, 'zaległe badanie'))),
    'zwierzaki': ('Koty i psy<br>w jednym miejscu', 'Każdy zwierzak ma swoją kartotekę', 'Lista kotów i psów w aplikacji z terminami badań',
                  ('tel', 'zwierzaki.jpg', 100, 2000, [(80, 1785, 320, 1880, 'termin wkrótce')], None)),
    'profil': ('Pomiary domowe<br>i stan zdrowia', 'Kuweta, oddechy, ciśnienie – jednym dotknięciem', 'Profil kota: pomiary domowe i stan zdrowia z wynikiem powyżej normy',
               ('karty', [('profil-stan.jpg', 1530, 2600, []), ('profil-stan.jpg', 3370, 4300, [(500, 3790, 830, 3880, 'powyżej normy')])])),
    'kuweta': ('Kuweta<br>pod kontrolą', 'Odstępy między wypróżnieniami i ryzyko zaparcia', 'Statystyki kuwety kota: odstępy między wypróżnieniami i ryzyko zaparcia',
               ('karty', [('kuweta.jpg', 280, 650, []), ('kuweta.jpg', 1240, 1420, []), ('kuweta.jpg', 1480, 1800, [])])),
    'purina': ('Kał w skali<br>Purina', 'Norma, luźne i twarde – widać od razu', 'Ocena kału kota w skali Purina z podsumowaniem dni',
               ('karty', [('kuweta.jpg', 2205, 3345, [])])),
    'terminy': ('Terminy badań<br>pod kontrolą', 'Widać, ile zostało do kolejnego badania', 'Terminy badań kota i historia wizyt w profilu',
                ('karty', [('profil-terminy.jpg', 2080, 3060, []), ('profil-terminy.jpg', 4930, 5600, [])])),
    'dieta': ('Dieta, fizjoterapia<br>i notatki', 'Cała opieka w profilu zwierzaka', 'Dieta, fizjoterapia i notatki w profilu zwierzaka',
              ('stary', 'stare-opieka.jpg')),
    'wyniki': ('Wyniki<br>na wykresach', 'Norma i zmiany w czasie dla każdego parametru', 'Wykres wyniku badania krwi z zakresem normy',
               ('tel', 'wyniki.jpg', 100, 2050, [], None)),
    'leki': ('Leki<br>i ich zapasy', 'Według godzin, z ostrzeżeniem o końcu zapasu', 'Leki zwierzaka według godzin podawania i zapas leku',
             ('stary', 'stare-leki.jpg')),
    'kalendarz': ('Wszystko<br>w kalendarzu', 'Wizyty, terminy i objawy – z filtrem zwierzaków', 'Kalendarz wizyt, terminów badań i objawów zwierzaków',
                  ('karty', [('pulpit-kalendarz.jpg', 4640, 6440, [])])),
    'przypomnienia': ('Przypomnienia<br>na czas', 'Leki, dobrostan, zapasy i własne sprawy', 'Przypomnienia o lekach, dobrostanie i kończącym się zapasie',
                      ('karty', [('pulpit.jpg', 2760, 3720, []), ('ust-przypomnienia.jpg', 2290, 3200, [])])),
    'import': ('Wyniki<br>bez przepisywania', 'PDF, skan albo zdjęcie – odczyt w telefonie', 'Import wyników badań weterynaryjnych z pliku PDF lub zdjęcia',
               ('tel', 'dane.jpg', 100, 2100, [(45, 640, 1035, 760, '')], None)),
    'opieka-dzis': ('Opieka,<br>która cieszy', 'Kółka opieki, poziomy i odznaki', 'Codzienna opieka nad zwierzakami: kółka opieki i poziom opiekuna',
                    ('karty', [('pulpit.jpg', 1095, 1775, []), ('opiekun.jpg', 255, 950, [])])),
    'wspolpraca': ('Wspólna<br>opieka', 'Z innymi opiekunami, petsitterem i nowym domem', 'Wspólna opieka nad zwierzakiem z innymi opiekunami i petsitterem',
                   ('karty', [('ust-wspolpraca.jpg', 500, 810, []), ('ust-wspolpraca.jpg', 830, 1480, []), ('ust-wspolpraca.jpg', 2220, 2760, [])])),
    'kopia': ('Twoje dane<br>w Twoim telefonie', 'Bez kont i reklam, kopia na Twoim Dysku', 'Kopia zapasowa danych na Dysku Google i ustawienia prywatności',
              ('karty', [('ust-kopia.jpg', 500, 2120, []), ('ust-aplikacja.jpg', 1985, 2215, [])])),
    'badania': ('Ty ustalasz<br>rytm badań', 'Osobno dla kotów i psów', 'Ustawienia częstotliwości badań osobno dla kotów i psów',
                ('karty', [('ust-badania.jpg', 505, 1975, [])])),
}
# Instagram: mniej miejsca – w części paneli tylko najważniejsze fragmenty
IG_FRAGS = {
    'kuweta': [0, 1], 'profil': [1], 'terminy': [0], 'przypomnienia': [0], 'wspolpraca': [0, 2],
    'kopia': [('ust-kopia.jpg', 740, 1560, []), ('ust-aplikacja.jpg', 1985, 2215, [])],   # własne kadry zamiast indeksów
}
WWW = ['pulpit', 'zwierzaki', 'profil', 'kuweta', 'purina', 'terminy', 'dieta', 'wyniki', 'leki', 'kalendarz', 'przypomnienia', 'import',
       'opieka-dzis', 'wspolpraca', 'kopia', 'badania']
PLAY = ['pulpit', 'zwierzaki', 'profil', 'wyniki', 'przypomnienia', 'import', 'opieka-dzis', 'kopia',   # sklep: maks. 8
        'terminy', 'kalendarz', 'wspolpraca', 'badania', 'kuweta', 'purina']
IG = ['pulpit', 'zwierzaki', 'profil', 'wyniki', 'przypomnienia', 'import', 'opieka-dzis', 'kopia',
      'terminy', 'kalendarz', 'wspolpraca', 'badania', 'kuweta', 'purina']

PAW = 'M12 13c-2.8 0-5 2.4-5 4.4 0 1.5 1.2 2.1 2.6 2.1 1 0 1.6-.4 2.4-.4s1.4.4 2.4.4c1.4 0 2.6-.6 2.6-2.1 0-2-2.2-4.4-5-4.4zM6.5 12.5a2 2.4 0 1 0 0-.01zM9.5 8.5a2 2.6 0 1 0 0-.01zM14.5 8.5a2 2.6 0 1 0 0-.01zM17.5 12.5a2 2.4 0 1 0 0-.01z'
def paws(h):
    pts = [(30, 60, -20, 46), (470, 40, 25, 40), (470, 380, -15, 56), (10, 520, 18, 50), (480, 720, -30, 44), (30, 880, 12, 52)]
    return ''.join(f'<svg style="position:absolute;left:{x}px;top:{y*h/960}px;width:{s}px;transform:rotate({r}deg);opacity:.08" viewBox="0 0 24 24"><path fill="#fff" d="{PAW}"/></svg>'
                   for x, y, r, s in pts)
_cache = {}
def img(f, y0=None, y1=None, x0=0, x1=1080):
    key = (f, y0, y1, x0, x1)
    if key not in _cache and f.endswith('.png'):
        _cache[key] = 'data:image/png;base64,' + base64.b64encode(open(os.path.join(SRC, f), 'rb').read()).decode()
    if key not in _cache:
        im = Image.open(os.path.join(SRC, f)).convert('RGB')
        if y0 is not None: im = im.crop((x0, y0, x1, min(y1, im.height)))
        p = '/tmp/galeria-crop.jpg'; im.save(p, quality=93)
        _cache[key] = 'data:image/jpeg;base64,' + base64.b64encode(open(p, 'rb').read()).decode()
    return _cache[key]
def marks(hl, y0, k, x0=0):
    out = ''
    for a, b, c, d, lab in hl:
        st = f'left:{(a-x0)*k-5}px;top:{(b-y0)*k-5}px;width:{(c-a)*k+10}px;height:{(d-b)*k+10}px'
        side = 'left:-6px;right:auto' if (a + c) / 2 < 540 else ''   # etykieta po stronie środka, żeby nie wyszła poza kadr
        out += f'<div class="hl" style="{st}">' + (f'<span style="{side}">{lab}</span>' if lab else '') + '</div>'
    return out

# formaty: szerokość CSS 540, renderowane ×2
F = {'tel': dict(h=960, t1=44, fs=38, t2=144, ct=205, pw=360, zw=470, ztop=700),
     'ig': dict(h=675, t1=30, fs=32, t2=118, ct=160, pw=320, zw=450, ztop=440)}

def body(lay, fm, slug):
    g = F[fm]; H = g['h']
    if lay[0] == 'tel':
        _, f, y0, y1, hl, zoom = lay
        w = g['pw']; k = w / 1080; h = (y1 - y0) * k
        out = (f'<div class="ph" style="left:{(540-w-20)/2}px;top:{g["ct"]}px;width:{w}px;height:{h+20}px"><div class="sc" style="height:{h}px">'
               f'<img src="{img(f, y0, y1)}" style="width:{w}px">{marks(hl, y0, k)}</div></div>')
        if zoom:
            a, b, c, d, lab = zoom; zw = g['zw']; zk = zw / (c - a)
            out += (f'<div class="fr zm" style="top:{g["ztop"]}px;left:{(540-zw)/2}px;width:{zw}px;height:{(d-b)*zk}px">'
                    f'<img src="{img(f, b, d, a, c)}" style="width:{zw}px">' + (f'<span>{lab}</span>' if lab else '') + '</div>')
        return out
    frags = lay[1]
    if fm == 'ig' and slug in IG_FRAGS: frags = [frags[i] if isinstance(i, int) else i for i in IG_FRAGS[slug]]
    gap = 14; avail = H - g['ct'] - 22 - gap * (len(frags) - 1)
    tot = sum(y1 - y0 for _, y0, y1, _ in frags)
    w = min(470 if fm == 'tel' else 450, avail / tot * 1080); k = w / 1080; out = ''; top = g['ct']
    used = tot * k + gap * (len(frags) - 1); top += max(0, (avail + gap * (len(frags) - 1) - used) / 2)   # wyśrodkowane w pionie
    for f, y0, y1, hl in frags:
        h = (y1 - y0) * k
        out += (f'<div class="fr" style="top:{top}px;left:{(540-w)/2}px;width:{w}px;height:{h}px">'
                f'<img src="{img(f, y0, y1)}" style="width:{w}px">{marks(hl, y0, k)}</div>')
        top += h + gap
    return out

CSS = '''html,body{margin:0}.c{width:540px;position:relative;overflow:hidden;font-family:Inter,'DejaVu Sans',Arial,sans-serif;
background:radial-gradient(ellipse at 15% 0%,rgba(20,120,130,.55),transparent 60%),radial-gradient(ellipse at 100% 100%,rgba(194,123,152,.35),transparent 55%),linear-gradient(135deg,#0B5A64,#123A52 55%,#172040)}
h1{position:absolute;left:0;right:0;text-align:center;margin:0;color:#fff;line-height:1.15;font-weight:700;letter-spacing:-.5px}
p.s{position:absolute;left:24px;right:24px;text-align:center;margin:0;color:#E8C1CE;font-size:19px;line-height:1.3}
.ph{position:absolute;background:#0C1220;border-radius:44px;padding:10px;box-sizing:content-box;box-shadow:0 24px 60px rgba(0,0,0,.45),inset 0 0 0 2px rgba(255,255,255,.12)}
.sc{position:relative;border-radius:34px;overflow:hidden}.sc img,.fr img{display:block}
.fr{position:absolute;border-radius:22px;overflow:hidden;box-shadow:0 18px 44px rgba(0,0,0,.45),0 0 0 2px rgba(255,255,255,.14)}
.zm{overflow:visible;border-radius:20px;box-shadow:0 26px 60px rgba(0,0,0,.55),0 0 0 3px #E0AFC0,0 0 0 8px rgba(224,175,192,.3)}.zm img{border-radius:20px}
.zm span,.hl span{position:absolute;right:-6px;top:-30px;background:#E0AFC0;color:#172040;font-size:14px;font-weight:700;padding:4px 10px;border-radius:999px;white-space:nowrap}
.hl{position:absolute;border:3px solid #E0AFC0;border-radius:16px;box-shadow:0 0 0 4px rgba(224,175,192,.35)}
.n{position:absolute;right:18px;bottom:14px;color:rgba(255,255,255,.55);font-size:13px;font-weight:600}'''
def page(inner, h):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="c" style="height:{h}px">{paws(h)}{inner}</div></body></html>'
def panel(slug, fm, num=''):
    title, sub, _, lay = P[slug]; g = F[fm]
    return page(f'<h1 style="top:{g["t1"]}px;font-size:{g["fs"]}px">{title}</h1><p class="s" style="top:{g["t2"]}px;font-size:{19 if fm == "tel" else 17}px">{sub}</p>'
                + body(lay, fm, slug) + (f'<div class="n">{num}</div>' if num else ''), g['h'])

ICON = lambda s: (f'<div style="width:{s}px;height:{s}px;border-radius:{s*.24}px;overflow:hidden;margin:0 auto;box-shadow:0 18px 40px rgba(0,0,0,.4),0 0 0 2px rgba(255,255,255,.18);'
                  f'background:linear-gradient(135deg,#0B5A64,#172040)"><img src="{img("ikona.png")}" style="width:{s*1.5}px;margin:-{s*.25}px"></div>')
def photo(y0, y1, x0=682, x1=995):
    return f'<img src="{img("zwierzaki.jpg", y0, y1, x0, x1)}" style="width:112px;height:112px;border-radius:50%;object-fit:cover;box-shadow:0 10px 26px rgba(0,0,0,.4),0 0 0 4px #E0AFC0;margin:0 -8px">'
CHIP = 'display:inline-block;background:rgba(255,255,255,.12);color:#fff;border:1.5px solid rgba(255,255,255,.28);border-radius:999px;padding:7px 14px;font-size:15px;font-weight:600;margin:4px'
def ig_cover(total):
    return page(f'''<div style="position:absolute;top:66px;left:0;right:0;text-align:center">{ICON(104)}
<div style="color:#fff;font-size:52px;font-weight:800;letter-spacing:-1px;margin-top:22px">KitkuApp</div>
<div style="color:#E8C1CE;font-size:24px;line-height:1.3;margin-top:8px;font-weight:600">Zdrowie kotów i psów<br>w jednym miejscu</div>
<div style="margin-top:30px">{photo(487, 800)}{photo(1012, 1320)}{photo(1530, 1838)}</div>
<div style="margin-top:28px"><span style="{CHIP}">Za darmo</span><span style="{CHIP}">Bez reklam</span><span style="{CHIP}">Dane w telefonie</span></div></div>
<div style="position:absolute;bottom:20px;left:0;right:0;text-align:center;color:rgba(255,255,255,.75);font-size:16px;font-weight:600">Przesuń, żeby zobaczyć, co potrafi →</div>
<div class="n">1/{total}</div>''', 675)
def ig_end(total):
    return page(f'''<div style="position:absolute;top:120px;left:0;right:0;text-align:center">{ICON(120)}
<div style="color:#fff;font-size:40px;font-weight:800;letter-spacing:-.5px;margin-top:28px;line-height:1.15">Zadbaj o zdrowie<br>swojego stada</div>
<div style="color:#E8C1CE;font-size:20px;margin-top:16px">Aplikacja na Androida · za darmo · bez reklam</div>
<div style="display:inline-block;margin-top:34px;background:#fff;color:#123A52;font-size:21px;font-weight:700;padding:14px 26px;border-radius:999px;box-shadow:0 14px 34px rgba(0,0,0,.35)">pspik.github.io/kitkuapp</div>
<div style="color:rgba(255,255,255,.7);font-size:15px;margin-top:22px">Opis funkcji, podręcznik i link do pobrania</div></div>
<div class="n">{total}/{total}</div>''', 675)

def shot(pg, html, h, path, q=90):
    pg.set_viewport_size({'width': 540, 'height': h}); pg.set_content(html); pg.wait_for_timeout(150)
    pg.screenshot(path=path, type='jpeg', quality=q)

for f in os.listdir(OUT):
    if re.match(r'\d+_.*\.jpg$', f): os.remove(os.path.join(OUT, f))
shutil.rmtree(PROMO, ignore_errors=True)
for d in ('google-play', 'instagram'): os.makedirs(os.path.join(PROMO, d))
cells = []
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    pg = b.new_page(viewport={'width': 540, 'height': 960}, device_scale_factor=2)
    done = {}
    for i, slug in enumerate(WWW, 1):
        n = f'{i:02d}_{slug}'; big = f'{OUT}/{n}-duzy.jpg'
        if P[slug][3][0] == 'stary': shutil.copy(os.path.join(SRC, P[slug][3][1]), big)
        else: shot(pg, panel(slug, 'tel'), 960, big, 86); done[slug] = big
        Image.open(big).resize((540, 960), Image.LANCZOS).save(f'{OUT}/{n}.jpg', quality=86)
        cells.append(f'<a href="img/{n}-duzy.jpg"><img src="img/{n}.jpg" alt="{P[slug][2]}" loading="lazy" width="540" height="960"></a>')
    for i, slug in enumerate(PLAY, 1):
        sub = '' if i <= 8 else 'dodatkowe-'
        shot(pg, panel(slug, 'tel'), 960, f'{PROMO}/google-play/{sub}{i:02d}_{slug}.jpg', 92)
    total = len(IG) + 2
    shot(pg, ig_cover(total), 675, f'{PROMO}/instagram/01_okladka.jpg', 92)
    for i, slug in enumerate(IG, 2):
        shot(pg, panel(slug, 'ig', f'{i}/{total}'), 675, f'{PROMO}/instagram/{i:02d}_{slug}.jpg', 92)
    shot(pg, ig_end(total), 675, f'{PROMO}/instagram/{total:02d}_koniec.jpg', 92)
    b.close()
# angielska strona: te same obrazki, opisy po angielsku (interfejs aplikacji na razie po polsku)
EN_ALT = {'pulpit': 'KitkuApp dashboard: health status of all pets and an overdue dog check-up', 'zwierzaki': 'List of cats and dogs with check-up due dates', 'profil': 'Cat profile: home measurements and health status with a result above range', 'kuweta': 'Cat litter box statistics: time between bowel movements and constipation risk', 'purina': 'Cat faeces scored on the Purina scale with a daily summary', 'terminy': 'Cat check-up due dates and visit history in the profile', 'dieta': 'Diet, physiotherapy and notes in a pet profile', 'wyniki': 'Blood test result chart with the reference range', 'leki': 'Pet medication by dosing time and remaining supply', 'kalendarz': 'Calendar of vet visits, check-up dates and symptoms', 'przypomnienia': 'Reminders for medication, daily care and low supplies', 'import': 'Importing vet test results from a PDF or photo', 'opieka-dzis': 'Daily pet care: care rings and caregiver level', 'wspolpraca': 'Shared pet care with other caregivers and a pet sitter', 'kopia': 'Data backup to Google Drive and privacy settings', 'badania': 'Check-up frequency settings for cats and dogs'}
pe = os.path.join(ROOT, 'en/index.html')
if os.path.exists(pe):
    en_cells = [c.replace('href="img/', 'href="../img/').replace('src="img/', 'src="../img/') for c in cells]
    en_cells = [re.sub(r'alt="[^"]*"', 'alt="' + EN_ALT.get(slug, slug) + ' (app in Polish)"', c) for c, slug in zip(en_cells, WWW)]
    e = open(pe).read()
    e = re.sub(r'<div class="shots">.*?</div>', '<div class="shots">' + ''.join(en_cells) + '</div>', e, count=1, flags=re.S)
    open(pe, 'w').write(e)
p = os.path.join(ROOT, 'index.html'); s = open(p).read()
s = re.sub(r'<div class="shots">.*?</div>', '<div class="shots">' + ''.join(cells) + '</div>', s, count=1, flags=re.S)
open(p, 'w').write(s)
print(len(cells), 'paneli na stronie;', len(PLAY), 'do sklepu;', total, 'na Instagram')
