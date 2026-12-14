"""Check a running Streamlit application and save real browser screenshots."""
from pathlib import Path
import sys
from playwright.sync_api import sync_playwright

url=sys.argv[1] if len(sys.argv)>1 else 'http://localhost:8501'
Path('artifacts').mkdir(exist_ok=True)

def check(page, name):
    page.locator('[data-testid="stPlotlyChart"] .js-plotly-plot').first.wait_for(timeout=90000)
    assert not page.locator('[data-testid="stException"]').count()
    page.screenshot(path=f'artifacts/{name}.png',full_page=True)

with sync_playwright() as p:
    browser=p.chromium.launch()
    page=browser.new_page(viewport={'width':1440,'height':1024})
    page.goto(url)
    page.get_by_text('Fit statistics CSV',exact=True).first.wait_for(timeout=90000)
    check(page,'laboratory')
    page.get_by_text('Population',exact=True).first.click()
    page.get_by_text('Filtered sample CSV',exact=True).first.wait_for(timeout=90000)
    page.locator('[data-testid="stPlotlyChart"] .js-plotly-plot').nth(1).wait_for(timeout=90000)
    check(page,'population')
    mobile=browser.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True)
    mobile.goto(url)
    mobile.get_by_text('Fit statistics CSV',exact=True).first.wait_for(timeout=90000)
    check(mobile,'mobile')
    browser.close()
