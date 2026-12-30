"""Obrazki podglądu linku (Open Graph) 1200×630: img/og.jpg (PL) i img/og-en.jpg (EN) ze zrzutów galerii (dane fikcyjne)."""
import base64, pathlib
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parent.parent
def b64(p): return 'data:image/jpeg;base64,' + base64.b64encode((R / p).read_bytes()).decode()
def png(p): return 'data:image/png;base64,' + base64.b64encode((R / p).read_bytes()).decode()
TXT = {
    'og.jpg': ('Zdrowie kota i psa<br>w jednym miejscu', 'Wyniki, wizyty, leki i przypomnienia. Darmowa aplikacja na Androida, bez reklam.'),
    'og-en.jpg': ('Health records for<br>cats and dogs', 'Results, visits, medication and reminders. A free Android app with no ads.'),
}
PH = 'position:absolute;width:250px;border-radius:26px;padding:6px;background:#0C1220;box-shadow:0 18px 44px rgba(0,0,0,.45),inset 0 0 0 2px rgba(255,255,255,.12)'
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    pg = b.new_page(viewport={'width': 1200, 'height': 630})
    for out, (h, sub) in TXT.items():
        pg.set_content(f'''<html><body style="margin:0;width:1200px;height:630px;overflow:hidden;font-family:Inter,system-ui,sans-serif;color:#fff;position:relative;
background:radial-gradient(ellipse at 15% 0%,rgba(20,120,130,.55),transparent 60%),radial-gradient(ellipse at 100% 100%,rgba(194,123,152,.35),transparent 55%),linear-gradient(135deg,#0B5A64,#123A52 55%,#172040)">
<div style="position:absolute;left:70px;top:0;bottom:0;width:560px;display:flex;flex-direction:column;justify-content:center">
 <div style="display:flex;align-items:center;gap:16px;font-size:34px;font-weight:800"><img src="{png('ikona.png')}" style="width:64px;height:64px;border-radius:50%">KitkuApp</div>
 <div style="font-size:54px;font-weight:800;line-height:1.05;letter-spacing:-.02em;margin-top:28px">{h}</div>
 <div style="font-size:24px;line-height:1.4;color:#E8C1CE;margin-top:22px">{sub}</div>
 <div style="margin-top:30px;display:inline-block;align-self:flex-start;background:#fff;color:#123A52;font-size:20px;font-weight:700;padding:12px 22px;border-radius:999px">pspik.github.io/kitkuapp</div>
</div>
<div style="{PH};left:690px;top:90px;transform:rotate(-6deg)"><img src="{b64('img/02_zwierzaki.jpg')}" style="width:100%;border-radius:21px;display:block"></div>
<div style="{PH};left:870px;top:40px;z-index:2"><img src="{b64('img/01_pulpit.jpg')}" style="width:100%;border-radius:21px;display:block"></div>
</body></html>''')
        pg.screenshot(path=str(R / 'img' / out), type='jpeg', quality=86)
    b.close()
print('ok')
