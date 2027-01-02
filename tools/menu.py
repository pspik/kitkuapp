"""Wspólne menu ☰ (Twórcy / Podręcznik użytkownika / Lista zmian / Kontakt) i górny pasek dla stron kitku.app.
Używają go tools/tworcy.py (Twórcy, strony główne, polityka prywatności), tools/build.py (zmiany) i tools/podrecznik/build_page.py."""

CSS = """.mb{flex:none;width:42px;height:42px;border-radius:12px;border:1.5px solid var(--line);background:none;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:5px;cursor:pointer;padding:0}
.mb i{display:block;width:18px;height:2px;border-radius:2px;background:var(--ink);transition:transform .2s,opacity .2s}
.mb[aria-expanded=true]{background:var(--teal);border-color:var(--teal)}.mb[aria-expanded=true] i{background:#fff}
.mb[aria-expanded=true] i:nth-child(1){transform:translateY(7px) rotate(45deg)}.mb[aria-expanded=true] i:nth-child(2){opacity:0}.mb[aria-expanded=true] i:nth-child(3){transform:translateY(-7px) rotate(-45deg)}
.mb:focus-visible,.menu a:focus-visible{outline:3px solid var(--pink);outline-offset:2px}
nav .in{position:relative}
.menu{display:none;position:absolute;top:calc(100% + 6px);right:max(5vw,18px);width:min(330px,calc(100vw - 36px));background:var(--bg);border:1px solid var(--line);border-radius:18px;box-shadow:0 14px 40px rgba(0,0,0,.2);padding:8px}
.menu.open{display:block}
.menu a{display:flex;justify-content:flex-end;align-items:center;text-align:right;padding:13px 16px;border-radius:12px;font-weight:700;font-size:17px;color:var(--ink);text-decoration:none}
.menu a+a{border-top:1px solid var(--line)}.menu a:hover{background:var(--card)}
#dim{display:none;position:fixed;inset:0;z-index:19;background:rgba(10,20,30,.35)}#dim.open{display:block}"""

JS = """(()=>{const b=document.getElementById('mb'),m=document.getElementById('menu'),d=document.getElementById('dim');
const set=o=>{b.setAttribute('aria-expanded',o);m.classList.toggle('open',o);d.classList.toggle('open',o)};
b.onclick=()=>set(b.getAttribute('aria-expanded')!=='true');d.onclick=()=>set(false);
m.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>set(false)));
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&m.classList.contains('open')){set(false);b.focus()}})})();"""

LABELS = {
    "pl": ("Menu", ["Twórcy", "Podręcznik użytkownika", "Lista zmian", "Kontakt"]),
    "en": ("Menu", ["Developer Team", "User guide", "Changelog", "Contact"]),
}


def html(lang, hrefs):
    label, items = LABELS[lang]
    links = "".join(f'<a href="{h}">{t}</a>' for t, h in zip(items, hrefs))
    return (f'<button class="mb" id="mb" type="button" aria-label="{label}" aria-expanded="false" aria-controls="menu"><i></i><i></i><i></i></button>'
            f'<div class="menu" id="menu">{links}</div>')


# Górny pasek (logo, PL · EN, ☰) dla podstron bez własnego paska: zmiany, podręcznik, polityka prywatności.
# Zmienne kolorów są w .kbar, więc pasek wygląda tak samo na każdej stronie.
BAR_CSS = """.kbar{--bg:light-dark(#ffffff,#0F1520);--ink:light-dark(#16201c,#e7eeeb);--mut:light-dark(#56606a,#a3adbb);--line:light-dark(#dfe3ea,#263042);--card:light-dark(#f3f6f7,#18202e);--teal:#0B5A64;--pink:#E0AFC0;position:sticky;top:0;z-index:20;backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);background:light-dark(rgba(255,255,255,.82),rgba(15,21,32,.82));border-bottom:1px solid var(--line);font-family:Inter,system-ui,sans-serif;line-height:1.4}
.kbar .kin{position:relative;max-width:1180px;margin:0 auto;padding:0 max(5vw,18px);display:flex;align-items:center;gap:14px;height:60px}
.kbar .logo{display:flex;align-items:center;gap:10px;font-weight:800;font-size:19px;color:var(--ink);text-decoration:none;margin-inline-end:auto}
.kbar .logo img{width:32px;height:32px;border-radius:50%}
.kbar .lang{white-space:nowrap;font-size:15px;font-weight:700;color:var(--mut);text-decoration:none;border:1.5px solid var(--line);border-radius:999px;padding:5px 12px}
.kbar .lang b{color:var(--ink)}
.kbar .lang:focus-visible,.kbar .logo:focus-visible{outline:3px solid var(--pink);outline-offset:2px}
""" + CSS


def bar(lang, up, home, lang_href, hrefs):
    """up – ścieżka do katalogu głównego strony (np. '../'), home – strona główna w tym języku."""
    if lang == "pl":
        sw = f'<a class="lang" href="{lang_href}" hreflang="en" title="English version">PL · <b lang="en">EN</b></a>'
    else:
        sw = f'<a class="lang" href="{lang_href}" hreflang="pl" lang="pl" title="Polska wersja strony">PL · <b>EN</b></a>'
    return (f'<div class="kbar"><div class="kin"><a class="logo" href="{home}"><img src="{up}ikona.png" alt="" width="32" height="32">KitkuApp</a>'
            f'{sw}{html(lang, hrefs)}</div></div><div id="dim"></div>')
