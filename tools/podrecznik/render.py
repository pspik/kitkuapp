import json, os, sys, screens
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); # python3 render.py      – zrzuty polskie (podrecznik/img, meta.json)
# python3 render.py en   – te same makiety po angielsku (en/guide/img, meta_en.json): teksty z en_teksty.tsv, opisy z en_opisy.py
EN = sys.argv[1:] == ['en']
out = os.path.join(HERE, '../../en/guide/img' if EN else '../../podrecznik/img'); os.makedirs(out, exist_ok=True)
T = dict(l.rstrip('\n').split('\t') for l in open(os.path.join(HERE, 'en_teksty.tsv'), encoding='utf-8') if '\t' in l)
if EN: from en_opisy import EN as OPISY
TLUM = '''(T) => { const MON = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(' '); document.querySelectorAll('.jpl').forEach(e => e.classList.remove('on')); document.querySelectorAll('.jen').forEach(e => e.classList.add('on')); document.querySelectorAll('.fab').forEach(e => { if (e.textContent.includes('Jednorazowo')) e.style.right = '164px'; }); const miss = []; const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); const all = []; while (w.nextNode()) all.push(w.currentNode);
  for (const n of all) { if (n.parentElement.closest('style,script')) continue; const t = n.data.replace(/\\s+/g, ' ').trim(); if (!/\\p{L}{2}/u.test(t)) { n.data = n.data.replace(/(\\d),(\\d)/g, '$1.$2').replace(/(\\d\\d)\\.(\\d\\d)\\.(\\d{4})/g, (_, d, m, y) => +d + ' ' + MON[m - 1] + ' ' + y).replace(/(\\d\\d)\\.(\\d\\d)–/g, (_, d, m) => +d + ' ' + MON[m - 1] + ' – '); continue; }
    if (!(t in T)) { miss.push(t); continue; } n.data = (/^\\s/.test(n.data) ? ' ' : '') + T[t] + (/\\s$/.test(n.data) ? ' ' : ''); }
  document.documentElement.lang = 'en'; return miss; }'''
brak = []
meta = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    pg = b.new_page(viewport={'width': 390, 'height': 844}, device_scale_factor=2)
    for slug, title, intro, html, steps in screens.S:
        os.makedirs('/tmp/podr-screens', exist_ok=True); f = f'/tmp/podr-screens/{slug}.html'; open(f, 'w').write(html)
        pg.set_viewport_size({'width': 390, 'height': 844})
        pg.goto('file://' + os.path.abspath(f)); pg.wait_for_timeout(150)
        if EN:
            brak += [slug + ': ' + t for t in pg.evaluate(TLUM, T)]
            title, intro, op = OPISY[slug]
            if len(op) != len(steps): brak.append(f'{slug}: {len(steps)} kroków, opisów EN {len(op)}')
            steps = [[k, o] for (k, _), o in zip(steps, op)]
        h = max(844, pg.evaluate('document.documentElement.scrollHeight'))
        pg.set_viewport_size({'width': 390, 'height': h})
        taps = pg.evaluate('''() => [...document.querySelectorAll('[data-tap]')].map(e => { const r = e.getBoundingClientRect(); return [ +e.dataset.tap, Math.max(14, r.left + 4), Math.max(14, r.top + 4) ]; })''')
        pg.screenshot(path=f'{out}/{slug}.jpg', type='jpeg', quality=82, full_page=True)
        meta.append({'slug': slug, 'title': title, 'intro': intro, 'h': h, 'taps': {str(n): [round(x / 390 * 100, 2), round(y / h * 100, 2)] for n, x, y in taps}, 'steps': steps})
    b.close()
json.dump(meta, open(os.path.join(HERE, 'meta_en.json' if EN else 'meta.json'), 'w'), ensure_ascii=False, indent=1)
print([(m['slug'], m['h'], len(m['taps']), len(m['steps'])) for m in meta])

if brak: print('\n'.join(['BRAK TŁUMACZENIA (en_teksty.tsv / en_opisy.py):'] + brak)); sys.exit(1)
