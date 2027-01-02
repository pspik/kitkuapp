"""Buduje strony „Twórcy” (tworcy/) i „Developer Team” (en/team/) oraz wstawia menu ☰
na stronach głównych między <!--MENU--> … <!--/MENU-->, <!--MENUCSS--> … i <!--MENUJS--> ….
Zdjęcia: img/tworcy/kot1..6.jpg (400×400, bez EXIF). Uruchom: python3 tools/tworcy.py"""
import pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import menu

root = pathlib.Path(__file__).resolve().parent.parent
GC = '<script data-goatcounter="https://kitkuapp.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>'

# (zdjęcie, strona, średnica px, przesunięcie w dół px) – rozrzucone „losowo”, ale stale
FOTO = [(1, "r", 150, -8), (3, "l", 118, 14), (6, "r", 132, 0), (2, "l", 142, 4), (4, "r", 112, 22), (5, "l", 126, 0)]

T = {
    "pl": dict(
        path="tworcy/index.html", url="https://kitku.app/tworcy/", up="../", lang_href="../en/team/", other="en",
        title="KitkuApp – twórcy", h1="Twórcy", sub="Kto stoi za KitkuApp",
        desc="Kto stworzył KitkuApp: opiekun sześciu przygarniętych kotów, a do tego testerzy – lekarze weterynarii, behawioryści, dietetycy i opiekunowie kotów oraz psów.",
        locale="pl_PL", og="https://kitku.app/img/og.jpg",
        lang_link='<a class="lang" href="../en/team/" hreflang="en" title="English version">PL · <b lang="en">EN</b></a>',
        menu=["./", "../podrecznik/", "../zmiany/", "../#kontakt"], home="../", back="← KitkuApp",
        alt=["Pręgowany kot leży na oparciu krzesła", "Szylkretowa kotka w smudze słońca", "Czarny kot śpi przy kominku",
             "Biało-bury kot mruży oczy w słońcu", "Łapki szylkretowej kotki z różowymi poduszkami", "Czarno-biały kot dostaje smakołyk z ręki"],
        p=["Jestem kociarzem dość na poważnie (6 przygarniętych kotów, osiatkowane catio większe niż dom, różne diety BACF zależne od alergii kotów itp.).",
           "Brakowało mi aplikacji, która zastąpiłaby wertowanie kartotek zwierzaków, ale przy okazji obsługiwała też diety, zapisy z kuwet i przypomnienia o lekach, obcinaniu pazurków, czyszczeniu uszu czy badaniach kontrolnych.",
           "Więc usiadłem i zrobiłem appkę na Androida, oczywiście posiłkując się przy kodowaniu Claudem.",
           "Wielu danych w różnych standardach dostarczyło mi dbanie o własne zwierzaki, które widzicie na tej stronie.",
           "Jednak równie wiele pomogło mi grono testerów z fazy zamkniętej, w tym lekarze weterynarii, behawioryści, dietetycy oraz inni troskliwi opiekunowie, zarówno kotów, jak i psów."],
        thanks="Dzięki raz jeszcze dla całego stada!"),
    "en": dict(
        path="en/team/index.html", url="https://kitku.app/en/team/", up="../../", lang_href="../../tworcy/", other="pl",
        title="KitkuApp – developer team", h1="Developer Team", sub="Who’s behind KitkuApp",
        desc="Who made KitkuApp: the carer of six rescued cats, plus the testers – vets, behaviourists, nutritionists and carers of cats and dogs.",
        locale="en_GB", og="https://kitku.app/img/og-en.jpg",
        lang_link='<a class="lang" href="../../tworcy/" hreflang="pl" lang="pl" title="Polska wersja strony">PL · <b>EN</b></a>',
        menu=["./", "../guide/", "../changelog/", "../#contact"], home="../", back="← KitkuApp",
        alt=["Tabby cat lying on the back of a chair", "Tortoiseshell cat in a patch of sunlight", "Black cat asleep by the fireplace",
             "White and tabby cat squinting in the sun", "Tortoiseshell cat’s paws with pink pads", "Black and white cat taking a treat from a hand"],
        p=["I’m a fairly serious cat person (6 rescued cats, a netted catio bigger than the house, different BACF diets depending on the cats’ allergies, and so on).",
           "I was missing an app that would replace leafing through my pets’ medical records, but would also handle diets, litter box logs and reminders about medication, claw trimming, ear cleaning and check-ups.",
           "So I sat down and built an Android app – with a little help from Claude with the coding, of course.",
           "Caring for my own pets, whom you can see on this page, gave me lots of data in many different formats.",
           "But just as much help came from the closed testing group, including vets, behaviourists, nutritionists and other caring owners of both cats and dogs."],
        thanks="Thanks again to the whole gang!"),
}

STYLE = """:root{color-scheme:light dark;--bg:light-dark(#ffffff,#0F1520);--ink:light-dark(#16201c,#e7eeeb);--mut:light-dark(#56606a,#a3adbb);--card:light-dark(#f3f6f7,#18202e);--line:light-dark(#dfe3ea,#263042);--acc:light-dark(#0B5A64,#E0AFC0);--teal:#0B5A64;--pink:#E0AFC0}
*{box-sizing:border-box;min-width:0}body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.7 Inter,system-ui,sans-serif}a{color:var(--acc)}
.in{max-width:1180px;margin:0 auto;padding:0 max(5vw,18px)}
nav{position:sticky;top:0;z-index:20;backdrop-filter:blur(12px);background:light-dark(rgba(255,255,255,.82),rgba(15,21,32,.82));border-bottom:1px solid var(--line)}
nav .in{display:flex;align-items:center;gap:14px;height:60px}
nav .logo{display:flex;align-items:center;gap:10px;font-weight:800;font-size:19px;color:var(--ink);text-decoration:none;margin-inline-end:auto}
nav .logo img{width:32px;height:32px;border-radius:50%}
.lang{white-space:nowrap;font-size:15px;font-weight:700;color:var(--mut);text-decoration:none;border:1.5px solid var(--line);border-radius:999px;padding:5px 12px}.lang b{color:var(--ink)}
main{max-width:720px;margin:0 auto;padding:clamp(28px,5vw,56px) max(5vw,18px) 72px}
h1{font-size:clamp(34px,6vw,52px);line-height:1.05;letter-spacing:-.02em;margin:0}
.sub{color:var(--mut);margin:6px 0 clamp(20px,4vw,34px);font-size:18px}
main p{margin:0 0 1.1em}
.c{display:block;width:calc(var(--s)*1px);height:calc(var(--s)*1px);border-radius:50%;object-fit:cover;shape-outside:circle(50%);shape-margin:12px;border:4px solid var(--bg);box-shadow:0 0 0 2.5px var(--pink)}
.l{float:left;margin:4px 22px 10px 0}.r{float:right;margin:4px 0 10px 22px}
.thanks{font-weight:800;font-size:clamp(20px,3vw,24px);color:var(--acc);padding-top:.2em}
.end{clear:both;padding-top:28px}
@media(max-width:520px){.c{width:calc(var(--s)*.74px);height:calc(var(--s)*.74px);shape-margin:8px}.l{margin-right:14px}.r{margin-left:14px}}"""


def page(lang):
    t = T[lang]
    body = []
    for i, (n, side, size, dy) in enumerate(FOTO):
        body.append(f'<img class="c {side}" src="{t["up"]}img/tworcy/kot{n}.jpg" alt="{t["alt"][n-1]}" width="{size}" height="{size}" '
                    f'style="--s:{size};margin-top:{dy}px" loading="{"eager" if i < 2 else "lazy"}">')
        body.append(f"<p>{t['p'][i]}</p>" if i < 5 else f'<p class="thanks">{t["thanks"]}</p>')
    pl, en = "https://kitku.app/tworcy/", "https://kitku.app/en/team/"
    return f"""<!DOCTYPE html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t["title"]}</title><meta name="description" content="{t["desc"]}"><link rel="icon" href="{t["up"]}ikona.png">
<link rel="canonical" href="{t["url"]}">
<link rel="alternate" hreflang="pl" href="{pl}"><link rel="alternate" hreflang="en" href="{en}"><link rel="alternate" hreflang="x-default" href="{pl}">
<meta property="og:type" content="website"><meta property="og:site_name" content="KitkuApp"><meta property="og:url" content="{t["url"]}"><meta property="og:title" content="{t["title"]}"><meta property="og:description" content="{t["desc"]}"><meta property="og:image" content="{t["og"]}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:locale" content="{t["locale"]}">
<meta name="twitter:card" content="summary_large_image">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>{STYLE}
{menu.CSS}</style></head><body>
<nav><div class="in"><a class="logo" href="{t["home"]}"><img src="{t["up"]}ikona.png" alt="">KitkuApp</a>
{t["lang_link"]}
{menu.html(lang, t["menu"])}</div></nav><div id="dim"></div>
<main><h1>{t["h1"]}</h1><p class="sub">{t["sub"]}</p>
{chr(10).join(body)}
<p class="end"><a href="{t["home"]}">{t["back"]}</a></p></main>
<script>{menu.JS}</script>
{GC}
</body></html>
"""


for lang in T:
    out = root / T[lang]["path"]
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page(lang), encoding="utf-8")

# menu na stronach głównych
for f, lang, hrefs in [("index.html", "pl", ["tworcy/", "podrecznik/", "zmiany/", "#kontakt"]), ("en/index.html", "en", ["team/", "guide/", "changelog/", "#contact"])]:
    p = root / f
    s = p.read_text(encoding="utf-8")
    for tag, val in [("MENU", menu.html(lang, hrefs) + '</div></nav><div id="dim"></div>'),
                     ("MENUCSS", f"<style>{menu.CSS}</style>"), ("MENUJS", f"<script>{menu.JS}</script>")]:
        s, n = re.subn(rf"<!--{tag}-->.*?<!--/{tag}-->", lambda m: f"<!--{tag}-->{val}<!--/{tag}-->", s, flags=re.S)
        if n != 1:
            sys.exit(f"{f}: brak znaczników <!--{tag}-->")
    p.write_text(s, encoding="utf-8")
# pasek na polityce prywatności (strona statyczna, znaczniki <!--BAR-->, <!--BARCSS-->, <!--BARJS-->)
p = root / "polityka-prywatnosci/index.html"
s = p.read_text(encoding="utf-8")
for tag, val in [("BAR", menu.bar("pl", "../", "../", "#en", ["../tworcy/", "../podrecznik/", "../zmiany/", "../#kontakt"])),
                 ("BARCSS", f"<style>{menu.BAR_CSS}</style>"), ("BARJS", f"<script>{menu.JS}</script>")]:
    s, n = re.subn(rf"<!--{tag}-->.*?<!--/{tag}-->", lambda m: f"<!--{tag}-->{val}<!--/{tag}-->", s, flags=re.S)
    if n != 1:
        sys.exit(f"polityka: brak znaczników <!--{tag}-->")
p.write_text(s, encoding="utf-8")
print("tworcy/, en/team/, menu i pasek na polityce gotowe")
