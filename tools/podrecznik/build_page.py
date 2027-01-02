import json, html, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import menu
# python3 build_page.py – podrecznik/index.html oraz (gdy jest meta_en.json) en/guide/index.html
TX = {
 'pl': dict(meta='meta.json', out='../../podrecznik/index.html', up='../', alt='Ekran {} z przykładowymi danymi', title='Podręcznik użytkownika', url='podrecznik/', og='og.jpg', loc='pl_PL',
   desc='Jak korzystać z KitkuApp: pulpit, profil zwierzaka, historia, import wyników, kalendarz, leki i zapasy, wykresy, przypomnienia, kopia zapasowa.',
   ogdesc='Jak korzystać z KitkuApp: pulpit, profil zwierzaka, import wyników, kalendarz, leki, przypomnienia i kopia zapasowa.', home='KitkuApp – strona główna',
   lead='Co można zrobić na każdym ekranie KitkuApp. Numery na zrzutach pokazują, gdzie dotknąć.',
   note='Zrzuty przedstawiają uproszczony wygląd aplikacji – mają zobrazować jej możliwości, więc szczegóły na telefonie mogą wyglądać nieco inaczej.',
   foot='<a href="../">Strona główna</a> · <a href="../zmiany/">Lista zmian</a> · <a href="../polityka-prywatnosci/">Polityka prywatności</a>', homehref='../', bar=('../en/guide/', ['../tworcy/', './', '../zmiany/', '../#kontakt']), nxt='Dalej', tabsl='Ekrany aplikacji'),
 'en': dict(meta='meta_en.json', out='../../en/guide/index.html', up='../../', alt='{} screen with sample data', title='User guide', url='en/guide/', og='og-en.jpg', loc='en_GB',
   desc='How to use KitkuApp: home screen, pet profile, history, importing results, calendar, medication and supplies, charts, reminders, backup.',
   ogdesc='How to use KitkuApp: home screen, pet profile, importing results, calendar, medication, reminders and backup.', home='KitkuApp – home page',
   lead='What you can do on each KitkuApp screen. The numbers on the pictures show where to tap.',
   note='The pictures show a simplified version of the app to give you an idea of what it can do, so details on your phone may look slightly different.',
   foot='<a href="../">Home page</a> · <a href="../changelog/">List of changes</a> · <a href="../../polityka-prywatnosci/#en">Privacy policy</a>', homehref='../', bar=('../../podrecznik/', ['../team/', './', '../changelog/', '../#contact']), nxt='Next', tabsl='App screens'),
}
# Zakładki = ekrany z dolnego menu aplikacji + Ustawienia; podsekcje w kolejności czytania (przycisk „Dalej”)
ICON = {
 'pulpit': '<path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/>',
 'zwierzaki': '<circle cx="7" cy="9" r="2"/><circle cx="12" cy="6.5" r="2"/><circle cx="17" cy="9" r="2"/><path d="M12 12c-3 0-5 2.6-5 4.6 0 1.5 1.2 2.2 2.6 2.2 1 0 1.6-.5 2.4-.5s1.4.5 2.4.5c1.4 0 2.6-.7 2.6-2.2 0-2-2-4.6-5-4.6z"/>',
 'wyniki': '<path d="M3 17l5-6 4 4 7-9"/><path d="M3 21h18"/>',
 'leki': '<rect x="3" y="9" width="18" height="7" rx="3.5" transform="rotate(-40 12 12.5)"/><path d="M9.2 8.2l5.6 7"/>',
 'dane': '<path d="M14 3H6a1 1 0 0 0-1 1v16a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V8z"/><path d="M14 3v5h5M12 17v-6M9.5 13.5L12 11l2.5 2.5"/>',
 'opiekun': '<circle cx="12" cy="8" r="4"/><path d="M4 21c1-4 4.5-6 8-6s7 2 8 6"/>',
 'ustawienia': '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M4.2 4.2l2.1 2.1M17.7 17.7l2.1 2.1M2 12h3M19 12h3M4.2 19.8l2.1-2.1M17.7 6.3l2.1-2.1"/>',
}
TABS = [  # (klucz, (pl, en), [(slug, (podsekcja pl, en))]) – każda strona z meta*.json musi tu być
 ('pulpit', ('Pulpit', 'Home'), [('pulpit', ('Pulpit', 'Home')), ('kalendarz', ('Kalendarz', 'Calendar'))]),
 ('zwierzaki', ('Zwierzaki', 'Pets'), [('zwierzaki', ('Lista zwierzaków', 'Pet list')), ('profil', ('Profil zwierzaka', 'Pet profile')),
   ('historia', ('Terminy i historia', 'Due dates and history')), ('wpis', ('Szczegóły wpisu', 'Entry details'))]),
 ('wyniki', ('Wyniki', 'Results'), [('wykresy', ('Wyniki', 'Results'))]),
 ('leki', ('Leki', 'Meds'), [('leki', ('Leki i dobrostan', 'Medication and care')), ('lek-okno', ('Nowy lek', 'New medication'))]),
 ('dane', ('Dane', 'Data'), [('import', ('Import wyników', 'Importing results')), ('wpis-nowy', ('Nowa wizyta ręcznie', 'Adding a visit manually'))]),
 ('opiekun', ('Opiekun', 'Carer'), [('opiekun', ('Tryb grywalizacji', 'Game mode'))]),
 ('ustawienia', ('Ustawienia', 'Settings'), [('przypomnienia', ('Powiadomienia', 'Notifications')), ('dane', ('Kopia, współpraca, aplikacja', 'Backup, sharing, app'))]),
]
css = """
:root{color-scheme:light dark;--bg:light-dark(#ffffff,#0F1520);--ink:light-dark(#16201c,#e7eeeb);--mut:light-dark(#56606a,#a3adbb);--acc:light-dark(#0B5A64,#E0AFC0);--line:light-dark(#dfe3ea,#263042);--card:light-dark(#F4F6F8,#172133)}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 Inter,system-ui,sans-serif}
header{background:linear-gradient(135deg,#0B5A64,#123A52 55%,#172040);color:#fff;padding:clamp(28px,6vw,56px) max(6vw,20px)}
.in{max-width:980px;margin:0 auto}.top{display:flex;align-items:center;gap:14px}.top img{width:52px;height:52px;border-radius:50%;box-shadow:0 4px 14px rgba(0,0,0,.25)}
h1{font-size:clamp(30px,6vw,46px);line-height:1.1;margin:0}.lead{color:#F1D3DC;margin:14px 0 0;max-width:46ch}
header a{color:#fff}
main{max-width:980px;margin:0 auto;padding:28px max(6vw,20px) 64px}
a{color:var(--acc)}.mut{color:var(--mut);font-size:15px}
.tabwrap{position:sticky;top:60px;z-index:10;background:var(--bg);margin:10px calc(-1*max(6vw,20px)) 0;padding:0 max(6vw,20px);border-bottom:1px solid var(--line)}
.tabs{display:grid;grid-template-columns:repeat(7,1fr);max-width:980px;margin:0 auto}
.tb{color:var(--mut);text-decoration:none;font:600 11px/1.2 Inter,system-ui,sans-serif;letter-spacing:-.2px;padding:10px 0 8px;display:flex;flex-direction:column;align-items:center;gap:4px;border-bottom:3px solid transparent;min-width:0;text-align:center}
.tb svg{width:24px;height:24px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round;flex:none}
.tb.on{color:var(--acc);border-bottom-color:var(--acc)}
.tb.on svg{background:light-dark(#DDEFEC,#1E3A40);border-radius:999px;padding:2px 10px;width:44px;height:28px}
.subs{display:none;gap:8px;overflow-x:auto;padding:10px 0 12px;max-width:980px;margin:0 auto;scrollbar-width:none}.subs.on{display:flex}
.subs a{flex:none;text-decoration:none;border:1px solid var(--line);border-radius:999px;padding:5px 13px;font-size:14px;color:var(--ink)}
.subs a.on{background:var(--acc);border-color:var(--acc);color:light-dark(#fff,#172040)}
a:focus-visible{outline:2px solid var(--acc);outline-offset:2px}
.js section.scr{border-top:0}.js section.scr.off{display:none}
.next{display:inline-flex;margin:18px 0 0 12px;padding:8px 16px;border:1px solid var(--acc);border-radius:999px;text-decoration:none;font-weight:600;font-size:15px}
.next:hover{background:var(--acc);color:light-dark(#fff,#172040)}
@media (max-width:520px){.tabwrap{padding:0 4px}.tb{font-size:10px;letter-spacing:-.35px}.tb.on svg{width:40px}.subs{padding-left:16px;padding-right:16px}}
@media (min-width:721px){.tb{font-size:13px;flex-direction:row;justify-content:center;gap:8px;padding:12px 0 10px}.tb.on svg{width:24px;height:24px;padding:0;background:none}}
section.scr{border-top:1px solid var(--line);padding:26px 0 8px;display:grid;grid-template-columns:300px 1fr;gap:28px;align-items:start}
section.scr h2{font-size:26px;margin:0 0 6px}
.shot{position:relative;width:300px;border-radius:26px;overflow:hidden;box-shadow:0 10px 28px rgba(0,0,0,.22);border:6px solid #1b1f24;position:sticky;top:176px}
.shot img{display:block;width:100%;height:auto}
.tap{position:absolute;width:26px;height:26px;margin:-13px 0 0 -13px;opacity:.95;border-radius:50%;background:#D9A3B6;color:#172040;font:700 14px/26px Inter,sans-serif;text-align:center;box-shadow:0 0 0 2px #fff,0 2px 8px rgba(0,0,0,.35);cursor:pointer;z-index:2}
.tap::after{content:"";position:absolute;inset:-2px;border-radius:50%;border:3px solid #D9A3B6;opacity:0;animation:ripple var(--cycle) ease-out infinite;animation-delay:var(--d)}
.tap.hot{background:#0B5A64;color:#fff}.tap.hot::after{border-color:#0B5A64}
@keyframes ripple{0%{transform:scale(1);opacity:.95}var(--x){}12%{transform:scale(2.6);opacity:0}100%{opacity:0}}
ol.steps{list-style:none;padding:0;margin:14px 0 0}ol.steps li{display:flex;gap:12px;padding:10px 12px;border-radius:14px;margin:4px 0;cursor:default;transition:background .15s}
ol.steps li.hot{background:var(--card)}
ol.steps .n{flex:none;width:28px;height:28px;border-radius:50%;background:#D9A3B6;color:#172040;font-weight:700;text-align:center;line-height:28px;font-size:14px;margin-top:1px}
ol.steps li.hot .n{background:#0B5A64;color:#fff}

@media (max-width:720px){section.scr{grid-template-columns:1fr}.shot{position:relative;top:0;margin:0 auto;width:min(300px,86vw)}}
@media (prefers-reduced-motion:reduce){.tap::after{animation:none}}
footer{border-top:1px solid var(--line);margin-top:30px;padding-top:14px}
"""
css = css.replace("var(--x){}", "")
js = """
(()=>{const G=__G__,top0=document.querySelector('.tabtop');document.documentElement.classList.add('js');
const tabOf=id=>Object.keys(G).find(k=>G[k].includes(id));
function show(id,move){const t=tabOf(id);if(!t)return;
 document.querySelectorAll('.tb').forEach(b=>b.classList.toggle('on',b.dataset.t===t));
 document.querySelectorAll('.subs').forEach(x=>x.classList.toggle('on',x.dataset.t===t));
 document.querySelectorAll('.subs a').forEach(a=>a.classList.toggle('on',a.hash==='#'+id));
 document.querySelectorAll('section.scr').forEach(x=>x.classList.toggle('off',x.id!==id));
 const on=document.querySelector('.subs.on a.on');if(on){const w=on.parentElement;w.scrollLeft=Math.max(0,on.offsetLeft-w.offsetLeft-24);}
 if(move)scrollTo({top:Math.min(scrollY,top0.offsetTop-60)});}
document.querySelectorAll('.tb,.subs a,.next').forEach(a=>a.addEventListener('click',e=>{e.preventDefault();const id=a.hash.slice(1);show(id,true);history.replaceState(null,'','#'+id);}));
addEventListener('hashchange',()=>show(location.hash.slice(1),true));
const h=location.hash.slice(1);show(tabOf(h)?h:G.pulpit[0],false);if(tabOf(h))requestAnimationFrame(()=>scrollTo({top:0}));})();
document.querySelectorAll('section.scr').forEach(sec=>{
  const taps=[...sec.querySelectorAll('.tap')], items=[...sec.querySelectorAll('ol.steps li')];
  const hot=n=>{taps.forEach(t=>t.classList.toggle('hot',t.dataset.n==n));items.forEach(i=>i.classList.toggle('hot',i.dataset.n==n));};
  items.forEach(i=>{i.addEventListener('mouseenter',()=>hot(i.dataset.n));i.addEventListener('mouseleave',()=>hot(null));i.addEventListener('click',()=>hot(i.dataset.n));});
  taps.forEach(t=>t.addEventListener('click',()=>{hot(t.dataset.n);const li=items.find(i=>i.dataset.n==t.dataset.n);if(li&&innerWidth<720)li.scrollIntoView({behavior:'smooth',block:'center'});}));
});
"""
for lang, t in TX.items():
    if not os.path.exists(os.path.join(HERE, t['meta'])): continue
    meta = {m['slug']: m for m in json.load(open(os.path.join(HERE, t['meta'])))}
    li = 0 if lang == 'pl' else 1
    order = [(k, sl) for k, _, ss in TABS for sl, _ in ss]
    assert sorted(sl for _, sl in order) == sorted(meta), 'każda strona podręcznika musi być w TABS'
    tabname = {k: n[li] for k, n, _ in TABS}; subname = {sl: n[li] for _, _, ss in TABS for sl, n in ss}
    nsub = {k: len(ss) for k, _, ss in TABS}
    secs = []
    for i, (tk, slug) in enumerate(order):
        m = meta[slug]
        nxt = ''
        if i + 1 < len(order):
            nk, ns = order[i + 1]
            lab = subname[ns] if nk == tk or (nsub[nk] == 1 and subname[ns] == tabname[nk]) else f'{tabname[nk]} – {subname[ns]}'
            nxt = f'<a class="next" href="#{ns}">{t["nxt"]}: {lab} ›</a>'
        n = len(m['steps']); cycle = max(6, n * 1.6)
        taps = "".join(
            f'<span class="tap" data-n="{k}" style="left:{m["taps"][str(k)][0]}%;top:{m["taps"][str(k)][1]}%;--d:{(k-1)*1.6:.1f}s" aria-hidden="true">{k}</span>'
            for k, _ in m['steps'] if str(k) in m['taps'])
        steps = "".join(f'<li data-n="{k}"><span class="n">{k}</span><span>{txt}</span></li>' for k, txt in m['steps'])
        secs.append(f'''<section class="scr" id="{m["slug"]}" style="--cycle:{cycle:.1f}s">
<div class="shot"><img src="img/{m["slug"]}.jpg" alt="{t["alt"].format(html.escape(m["title"]))}" width="780" height="{m["h"]*2}" loading="lazy">{taps}</div>
<div><h2>{m["title"]}</h2><p>{m["intro"]}</p><ol class="steps">{steps}</ol>{nxt}</div></section>''')
    tabs = "".join(f'<a class="tb" data-t="{k}" href="#{ss[0][0]}"><svg viewBox="0 0 24 24" aria-hidden="true">{ICON[k]}</svg><span>{n[li]}</span></a>' for k, n, ss in TABS)
    subs = "".join(f'<div class="subs" data-t="{k}">' + "".join(f'<a href="#{sl}">{sn[li]}</a>' for sl, sn in ss) + '</div>' for k, _, ss in TABS if len(ss) > 1)
    G = json.dumps({k: [sl for sl, _ in ss] for k, _, ss in TABS})
    page = f'''<!DOCTYPE html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t["title"]} – KitkuApp</title>
<meta name="description" content="{t["desc"]}">
<link rel="icon" href="{t["up"]}ikona.png">
<link rel="canonical" href="https://kitku.app/{t["url"]}">
<meta property="og:type" content="website"><meta property="og:site_name" content="KitkuApp"><meta property="og:url" content="https://kitku.app/{t["url"]}"><meta property="og:title" content="{t["title"]} – KitkuApp"><meta property="og:description" content="{t["ogdesc"]}"><meta property="og:image" content="https://kitku.app/img/{t["og"]}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:locale" content="{t["loc"]}">
<meta name="twitter:card" content="summary_large_image">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
<style>{css}
{menu.BAR_CSS}</style></head><body>
{menu.bar(lang, t['up'], t['homehref'], *t['bar'])}
<header><div class="in"><div class="top"><a href="{t["homehref"]}"><img src="{t["up"]}ikona.png" alt="{t["home"]}" width="52" height="52"></a><h1>{t["title"]}</h1></div>
<p class="lead">{t["lead"]}</p></div></header>
<main>
<p class="mut">{t["note"]}</p>
<div class="tabtop"></div><div class="tabwrap"><nav class="tabs" aria-label="{t["tabsl"]}">{tabs}</nav>{subs}</div>
{"".join(secs)}
<footer><p>{t["foot"]}</p></footer>
</main><script>{menu.JS}</script><script>{js.replace("__G__", G)}</script><script data-goatcounter="https://kitkuapp.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script></body></html>'''
    open(os.path.join(HERE, t['out']), 'w').write(page)
    print(len(page))
