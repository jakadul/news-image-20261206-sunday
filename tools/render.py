"""Build the page and screenshot it at 1024x1024 with headless Chromium.

Usage: python3 tools/render.py [out.png]
Prints any text box that overflows its space, any text set under 13 px, and the footer's bottom edge (must be <= 1022).
"""
import subprocess
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
CHROME = "/root/.cache/ms-playwright/chromium-1255/chrome-linux64/chrome"

page_file = ROOT / "build" / "page.html"
page_file.parent.mkdir(exist_ok=True)
out = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "entry.png"
subprocess.run([sys.executable, str(ROOT / "src" / "build.py"), str(page_file)], check=True)

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=CHROME)
    tab = browser.new_page(viewport={"width": 1024, "height": 1024})
    tab.goto(page_file.as_uri())
    tab.wait_for_timeout(300)
    tab.screenshot(path=str(out))
    print("overflow:", tab.evaluate("""[...document.querySelectorAll('.txt, .txt p, h2, .why, .also, .also li, .kick, .check, .legend, .num, .dek, .src, .tag, .reach')]
        .filter(e => e.scrollHeight > e.clientHeight + 1 || e.scrollWidth > e.clientWidth + 1)
        .map(e => e.className + ': ' + e.innerText.slice(0, 60))"""))
    print("small text:", tab.evaluate("""[...document.querySelectorAll('body *')].filter(e => !e.closest('svg')
        && [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())
        && parseFloat(getComputedStyle(e).fontSize) < 13).map(e => e.tagName + '.' + e.className)"""))
    print("footer bottom:", tab.evaluate("document.querySelector('footer').getBoundingClientRect().bottom"))
    browser.close()
print("wrote", out)
