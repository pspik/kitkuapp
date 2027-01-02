"""Wspólne menu ☰ (Twórcy / Lista zmian / Kontakt) dla stron kitku.app.
Używa go tools/tworcy.py; strony główne (index.html, en/index.html) mają tę samą kopię wstawioną ręcznie."""

CSS = """.mb{flex:none;width:42px;height:42px;border-radius:12px;border:1.5px solid var(--line);background:none;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:5px;cursor:pointer;padding:0}
.mb i{display:block;width:18px;height:2px;border-radius:2px;background:var(--ink);transition:transform .2s,opacity .2s}
.mb[aria-expanded=true]{background:var(--teal);border-color:var(--teal)}.mb[aria-expanded=true] i{background:#fff}
.mb[aria-expanded=true] i:nth-child(1){transform:translateY(7px) rotate(45deg)}.mb[aria-expanded=true] i:nth-child(2){opacity:0}.mb[aria-expanded=true] i:nth-child(3){transform:translateY(-7px) rotate(-45deg)}
.mb:focus-visible,.menu a:focus-visible{outline:3px solid var(--pink);outline-offset:2px}
nav .in{position:relative}
.menu{display:none;position:absolute;top:calc(100% + 6px);right:max(5vw,18px);width:min(330px,calc(100vw - 36px));background:var(--bg);border:1px solid var(--line);border-radius:18px;box-shadow:0 14px 40px rgba(0,0,0,.2);padding:8px}
.menu.open{display:block}
.menu a{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:13px 14px;border-radius:12px;font-weight:700;font-size:17px;color:var(--ink);text-decoration:none}
.menu a+a{border-top:1px solid var(--line)}.menu a:hover{background:var(--card)}
.menu small{color:var(--mut);font-weight:500;font-size:13px;white-space:nowrap}
#dim{display:none;position:fixed;inset:0;z-index:19;background:rgba(10,20,30,.35)}#dim.open{display:block}"""

JS = """(()=>{const b=document.getElementById('mb'),m=document.getElementById('menu'),d=document.getElementById('dim');
const set=o=>{b.setAttribute('aria-expanded',o);m.classList.toggle('open',o);d.classList.toggle('open',o)};
b.onclick=()=>set(b.getAttribute('aria-expanded')!=='true');d.onclick=()=>set(false);
m.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>set(false)));
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&m.classList.contains('open')){set(false);b.focus()}})})();"""

LABELS = {
    "pl": ("Menu", [("Twórcy", "kto stoi za aplikacją"), ("Lista zmian", "historia wersji"), ("Kontakt", "formularz")]),
    "en": ("Menu", [("Developer Team", "who’s behind the app"), ("Changelog", "version history"), ("Contact", "form")]),
}


def html(lang, hrefs):
    label, items = LABELS[lang]
    links = "".join(f'<a href="{h}">{t} <small>{s}</small></a>' for (t, s), h in zip(items, hrefs))
    return (f'<button class="mb" id="mb" type="button" aria-label="{label}" aria-expanded="false" aria-controls="menu"><i></i><i></i><i></i></button>'
            f'<div class="menu" id="menu">{links}</div>')
