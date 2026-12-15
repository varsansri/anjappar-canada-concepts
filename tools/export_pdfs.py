"""Export faithful desktop concept previews as readable A3 landscape PDFs.

Run from the project root: python tools/export_pdfs.py
Requires playwright, Pillow, PyMuPDF, and an installed Playwright Chromium.
"""

from io import BytesIO
from pathlib import Path

import pymupdf as fitz
from PIL import Image
from playwright.sync_api import sync_playwright


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "pdf"
OUT.mkdir(exist_ok=True)
REPO_URL = "https://varsansri.github.io/anjappar-canada-concepts"
CONCEPTS = (
    ("feast", "Feast Table"),
    ("split", "Side by Side"),
    ("plate", "Big Plate"),
    ("ivory", "Ivory and Maroon"),
    ("teak", "Teak and Brass"),
    ("market", "Banana Leaf Market"),
    ("mansion", "Chettinad Mansion"),
    ("noir", "Banana Leaf Noir"),
    ("kolam", "Kolam"),
)
PAGE_W, PAGE_H = 1190.55, 841.89  # A3 landscape, points
MARGIN = 18
CONTENT_W = PAGE_W - 2 * MARGIN
CONTENT_H = PAGE_H - 2 * MARGIN - 13


def condense_empty_space(image: Image.Image) -> Image.Image:
    """Shorten long, visually empty scroll pauses without removing content."""
    sample = image.resize((120, image.height), Image.Resampling.BOX)
    pixels = sample.load()
    empty = []
    for y in range(sample.height):
        row = [pixels[x, y] for x in range(sample.width)]
        empty.append(all(max(p[c] for p in row) - min(p[c] for p in row) < 8 for c in range(3)))
    keep = []
    start = 0
    while start < image.height:
        end = start + 1
        while end < image.height and empty[end] == empty[start]:
            end += 1
        if empty[start] and end - start > 500:
            keep.extend(((start, start + 110), (end - 110, end)))
        else:
            keep.append((start, end))
        start = end
    height = sum(end - start for start, end in keep)
    output = Image.new("RGB", (image.width, height))
    y = 0
    for start, end in keep:
        output.paste(image.crop((0, start, image.width, end)), (0, y))
        y += end - start
    return output


def export_one(browser, slug: str, title: str) -> None:
    page = browser.new_page(viewport={"width": 1440, "height": 900}, device_scale_factor=1)
    page.goto((ROOT / slug / "index.html").as_uri(), wait_until="load")
    page.evaluate("document.fonts.ready")
    page.evaluate("document.documentElement.classList.add('no-motion')")
    height = page.evaluate("document.documentElement.scrollHeight")
    for y in range(0, height, 750):
        page.evaluate("(y) => window.scrollTo(0, y)", y)
        page.wait_for_timeout(65)
    page.evaluate("window.scrollTo(0, 0)")
    page.wait_for_timeout(300)
    image = Image.open(BytesIO(page.screenshot(full_page=True, animations="disabled"))).convert("RGB")
    image = condense_empty_space(image)
    page.close()

    document = fitz.open()
    scale = CONTENT_W / image.width
    tile_h = int(CONTENT_H / scale)
    for top in range(0, image.height, tile_h):
        tile = image.crop((0, top, image.width, min(top + tile_h, image.height)))
        stream = BytesIO()
        tile.save(stream, format="JPEG", quality=91, subsampling=0, optimize=True)
        pdf_page = document.new_page(width=PAGE_W, height=PAGE_H)
        rect = fitz.Rect(MARGIN, MARGIN, PAGE_W - MARGIN, MARGIN + tile.height * scale)
        pdf_page.insert_image(rect, stream=stream.getvalue())
        footer_y = PAGE_H - 11
        pdf_page.insert_text((MARGIN, footer_y), f"Anjappar Canada / {title} / design concept", fontsize=8, color=(0.24, 0.29, 0.25))
        pdf_page.insert_text((PAGE_W - MARGIN - 315, footer_y), f"{REPO_URL}/{slug}/    {len(document)}", fontsize=8, color=(0.24, 0.29, 0.25))
    document.set_metadata({"title": f"Anjappar Canada — {title}", "subject": "Website design concept"})
    target = OUT / f"{slug}.pdf"
    document.save(target, garbage=4, deflate=True)
    print(f"{target.name}: {len(document)} pages, {target.stat().st_size / 1024 / 1024:.1f} MB")
    document.close()


def main() -> None:
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        try:
            for slug, title in CONCEPTS:
                export_one(browser, slug, title)
        finally:
            browser.close()


if __name__ == "__main__":
    main()
