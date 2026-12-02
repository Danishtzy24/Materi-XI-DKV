# -*- coding: utf-8 -*-
"""QA Playwright situs Figma XI — run 1: home, latihan, asesmen 25 (nilai 100), console clean."""
import json, re, pathlib
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path('/home/user/repo-figma')
PORT = 5191
BASE = f'http://localhost:{PORT}'
SHOT = ROOT / 'qa'
SHOT.mkdir(exist_ok=True)

ts = (ROOT / 'src/asesmen.ts').read_text(encoding='utf-8')
m = re.search(r'ASESMEN: Question\[\] = (\[.*?\]);\n', ts, re.S)
AS = {q['id']: q for q in json.loads(m.group(1))}
assert len(AS) == 25, len(AS)

errors, warnings = [], []
def note(msg): print(msg, flush=True)

def answer_all(page, key, qmap, n):
    """Jawab semua soal sesi `key` dengan benar via dot navigation."""
    state = json.loads(page.evaluate(f"localStorage.getItem('fig-xi-course-v1')"))
    order = state['sessions'][key]['order']
    assert len(order) == n, (key, len(order), n)
    for i, qid in enumerate(order):
        q = qmap[qid]
        page.locator(f'.qz[data-key="{key}"] button[data-act="qz-go"][data-i="{i}"]').click()
        page.wait_for_timeout(120)
        if q.get('type') == 'multi':
            for cid in q['correct'].split(','):
                page.locator(f'.qz[data-key="{key}"] button.opt[data-id="{cid}"]').click()
                page.wait_for_timeout(80)
            page.locator(f'.qz[data-key="{key}"] button[data-act="qz-check"]').click()
        else:
            page.locator(f'.qz[data-key="{key}"] button.opt[data-id="{q["correct"]}"]').click()
        page.wait_for_timeout(120)
    page.locator(f'.qz[data-key="{key}"] button[data-act="qz-go"][data-i="{n-1}"]').click()
    page.wait_for_timeout(150)
    page.locator(f'.qz[data-key="{key}"] button[data-act="qz-finish"]').click()
    page.wait_for_timeout(500)

with sync_playwright() as p:
    browser = p.chromium.launch()
    ctx = browser.new_context(viewport={'width': 1440, 'height': 960})
    page = ctx.new_page()
    page.on('console', lambda m: (errors if m.type == 'error' else warnings if m.type == 'warning' else []).append(m.text))
    page.on('pageerror', lambda e: errors.append(f'PAGEERROR: {e}'))

    note('== HOME ==')
    page.goto(BASE + '/#/', wait_until='networkidle')
    page.wait_for_timeout(700)
    title = page.title()
    h1 = page.locator('.hero h1').inner_text()
    note(f'title={title!r} | h1={h1!r}')
    assert 'DKV' in title and 'DKV' in h1
    bab_cards = page.locator('.bab-card').count()
    note(f'kartu bab: {bab_cards}')
    assert bab_cards == 6
    ov = page.evaluate('document.documentElement.scrollWidth - window.innerWidth')
    note(f'overflow-x home: {ov}')
    assert ov <= 0
    # gambar hero & bab ter-load
    imgs = page.evaluate("""[...document.images].map(i => ({src: i.src.split('/').pop(), ok: i.complete && i.naturalWidth > 0}))""")
    bad = [i for i in imgs if not i['ok']]
    note(f'gambar home: {len(imgs)}, gagal: {bad}')
    assert not bad
    page.screenshot(path=str(SHOT / 'desktop-home.png'))

    note('== HALAMAN LATIHAN & ASESMEN ==')
    page.goto(BASE + '/#/latihan', wait_until='networkidle')
    page.reload(wait_until='networkidle'); page.wait_for_timeout(700)
    cards = page.locator('.qz').count()
    seps = page.locator('.as-sep').count()
    note(f'kartu quiz: {cards}, separator: {seps}')
    assert cards == 3 and seps == 3
    heads = page.locator('.qz h2').all_inner_texts()
    note(f'judul paket: {heads}')
    assert '25 soal' in heads[0] and '65 soal' in heads[1] and '12 soal' in heads[2]
    page.screenshot(path=str(SHOT / 'desktop-latihan-paket.png'))

    note('== MULAI ASESMEN ==')
    page.locator('.qz[data-key="asesmen"] [data-act="qz-start"]').click()
    page.wait_for_timeout(400)
    src1 = page.locator('.qz[data-key="asesmen"] .qz-src').inner_text()
    note(f'label AS-01: {src1!r}')
    assert 'Bagian I' in src1 and 'Latihan Pilihan Ganda' in src1, src1
    page.screenshot(path=str(SHOT / 'desktop-asesmen-soal.png'))
    answer_all(page, 'asesmen', AS, 25)
    score = page.locator('.qz[data-key="asesmen"] .score b').inner_text()
    note(f'nilai asesmen: {score}')
    assert score == '100', score
    page.screenshot(path=str(SHOT / 'desktop-asesmen-nilai100.png'))

    note(f'console errors: {errors}')
    note(f'console warnings: {warnings}')
    assert not errors, errors
    browser.close()

print('RUN1 PASS')
