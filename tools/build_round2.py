"""Build the three restaurant homepages (ivory, teak, market) from one shared skeleton.

Run from the project root: python tools/build_round2.py
Each theme supplies its fonts, tokens, decoration CSS and hero pictures; the markup is shared.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

ICON_SEARCH = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7" fill="none" stroke="currentColor" stroke-width="2"/><path d="M16.5 16.5L21 21" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>'
ICON_BAG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 8h14l-1.2 12.2a1 1 0 0 1-1 .8H7.2a1 1 0 0 1-1-.8L5 8z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><path d="M9 8V6a3 3 0 0 1 6 0v2" fill="none" stroke="currentColor" stroke-width="2"/></svg>'
ICON_PREV = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ICON_NEXT = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'

THEMES = {
    "ivory": {
        "name": "Ivory and Maroon", "n": 4, "logo": "logo-red",
        "fonts": "family=Young+Serif&family=Hind+Madurai:wght@400;500;600;700",
        "order": ["hero-wide", "promos3", "dishes", "cats", "menu", "catering", "story", "visit"],
        "slides": ["hero-chicken", "prawn", "kothu"],
        "story": "../assets/chettinad-mansion-colors.jpg",
    },
    "teak": {
        "name": "Teak and Brass", "n": 5, "start": "Starters", "logo": "logo-white",
        "fonts": "family=Marcellus&family=Catamaran:wght@400;500;600;700",
        "order": ["hero-full", "dishes", "promos3", "menu", "story", "catering", "visit"],
        "slides": ["mutton-sukka", "biryani", "kothu"],
        "story": "../img/mansion.jpg",
    },
    "market": {
        "name": "Banana Leaf Market", "n": 6, "logo": "logo-red",
        "order": ["hero-split", "cats", "menu", "dishes", "catering", "story", "visit"],
        "fonts": "family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,800&family=Mukta:wght@400;500;600;700&family=Mukta+Malar:wght@400;500;600;700",
        "slides": ["chicken65", "prawn", "kothu"],
        "story": "../img/mansion.jpg",
    },
}

OPTIONS = [("ivory", "4"), ("teak", "5"), ("market", "6"), ("feast", "7"), ("split", "8"), ("plate", "9")]


BLOCKS = {
    'cats': '''  <section class="sec" aria-labelledby="cats-h">
    <div class="sec-head"><div><h2 id="cats-h">Pick a section</h2></div></div>
    <div class="cats" id="cats"></div>
  </section>
''',
    'dishes': '''  <section class="sec" id="dishes" aria-labelledby="dishes-h">
    <div class="sec-head"><div><h2 id="dishes-h">Signature dishes</h2><p>The dishes Anjappar is known for.</p></div></div>
    <div class="grid" id="dishes-grid"></div>
  </section>
''',
    'menu': '''  <section class="sec" id="menu" aria-labelledby="menu-h">
    <div class="sec-head">
      <div><h2 id="menu-h">The full menu</h2><p><span data-status>Open today</span>. Order for pickup, or call the branch.</p></div>
      <label class="toggle"><input type="checkbox" data-veg-only> Vegetarian only</label>
    </div>
    <label class="search menu-search">{ICON_SEARCH}<span class="sr">Search the menu</span><input type="search" data-search placeholder="Search the menu"></label>
    <div class="tabs" id="menu-tabs" role="group" aria-label="Menu sections"></div>
    <h3 class="menu-title" id="menu-title" aria-live="polite"></h3>
    <ul class="menu-list" id="menu-list"></ul>
  </section>
''',
    'catering': '''  <section class="sec" id="catering" aria-labelledby="cater-h">
    <div class="sec-head"><div><h2 id="cater-h">Catering menu</h2><p>Small, medium and large trays, and thali meals for 20, 25 or 30 people.</p></div></div>
    <div class="cater">
      <div class="trays-box">
        <div class="tabs" id="tray-tabs" role="group" aria-label="Catering sections"></div>
        <div class="trays-scroll"><table class="trays" id="trays"></table></div>
      </div>
      <form class="form" data-concept="Thank you. In the live site this goes to the branch you picked.">
        <h3>Ask about catering</h3><p>Tell us the date and how many people.</p>
        <div class="fields">
          <label>Name<input name="cname" autocomplete="name" required></label>
          <label>Phone or email<input name="contact" required></label>
          <label>Date<input name="edate" type="date" required></label>
          <label>People<input name="eguests" type="number" min="1" required></label>
          <label class="full">Branch<select name="branch"><option>Scarborough</option><option>Mississauga</option><option>Brampton</option></select></label>
          <label class="full">What would you like?<textarea name="notes"></textarea></label>
        </div>
        <button class="btn" type="submit">Send enquiry</button>
        <p class="form-done" role="status" hidden></p>
      </form>
    </div>
  </section>
''',
    'story': '''  <section class="sec" id="about" aria-labelledby="story-h">
    <div class="story">
      <figure><img src="{story}" alt="A traditional Chettinad house" width="1200" height="800" loading="lazy"></figure>
      <div class="txt">
        <h2 id="story-h">Since 1964</h2>
        <p>Anjappar opened in Chennai in 1964, serving the food of Chettinad, the region around Karaikudi in Tamil Nadu. There are now more than 50 Anjappar restaurants around the world, three of them in the Greater Toronto Area.</p>
        <dl class="facts"><div><dt>First restaurant</dt><dd>Chennai, 1964</dd></div><div><dt>Cuisine</dt><dd>Chettinad</dd></div><div><dt>In the GTA</dt><dd>3 branches</dd></div></dl>
      </div>
    </div>
  </section>
''',
    'visit': '''  <section class="sec" id="visit" aria-labelledby="visit-h">
    <div class="sec-head"><div><h2 id="visit-h">Our three branches</h2><p>Open every day. Delivery is through DoorDash, Uber Eats and SkipTheDishes.</p></div></div>
    <div class="visit-grid" id="branch-grid"></div>
  </section>
''',
}
SLIDER = '''    <section class="slider" data-slider aria-roledescription="carousel" aria-label="Highlights">
      <div class="slide" data-title="Chettinad food since 1964">
        <div class="copy">
          <h1>Chettinad food since 1964</h1>
          <p>Biriyani, pepper chicken, dosa and banana leaf meals in Scarborough, Mississauga and Brampton.</p>
          <div class="acts"><a class="btn" href="#menu">See the menu</a><a class="btn alt" href="#visit">Find a branch</a></div>
        </div>
        <div class="pic"><img src="../img/{s1}.jpg" alt="" width="1344" height="756" fetchpriority="high"></div>
      </div>
      <div class="slide" data-title="20% off takeout">
        <div class="copy">
          <h2>20% off takeout</h2>
          <p>On your whole bill when the order is $50 or more before tax.</p>
          <div class="acts"><a class="btn" href="#menu">Order takeout</a><a class="btn alt" href="#visit">Call a branch</a></div>
        </div>
        <div class="pic"><img src="../img/{s2}.jpg" alt="" width="1344" height="756" loading="lazy"></div>
      </div>
      <div class="slide" data-title="Catering trays and thalis">
        <div class="copy">
          <h2>Catering trays and thalis</h2>
          <p>Trays in three sizes, and thali meals for 20, 25 or 30 people.</p>
          <div class="acts"><a class="btn" href="#catering">See catering prices</a></div>
        </div>
        <div class="pic"><img src="../img/{s3}.jpg" alt="" width="1344" height="756" loading="lazy"></div>
      </div>
      <div class="ctrl"><button type="button" data-prev aria-label="Previous slide">{ICON_PREV}</button><div class="dots"></div><button type="button" data-next aria-label="Next slide">{ICON_NEXT}</button></div>
    </section>
'''
OFFER = '''<a class="promo" href="#menu" data-cat-link="{cat}"><img src="../img/{img}.jpg" alt="" width="672" height="378" loading="lazy"><h2>{title}</h2><p>{text}</p></a>'''
OFFERS = [
    OFFER.format(cat="Biriyani", img="biryani", title="Buy 3 biriyanis, 4th free", text="Dine-in only. The lowest priced one is free."),
    OFFER.format(cat="Meals", img="meals", title="Buy 3 thalis, 4th free", text="Dine-in only. The lowest priced one is free."),
    OFFER.format(cat="Chicken", img="hero-chicken", title="2 free parottas or butter naans", text="With selected gravies. Dine-in only, no sharing."),
]
PROMOS2 = '    <div class="promos">\n      ' + "\n      ".join(OFFERS[:2]) + '\n    </div>\n'
PROMOS3 = '  <section class="promo-row" aria-label="Offers">\n    ' + "\n    ".join(OFFERS) + '\n  </section>\n'


def page(slug: str, t: dict) -> str:
    css = (ROOT / slug / "theme.css").read_text(encoding="utf-8")
    nav = "".join(f'<a href="../{s}/"{" aria-current=\"page\"" if s == slug else ""}>{label}</a>' for s, label in OPTIONS)
    s1, s2, s3 = t["slides"]
    v = dict(s1=s1, s2=s2, s3=s3, story=t["story"], ICON_PREV=ICON_PREV, ICON_NEXT=ICON_NEXT, ICON_SEARCH=ICON_SEARCH)
    slider = SLIDER.format(**v)
    pre = ""
    parts = []
    for k in t["order"]:
        if k == "hero-split":
            parts.append('  <div class="hero">\n' + slider + PROMOS2 + '  </div>\n')
        elif k == "hero-wide":
            parts.append('  <div class="hero hero-wide">\n' + slider + '  </div>\n')
        elif k == "hero-full":
            pre = '<div class="hero hero-full">\n' + slider + '</div>\n'
        elif k == "promos3":
            parts.append(PROMOS3)
        else:
            parts.append(BLOCKS[k].format(**v))
    body = "\n".join(parts)
    return f"""<!DOCTYPE html>
<html lang="en-CA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Anjappar Chettinad Canada · Option {t['n']}, {t['name']} (design concept)</title>
<meta name="description" content="Design concept for Anjappar Chettinad Canada: Chettinad restaurant menu, takeout and catering in Scarborough, Mississauga and Brampton.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?{t['fonts']}&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../shared/concept.css">
<link rel="stylesheet" href="../shared/home.css">
<link rel="stylesheet" href="../shared/cart.css">
<style>
{css}
</style>
</head>
<body class="t-{slug}">
<div class="concept-bar">
  <span>Design concept for Anjappar Chettinad Canada. Menu, prices and hours are from your current website.</span>
  <nav aria-label="Concept options"><a href="../">All options</a>{nav}</nav>
</div>

<header class="topbar">
  <div class="wrap">
    <a class="logo" href="#top"><img src="../img/{t['logo']}.png" alt="Anjappar South Indian Cuisine" width="400" height="110"></a>
    <nav class="mainnav" aria-label="Main"><a href="#menu">Menu</a><a href="#dishes">Signature</a><a href="#catering">Catering</a><a href="#about">About</a><a href="#visit">Branches</a></nav>
    <div class="tools">
      <label class="search">{ICON_SEARCH}<span class="sr">Search the menu</span><input type="search" data-search placeholder="Search biriyani, dosa, prawn"></label>
      <button type="button" class="cartbtn" data-cart-open>{ICON_BAG}<span>Order</span><span data-cart-count>0</span></button>
    </div>
  </div>
</header>
<div class="servicebar"><div class="wrap">
  <span><b data-status>Open today</b></span>
  <span class="calls"><a href="tel:+14162652695">Scarborough 416-265-2695</a><a href="tel:+19052722232">Mississauga 905-272-2232</a><a href="tel:+19054507575">Brampton 905-450-7575</a></span>
</div></div>

<div class="band" aria-hidden="true"></div>

{pre}<div class="wrap layout" id="top">
<main class="content">
  <p data-search-note role="status"></p>
{body}</main>

<aside class="minicart" aria-label="Your order">
  <h2>Your order</h2>
  <div class="mc-body"></div>
</aside>
</div>

<footer class="foot">
  <div class="band" aria-hidden="true"></div>
  <div class="wrap">
    <div class="foot-grid">
      <div class="brand"><img src="../img/logo-white.png" alt="Anjappar South Indian Cuisine" width="400" height="110" loading="lazy"><p>Chettinad food since 1964.</p></div>
      <div><h2>Menu</h2><ul><li><a href="#menu">Full menu</a></li><li><a href="#dishes">Signature dishes</a></li><li><a href="#catering">Catering</a></li><li><a href="#about">About</a></li></ul></div>
      <div><h2>Scarborough</h2><ul><li>3090 Eglinton Ave E</li><li><a href="tel:+14162652695">416-265-2695</a></li></ul></div>
      <div><h2>Mississauga</h2><ul><li>4310 Sherwood Towne Blvd, Unit 1</li><li><a href="tel:+19052722232">905-272-2232</a></li></ul></div>
      <div><h2>Brampton</h2><ul><li>1 Bartley Bull Pkwy, Unit 5</li><li><a href="tel:+19054507575">905-450-7575</a></li></ul></div>
      <div><h2>Follow and write</h2><ul><li><a href="https://www.instagram.com/anjapparcan">Instagram</a></li><li><a href="https://www.facebook.com/AnjapparCan">Facebook</a></li><li><a href="mailto:info@anjapparcanada.ca">info@anjapparcanada.ca</a></li></ul></div>
    </div>
    <div class="legal">
      <p>Design concept by Mi Media Labs for Anjappar Chettinad Canada, not the live site. Menu and prices from anjapparcanada.ca, to be confirmed before launch. Some photos are samples. Prices in CAD plus 13% HST.</p>
      <details class="credits"><summary>Photo credits</summary><p>{{CREDITS}}</p></details>
    </div>
  </div>
</footer>

<script src="../shared/data.js"></script>
<script src="../shared/menu.js"></script>
<script src="../shared/cart.js"></script>
<script src="../shared/shop.js"></script>
<script>
document.documentElement.classList.add('js');
AJHome.init({{ key: 'aj3-{slug}', start: '{t.get('start', 'Biriyani')}', imgBase: '../img/' }});
(function () {{
  /* mini cart (shown as a sticky column in the market design) */
  const mc = document.querySelector('.mc-body');
  function drawMini(e) {{
    const items = (e && e.detail ? e.detail.items : AJCart.state.items), t = AJCart.totals();
    mc.innerHTML = items.length ? `<ul class="mc-list">${{items.map((i) => {{ const d = AJ.byId(i.id); return `<li><span>${{i.qty}} × ${{d.name}}</span><span>${{AJ.money(d.price * i.qty)}}</span></li>`; }}).join('')}}</ul>
      <p class="mc-total"><span>Subtotal</span><span>${{AJ.money(t.sub)}}</span></p><button type="button" class="btn" data-cart-open>Review and checkout</button>`
      : `<p class="mc-empty">Nothing here yet. Add a dish from the menu.</p>`;
    const left = Math.max(0, AJ.takeout.min - t.sub), st = AJ.status();
    mc.insertAdjacentHTML('beforeend', `<p class="mc-ship">${{t.sub === 0 ? 'Takeout orders of $50 or more get 20% off.' : left ? `Add ${{AJ.money(left)}} more for 20% off takeout.` : `20% off takeout: you save ${{AJ.money(t.off)}}.`}}
      <span class="mc-meter" aria-hidden="true"><i style="transform:scaleX(${{Math.min(1, t.sub / AJ.takeout.min)}})"></i></span></p>
      <p class="mc-status"><b>${{st.text}}</b><span>Delivery is through DoorDash, Uber Eats and SkipTheDishes.</span></p>`);
  }}
  document.addEventListener('aj:cart', drawMini); drawMini();
}})();
</script>
</body>
</html>
"""


USED = ["chettinad-mansion-colors"]


def credits() -> str:
    import html, json
    data = {Path(c["file"]).stem: c for c in json.loads((ROOT / "assets" / "credits.json").read_text(encoding="utf-8"))}
    parts = []
    for k in USED:
        c = data[k]
        parts.append(f'<a href="{html.escape(c["page"])}">“{html.escape(c["title"][:60])}”</a> by {html.escape(c["creator"] or "unknown")}, {html.escape(c["license"])}')
    return "Painted house photo: " + "; ".join(parts) + ". Signature dish photos and logo are from anjapparcanada.ca. The other photos are generated samples."


def main() -> None:
    for slug, t in THEMES.items():
        out = ROOT / slug / "index.html"
        out.write_text(page(slug, t).replace("{CREDITS}", credits()), encoding="utf-8")
        print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
