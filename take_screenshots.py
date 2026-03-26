"""
Auto-screenshot script using Playwright.
Captures key pages of the Frame Gallery app running at http://localhost:8000

Install dependencies first:
    pip install playwright
    playwright install chromium
"""

import asyncio
from pathlib import Path
from playwright.async_api import async_playwright

BASE_URL = "http://localhost:8000"
OUTPUT_DIR = Path("screenshots")

PAGES = [
    {"name": "01_home",        "url": "/",             "title": "Home Page"},
    {"name": "02_photos",      "url": "/photos/",      "title": "All Photos"},
    {"name": "03_albums",      "url": "/albums/",      "title": "Albums"},
    {"name": "04_search",      "url": "/search/",      "title": "Search"},
    {"name": "05_admin",       "url": "/admin/",       "title": "Admin Login"},
]

async def take_screenshots():
    OUTPUT_DIR.mkdir(exist_ok=True)

    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={"width": 1280, "height": 800})

        for item in PAGES:
            url = BASE_URL + item["url"]
            print(f"Capturing: {item['title']} → {url}")
            await page.goto(url, wait_until="networkidle")
            path = OUTPUT_DIR / f"{item['name']}.png"
            await page.screenshot(path=str(path), full_page=True)
            print(f"  Saved: {path}")

        # Also capture a photo detail page if one exists
        try:
            await page.goto(BASE_URL + "/photos/1/", wait_until="networkidle")
            path = OUTPUT_DIR / "06_photo_detail.png"
            await page.screenshot(path=str(path), full_page=True)
            print(f"  Saved: {path}")
        except Exception:
            pass

        await browser.close()
        print(f"\nDone! Screenshots saved to: {OUTPUT_DIR.resolve()}")

if __name__ == "__main__":
    asyncio.run(take_screenshots())
