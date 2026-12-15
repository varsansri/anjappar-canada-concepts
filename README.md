# Anjappar Canada website concepts

Responsive design concepts for review. Round 3 (options 4 to 6) is a restaurant-only homepage using the menu, prices, hours and offers from anjapparcanada.ca:

| Concept | Website | PDF |
| --- | --- | --- |
| Ivory and Maroon | [Open](https://varsansri.github.io/anjappar-canada-concepts/ivory/) | [Download](https://varsansri.github.io/anjappar-canada-concepts/pdf/ivory.pdf) |
| Teak and Brass | [Open](https://varsansri.github.io/anjappar-canada-concepts/teak/) | [Download](https://varsansri.github.io/anjappar-canada-concepts/pdf/teak.pdf) |
| Banana Leaf Market | [Open](https://varsansri.github.io/anjappar-canada-concepts/market/) | [Download](https://varsansri.github.io/anjappar-canada-concepts/pdf/market.pdf) |

Options 7 to 9 use photos, type and solid colour only (no drawn icons, lines or patterns):

| Concept | Website | PDF |
| --- | --- | --- |
| Feast Table | [Open](https://varsansri.github.io/anjappar-canada-concepts/feast/) | [Download](https://varsansri.github.io/anjappar-canada-concepts/pdf/feast.pdf) |
| Side by Side | [Open](https://varsansri.github.io/anjappar-canada-concepts/split/) | [Download](https://varsansri.github.io/anjappar-canada-concepts/pdf/split.pdf) |
| Big Plate | [Open](https://varsansri.github.io/anjappar-canada-concepts/plate/) | [Download](https://varsansri.github.io/anjappar-canada-concepts/pdf/plate.pdf) |

They are built with `python tools/build_round4.py`.

Round 1, kept for reference:

| Concept | Website | PDF |
| --- | --- | --- |
| Chettinad Mansion | [Open](https://varsansri.github.io/anjappar-canada-concepts/mansion/) | [Download](https://varsansri.github.io/anjappar-canada-concepts/pdf/mansion.pdf) |
| Banana Leaf Noir | [Open](https://varsansri.github.io/anjappar-canada-concepts/noir/) | [Download](https://varsansri.github.io/anjappar-canada-concepts/pdf/noir.pdf) |
| Kolam | [Open](https://varsansri.github.io/anjappar-canada-concepts/kolam/) | [Download](https://varsansri.github.io/anjappar-canada-concepts/pdf/kolam.pdf) |

The [comparison page](https://varsansri.github.io/anjappar-canada-concepts/) links every option. This is a design review site: checkout is a sample, as are some photos and the round 1 menus. No payment or order is submitted. Branch details and hours should be reconfirmed before a production launch.

The round-3 pages are built from one template with `python tools/build_round2.py` (each folder's `theme.css` holds its look). Dining and catering prices live in `shared/menu.js`; the page renderer and signature dishes are in `shared/shop.js`. Found photos and their licences are listed in `assets/credits.json` and credited in each page footer.

The desktop preview PDFs can be regenerated with `python tools/export_pdfs.py`. That script requires Playwright with Chromium, Pillow, and PyMuPDF.

