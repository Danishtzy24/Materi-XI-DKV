# -*- coding: utf-8 -*-
"""QA Playwright situs Figma XI — run 2: halaman bab, materi (gambar/tabel/mini-quiz), UAS 30, campuran 12."""
import json, re, pathlib
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path('/home/user/repo-figma')
PORT = 5191
BASE = f'http://localhost:{PORT}'
SHOT = ROOT / 'qa'

ts = (ROOT / 'src/content.ts').read_text(encoding='utf-8')
st = ts.index('{', ts.index('export'))
COURSE = json.loads(ts[st:ts.rindex('}') + 1])
QMAP = {q['id']: q for q in COURSE['questions']}
assert len(QMAP) == 75

errors = []
def note(msg): print(msg, flush=True)

def answer_all(page, key, qmap, n):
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
    page.on('console', lambda m: errors.append(m.text) if m.type == 'error' else None)
    page.on('pageerror', lambda e: errors.append(f'PAGEERROR: {e}'))

    note('== BAB 1 MATERI (fotografi: segitiga eksposur) ==')
    page.goto(BASE + '/#/bab/1/materi', wait_until='networkidle')
    page.wait_for_timeout(900)
    figs = page.locator('.rd-body .fig').count()
    note(f'figure bab1: {figs}')
    assert figs == 1, figs  # segitiga eksposur
    for el in page.locator('.rd-body .fig img').all():
        el.scroll_into_view_if_needed()
        page.wait_for_timeout(150)
    page.wait_for_timeout(400)
    imgs = page.evaluate("""[...document.querySelectorAll('.rd-body .fig img')].map(i => ({src: i.src.split('/').pop(), ok: i.complete && i.naturalWidth > 0}))""")
    bad = [i for i in imgs if not i['ok']]
    assert not bad
    page.screenshot(path=str(SHOT / 'desktop-bab1-materi.png'))

    note('== BAB 2 MATERI (fotografi: teknik & komposisi) ==')
    page.goto(BASE + '/#/bab/2/materi', wait_until='networkidle')
    page.wait_for_timeout(900)
    figs = page.locator('.rd-body .fig').count()
    note(f'figure bab2: {figs}')
    assert figs == 5, figs  # angles, shots, thirds, lighting, dslr
    for el in page.locator('.rd-body .fig img').all():
        el.scroll_into_view_if_needed()
        page.wait_for_timeout(150)
    page.wait_for_timeout(400)
    imgs = page.evaluate("""[...document.querySelectorAll('.rd-body .fig img')].map(i => ({src: i.src.split('/').pop(), ok: i.complete && i.naturalWidth > 0}))""")
    bad = [i for i in imgs if not i['ok']]
    note(f'gambar bab2 gagal: {bad}')
    assert not bad
    mq2 = page.locator('.rd-body .mini-quiz').count()
    note(f'mini-quiz bab2: {mq2}')
    assert mq2 == 8, mq2  # 5 esai + 3 studi kasus
    page.screenshot(path=str(SHOT / 'desktop-bab2-materi.png'))
    # scroll untuk memicu lazy-load semua gambar
    for el in page.locator('.rd-body .fig img').all():
        el.scroll_into_view_if_needed()
        page.wait_for_timeout(150)
    page.wait_for_timeout(500)
    imgs = page.evaluate("""[...document.querySelectorAll('.rd-body .fig img')].map(i => ({src: i.src.split('/').pop(), ok: i.complete && i.naturalWidth > 0}))""")
    bad = [i for i in imgs if not i['ok']]
    note(f'gambar bab1: {imgs}')
    assert not bad
    page.screenshot(path=str(SHOT / 'desktop-bab1-materi.png'))

    note('== BAB 3 MATERI (figma shortcut + kbd) ==')
    page.goto(BASE + '/#/bab/3/materi', wait_until='networkidle')
    page.wait_for_timeout(800)
    tables = page.locator('.rd-body .table-scroll table').count()
    kbds = page.locator('.rd-body .kbd').count()
    note(f'tabel bab2: {tables}, kbd: {kbds}')
    assert tables >= 4 and kbds >= 30
    page.screenshot(path=str(SHOT / 'desktop-bab2-materi.png'))

    note('== BAB 3 MATERI (figma pengenalan) ==')
    page.goto(BASE + '/#/bab/3/materi', wait_until='networkidle')
    page.wait_for_timeout(900)
    figs = page.locator('.rd-body .fig').count()
    note(f'figure bab3: {figs}')
    assert figs >= 10, figs  # figma gabungan: editor, toolbar, layers, assets, frame, present + tools/studie kasus
    page.screenshot(path=str(SHOT / 'desktop-bab3-materi.png'))

    note('== BAB 3 MATERI (tools + design panel) ==')
    page.goto(BASE + '/#/bab/3/materi', wait_until='networkidle')
    page.wait_for_timeout(900)
    figs = page.locator('.rd-body .fig').count()
    note(f'figure bab5: {figs}')
    assert figs >= 20, figs  # figma gabungan: shapes, texttool, pen, eyedropper, placeimage, comment, panel, ... + studi kasus
    cards = page.locator('.rd-body .tool-card').count()
    note(f'kartu tools bab5: {cards}')
    assert cards == 11, cards
    page.screenshot(path=str(SHOT / 'desktop-bab5-materi.png'))

    note('== BAB 3 MATERI (mini-quiz esai) ==')
    page.goto(BASE + '/#/bab/3/materi', wait_until='networkidle')
    page.wait_for_timeout(800)
    mq = page.locator('.rd-body .mini-quiz').count()
    btns = page.locator('.rd-body .mq-btn').count()
    note(f'mini-quiz bab6: {mq}, tombol lihat jawaban: {btns}')
    assert mq == 15 and btns == 15
    page.locator('.rd-body .mq-btn').first.click()
    page.wait_for_timeout(300)
    ans = page.locator('.rd-body .mq-a').first
    assert ans.is_visible(), 'jawaban esai tidak muncul setelah klik'
    note('klik Lihat jawaban: OK')
    page.screenshot(path=str(SHOT / 'desktop-bab6-materi.png'))

    note('== BAB 4 MATERI (motion grafis) ==')
    page.goto(BASE + '/#/bab/4/materi', wait_until='networkidle')
    page.wait_for_timeout(800)
    figs = page.locator('.rd-body .fig').count()
    note(f'figure bab7: {figs}')
    assert figs == 6, figs  # timeline, keyframes, storyboard, graph, kinetic, aspect
    for el in page.locator('.rd-body .fig img').all():
        el.scroll_into_view_if_needed()
        page.wait_for_timeout(150)
    page.wait_for_timeout(400)
    imgs = page.evaluate("""[...document.querySelectorAll('.rd-body .fig img')].map(i => ({src: i.src.split('/').pop(), ok: i.complete && i.naturalWidth > 0}))""")
    bad = [i for i in imgs if not i['ok']]
    note(f'gambar bab7 gagal: {bad}')
    assert not bad
    page.screenshot(path=str(SHOT / 'desktop-bab7-materi.png'))

    note('== BAB 5 MATERI (packaging) ==')
    page.goto(BASE + '/#/bab/5/materi', wait_until='networkidle')
    page.wait_for_timeout(800)
    figs = page.locator('.rd-body .fig').count()
    note(f'figure bab8: {figs}')
    assert figs == 5, figs  # types, dieline, klepon, mockup, nutrition
    for el in page.locator('.rd-body .fig img').all():
        el.scroll_into_view_if_needed()
        page.wait_for_timeout(150)
    page.wait_for_timeout(400)
    imgs = page.evaluate("""[...document.querySelectorAll('.rd-body .fig img')].map(i => ({src: i.src.split('/').pop(), ok: i.complete && i.naturalWidth > 0}))""")
    bad = [i for i in imgs if not i['ok']]
    note(f'gambar bab8 gagal: {bad}')
    assert not bad
    mq = page.locator('.rd-body .mini-quiz').count()
    note(f'mini-quiz bab8: {mq}')
    assert mq >= 9  # 5 esai + 4 studi kasus
    page.screenshot(path=str(SHOT / 'desktop-bab8-materi.png'))

    note('== BAB 6 MATERI (komik) ==')
    page.goto(BASE + '/#/bab/6/materi', wait_until='networkidle')
    page.wait_for_timeout(900)
    figs11 = page.locator('.rd-body .fig').count()
    note(f'figure bab11: {figs11}')
    assert figs11 >= 10, figs11
    tables11 = page.locator('.rd-body .table-scroll table').count()
    note(f'tabel bab11: {tables11}')
    assert tables11 >= 4, tables11
    for el in page.locator('.rd-body .fig img').all():
        el.scroll_into_view_if_needed()
        page.wait_for_timeout(120)
    page.wait_for_timeout(400)
    imgs11 = page.evaluate("""[...document.querySelectorAll('.rd-body .fig img')].map(i => ({src: i.src.split('/').pop(), ok: i.complete && i.naturalWidth > 0}))""")
    bad11 = [i for i in imgs11 if not i['ok']]
    note(f'gambar bab11 gagal: {bad11}')
    assert not bad11
    page.screenshot(path=str(SHOT / 'desktop-bab11-materi.png'))

    note('== LATIHAN BAB 5 (packaging, 5 soal) ==')
    page.goto(BASE + '/#/bab/5/latihan', wait_until='networkidle')
    page.wait_for_timeout(700)
    page.locator('.qz[data-key="5"] [data-act="qz-start"]').click()
    page.wait_for_timeout(400)
    answer_all(page, '5', QMAP, 5)
    score = page.locator('.qz[data-key="5"] .score b').inner_text()
    note(f'nilai latihan bab5: {score}')
    assert score == '100', score

    note('== UAS 65 ==')
    page.goto(BASE + '/#/latihan', wait_until='networkidle')
    page.reload(wait_until='networkidle'); page.wait_for_timeout(700)
    page.locator('.qz[data-key="uas"] [data-act="qz-start"]').click()
    page.wait_for_timeout(400)
    answer_all(page, 'uas', QMAP, 65)
    score = page.locator('.qz[data-key="uas"] .score b').inner_text()
    note(f'nilai UAS: {score}')
    assert score == '100', score
    page.screenshot(path=str(SHOT / 'desktop-uas-nilai100.png'))

    note('== KUis CAMPURAN 12 ==')
    page.goto(BASE + '/#/latihan', wait_until='networkidle')
    page.reload(wait_until='networkidle'); page.wait_for_timeout(700)
    page.locator('.qz[data-key="mixed"] [data-act="qz-start"]').click()
    page.wait_for_timeout(400)
    answer_all(page, 'mixed', QMAP, 12)
    score = page.locator('.qz[data-key="mixed"] .score b').inner_text()
    note(f'nilai campuran: {score}')
    assert score == '100', score

    note(f'console errors: {errors}')
    assert not errors, errors
    browser.close()

print('RUN2 PASS')
