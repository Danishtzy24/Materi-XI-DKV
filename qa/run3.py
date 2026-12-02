# -*- coding: utf-8 -*-
"""QA Playwright situs Figma XI — run 3: mobile 390px overflow + dark mode."""
import pathlib
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path('/home/user/repo-figma')
PORT = 5191
BASE = f'http://localhost:{PORT}'
SHOT = ROOT / 'qa'

errors = []
def note(msg): print(msg, flush=True)

def check_ov(page, label):
    ov = page.evaluate('document.documentElement.scrollWidth - window.innerWidth')
    note(f'overflow-x {label}: {ov}')
    assert ov <= 0, (label, ov)

with sync_playwright() as p:
    browser = p.chromium.launch()

    note('== MOBILE 390px ==')
    ctx = browser.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True)
    page = ctx.new_page()
    page.on('console', lambda m: errors.append(m.text) if m.type == 'error' else None)
    page.on('pageerror', lambda e: errors.append(f'PAGEERROR: {e}'))

    page.goto(BASE + '/#/', wait_until='networkidle')
    page.wait_for_timeout(700)
    check_ov(page, 'home m390')
    page.screenshot(path=str(SHOT / 'm390-home.png'))

    page.goto(BASE + '/#/bab/3/materi', wait_until='networkidle')
    page.wait_for_timeout(800)
    check_ov(page, 'bab3 materi m390')
    page.screenshot(path=str(SHOT / 'm390-bab3-materi.png'))

    page.goto(BASE + '/#/bab/2/materi', wait_until='networkidle')
    page.wait_for_timeout(800)
    check_ov(page, 'bab2 materi m390 (tabel)')
    page.screenshot(path=str(SHOT / 'm390-bab2-materi.png'))

    page.goto(BASE + '/#/latihan', wait_until='networkidle')
    page.wait_for_timeout(700)
    check_ov(page, 'latihan m390')
    ctx.close()

    note('== DARK MODE ==')
    ctx = browser.new_context(viewport={'width': 1440, 'height': 960}, color_scheme='dark')
    page = ctx.new_page()
    page.on('console', lambda m: errors.append(m.text) if m.type == 'error' else None)
    page.on('pageerror', lambda e: errors.append(f'PAGEERROR: {e}'))
    page.goto(BASE + '/#/', wait_until='networkidle')
    page.wait_for_timeout(700)
    theme = page.evaluate('document.documentElement.dataset.theme')
    note(f'theme dark: {theme}')
    assert theme == 'dark', theme
    check_ov(page, 'home dark')
    page.screenshot(path=str(SHOT / 'desktop-dark-home.png'))
    page.goto(BASE + '/#/bab/1/materi', wait_until='networkidle')
    page.wait_for_timeout(800)
    check_ov(page, 'bab1 materi dark')
    page.screenshot(path=str(SHOT / 'desktop-dark-bab1.png'))
    ctx.close()

    note(f'console errors: {errors}')
    assert not errors, errors
    browser.close()

print('RUN3 PASS')
