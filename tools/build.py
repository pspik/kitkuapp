"""Buduje stronę z CHANGELOG.md: zmiany/index.html (cała historia) i sekcję „Co nowego” w index.html.
Uruchom po każdej zmianie aplikacji: python3 tools/build.py"""
import html, re, pathlib, sys
root = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(root / "tools"))
import menu
md = (root / "CHANGELOG.md").read_text(encoding="utf-8")
vers = []  # (nagłówek, [punkty])
for line in md.splitlines():
    if line.startswith("## "): vers.append((line[3:].strip(), []))
    elif line.startswith("- ") and vers: vers[-1][1].append(line[2:].strip())
def block(h, items):
    v, _, d = h.partition(" — ")
    lis = "".join(f"<li>{html.escape(i)}</li>" for i in items)
    return f'<section class="ver"><h2>{html.escape(v)} <span>{html.escape(d)}</span></h2><ul>{lis}</ul></section>'
STYLE = """:root{color-scheme:light dark;--bg:light-dark(#ffffff,#0F1520);--ink:light-dark(#16201c,#e7eeeb);--mut:light-dark(#56606a,#a3adbb);--acc:light-dark(#0B5A64,#E0AFC0);--line:light-dark(#dfe3ea,#263042)}
*{box-sizing:border-box;min-width:0}body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 Inter,system-ui,sans-serif}
main{max-width:760px;margin:0 auto;padding:clamp(28px,5vw,56px) max(5vw,18px) 64px}a{color:var(--acc)}
h1{font-size:clamp(30px,5vw,40px);line-height:1.1;margin:8px 0 18px}.ver{border-top:1px solid var(--line);padding:14px 0 4px}
.ver h2{font-size:20px;margin:0 0 4px}.ver h2 span{font-size:15px;font-weight:400;color:var(--mut);margin-left:8px}ul{padding-left:22px;margin:6px 0}li{margin:4px 0}"""
page = f"""<!DOCTYPE html>
<html lang="pl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>KitkuApp – historia zmian</title><meta name="description" content="Historia wersji aplikacji KitkuApp – co nowego w każdej wersji, także ulepszenia zgłoszone przez użytkowników."><link rel="icon" href="../ikona.png">
<link rel="canonical" href="https://kitku.app/zmiany/">
<meta property="og:type" content="website"><meta property="og:site_name" content="KitkuApp"><meta property="og:url" content="https://kitku.app/zmiany/"><meta property="og:title" content="KitkuApp – historia zmian"><meta property="og:description" content="Historia wersji aplikacji KitkuApp – co nowego w każdej wersji, także ulepszenia zgłoszone przez użytkowników."><meta property="og:image" content="https://kitku.app/img/og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:locale" content="pl_PL">
<meta name="twitter:card" content="summary_large_image">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
<style>{STYLE}
{menu.BAR_CSS}</style></head><body>
{menu.bar('pl', '../', '../', '../en/changelog/', ['../tworcy/', '../podrecznik/', './', '../#kontakt'])}
<main><h1>Historia zmian</h1>
{"".join(block(h, i) for h, i in vers)}
</main><script>{menu.JS}</script><script data-goatcounter="https://kitkuapp.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script></body></html>
"""
(root / "zmiany" / "index.html").write_text(page, encoding="utf-8")
# angielska historia: CHANGELOG.en.md (te same wersje i liczba punktów; daty i dopiski z polskiego pliku)
en_md, cur, brak = {}, None, []
for line in (root / "CHANGELOG.en.md").read_text(encoding="utf-8").splitlines():
    if line.startswith("## "): cur = en_md.setdefault(line[3:].strip(), [])
    elif line.startswith("- ") and cur is not None: cur.append(line[2:].strip())
MON = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
def en_block(h, items):
    v, _, d = h.partition(" — ")
    m = re.match(r"(\d\d)\.(\d\d)\.(\d{4})(.*)", d)
    note = " · requested by a user" if "na prośbę" in m[4] else " · after user feedback" if "po opinii" in m[4] else ""
    if len(en_md.get(v, [])) != len(items): brak.append(f"{v}: punktów PL {len(items)}, EN {len(en_md.get(v, []))}")
    if v not in en_md: return ""
    lis = "".join(f"<li>{html.escape(i)}</li>" for i in en_md[v])
    return f'<section class="ver"><h2>{v} <span>{int(m[1])} {MON[int(m[2]) - 1]} {m[3]}{note}</span></h2><ul>{lis}</ul></section>'
EN_DESC = "KitkuApp version history – what’s new in each version, including improvements suggested by users."
en_page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>KitkuApp – list of changes</title><meta name="description" content="{EN_DESC}"><link rel="icon" href="../../ikona.png">
<link rel="canonical" href="https://kitku.app/en/changelog/">
<meta property="og:type" content="website"><meta property="og:site_name" content="KitkuApp"><meta property="og:url" content="https://kitku.app/en/changelog/"><meta property="og:title" content="KitkuApp – list of changes"><meta property="og:description" content="{EN_DESC}"><meta property="og:image" content="https://kitku.app/img/og-en.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:locale" content="en_GB">
<meta name="twitter:card" content="summary_large_image">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
<style>{STYLE}
{menu.BAR_CSS}</style></head><body>
{menu.bar('en', '../../', '../', '../../zmiany/', ['../team/', '../guide/', './', '../#contact'])}
<main><h1>List of changes</h1>
{"".join(en_block(h, i) for h, i in vers)}
</main><script>{menu.JS}</script><script data-goatcounter="https://kitkuapp.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script></body></html>
"""
(root / "en" / "changelog").mkdir(exist_ok=True)
(root / "en" / "changelog" / "index.html").write_text(en_page, encoding="utf-8")
# „Co nowego” na stronie głównej: najnowsza wersja
idx = root / "index.html"
s = idx.read_text(encoding="utf-8")
new = f'<!--NOWE-->{block(*vers[0])}<p><a href="zmiany/">Pełna historia zmian</a></p><!--/NOWE-->'
s = re.sub(r"<!--NOWE-->.*?<!--/NOWE-->", lambda m: new, s, flags=re.S)
# licznik ulepszeń po uwagach użytkowników (jak w aplikacji: nagłówki z dopiskiem „…użytkownika)”)
n = sum(1 for h, _ in vers if h.endswith("użytkownika)"))
s = re.sub(r"<!--LICZNIK-->.*?<!--/LICZNIK-->", f"<!--LICZNIK-->{n}<!--/LICZNIK-->", s, flags=re.S)
idx.write_text(s, encoding="utf-8")
# ten sam licznik na angielskiej stronie
en = root / "en" / "index.html"
if en.exists():
    e = en.read_text(encoding="utf-8")
    e = re.sub(r"<!--LICZNIK-->.*?<!--/LICZNIK-->", f"<!--LICZNIK-->{n}<!--/LICZNIK-->", e, flags=re.S)
    # „What’s new” na angielskiej stronie: najnowsza wersja z CHANGELOG.en.md
    news = f'<!--NEWS-->{en_block(*vers[0])}<p><a href="changelog/">Full list of changes</a></p><!--/NEWS-->'
    e = re.sub(r"<!--NEWS-->.*?<!--/NEWS-->", lambda m: news, e, flags=re.S)
    en.write_text(e, encoding="utf-8")
print("wersji:", len(vers), "najnowsza:", vers[0][0])
if brak:
    print("CHANGELOG.en.md – uzupełnij angielskie wpisy:\n  " + "\n  ".join(brak)); raise SystemExit(1)
