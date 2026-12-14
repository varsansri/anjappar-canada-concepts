# Anjappar Canada website concepts

Responsive design concepts for review. Round 2 (options 4 to 6) is one homepage that sells both restaurant food and a shipped pantry:

| Concept | Website | PDF |
| --- | --- | --- |
| Kanjivaram Silk | [Open](https://varsansri.github.io/anjappar-canada-concepts/silk/) | [Download](https://varsansri.github.io/anjappar-canada-concepts/pdf/silk.pdf) |
| Tanjore Gold | [Open](https://varsansri.github.io/anjappar-canada-concepts/tanjore/) | [Download](https://varsansri.github.io/anjappar-canada-concepts/pdf/tanjore.pdf) |
| Banana Leaf Market | [Open](https://varsansri.github.io/anjappar-canada-concepts/market/) | [Download](https://varsansri.github.io/anjappar-canada-concepts/pdf/market.pdf) |

Round 1, kept for reference:

| Concept | Website | PDF |
| --- | --- | --- |
| Chettinad Mansion | [Open](https://varsansri.github.io/anjappar-canada-concepts/mansion/) | [Download](https://varsansri.github.io/anjappar-canada-concepts/pdf/mansion.pdf) |
| Banana Leaf Noir | [Open](https://varsansri.github.io/anjappar-canada-concepts/noir/) | [Download](https://varsansri.github.io/anjappar-canada-concepts/pdf/noir.pdf) |
| Kolam | [Open](https://varsansri.github.io/anjappar-canada-concepts/kolam/) | [Download](https://varsansri.github.io/anjappar-canada-concepts/pdf/kolam.pdf) |

The [comparison page](https://varsansri.github.io/anjappar-canada-concepts/) links every option. This is a design review site: menu items, prices, photos, delivery terms, and checkout are samples. No payment or order is submitted. Branch details and hours should be reconfirmed before a production launch.

The round-2 pages are built from one template with `python tools/build_round2.py` (each folder's `theme.css` holds its look). Shop products and photo remaps live in `shared/shop.js`. Found photos and their licences are listed in `assets/credits.json` and credited in each page footer.

The desktop preview PDFs can be regenerated with `python tools/export_pdfs.py`. That script requires Playwright with Chromium, Pillow, and PyMuPDF.

