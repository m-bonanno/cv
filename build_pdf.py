"""Rigenera Matteo_Bonanno_CV.pdf da cv.html (richiede: pip install playwright && playwright install chromium)."""
from pathlib import Path
from playwright.sync_api import sync_playwright
here = Path(__file__).resolve().parent
with sync_playwright() as pw:
    browser = pw.chromium.launch()
    page = browser.new_page()
    page.goto((here / "cv.html").as_uri())
    page.evaluate("document.fonts.ready")
    page.pdf(path=str(here / "Matteo_Bonanno_CV.pdf"), format="A4", print_background=True, prefer_css_page_size=True)
    browser.close()
print("PDF creato")
