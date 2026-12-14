"""Build the three round-2 homepages (silk, tanjore, market) from one shared skeleton.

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
        "name": "Ivory and Maroon", "n": 4,
        "fonts": "family=Young+Serif&family=Hind+Madurai:wght@400;500;600;700",
        "order": ["hero-wide", "promos3", "cats", "shop", "dishes", "feasts", "story", "visit"],
        "slides": ["hero-chicken", "p-gift-box", "meals"], "promos": ["mutton-sukka", "p-gift-box"],
        "story": "../assets/chettinad-mansion-colors.jpg",
    },
    "teak": {
        "name": "Teak and Brass", "n": 5,
        "fonts": "family=Marcellus&family=Catamaran:wght@400;500;600;700",
        "order": ["hero-full", "dishes", "promos3", "feasts", "story", "cats", "shop", "visit"],
        "slides": ["mutton-sukka", "p-pepper-masala", "biryani"], "promos": ["crab", "p-athirasam"],
        "story": "../img/mansion.jpg",
    },
    "market": {
        "name": "Banana Leaf Market", "n": 6,
        "order": ["hero-split", "cats", "shop", "dishes", "feasts", "story", "visit"],
        "fonts": "family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,800&family=Mukta+Malar:wght@400;500;600;700",
        "slides": ["chicken65", "p-sambar-powder", "meals"], "promos": ["biryani", "p-gift-box"],
        "story": "../img/mansion.jpg",
    },
}

OPTIONS = [("ivory", "4 Ivory and Maroon"), ("teak", "5 Teak and Brass"), ("market", "6 Banana Leaf Market")]


BLOCKS = {
    'cats': '''  <section class="sec" aria-labelledby="cats-h">
    <div class="sec-head"><div><h2 id="cats-h">Shop by category</h2></div></div>
    <div class="cats lift" id="cats"></div>
  </section>
''',
    'shop': '''  <section class="sec" id="shop" aria-labelledby="shop-h">
    <div class="sec-head">
      <div><h2 id="shop-h">The Chettinad pantry</h2><p>Masalas, pickles and sweets, shipped across Canada in 2 to 5 business days.</p></div>
      <div class="tabs" role="group" aria-label="Filter the pantry">
        <button type="button" data-filter="All" aria-pressed="true">All</button><button type="button" data-filter="Masalas" aria-pressed="false">Masalas</button><button type="button" data-filter="Pickles" aria-pressed="false">Pickles</button><button type="button" data-filter="Sweets and snacks" aria-pressed="false">Sweets and snacks</button><button type="button" data-filter="Ready to cook" aria-pressed="false">Ready to cook</button><button type="button" data-filter="Gift boxes" aria-pressed="false">Gift boxes</button>
      </div>
    </div>
    <div class="grid" id="best"></div>
  </section>
''',
    'dishes': '''  <section class="sec" id="dishes" aria-labelledby="dishes-h">
    <div class="sec-head">
      <div><h2 id="dishes-h">Order from the restaurant</h2><p><span data-status>Open today</span>. Pickup or delivery from your nearest branch.</p></div>
      <label class="toggle"><input type="checkbox" data-veg-only> Vegetarian only</label>
    </div>
    <div class="grid" id="dishes-grid"></div>
    <div class="more-row"><button type="button" class="btn alt" data-all-dishes>Show all 15 dishes</button></div>
  </section>
''',
    'feasts': '''  <section class="sec" id="feasts" aria-labelledby="feasts-h">
    <div class="sec-head"><div><h2 id="feasts-h">Family feasts and party trays</h2><p>Order a day ahead for trays of ten or more.</p></div></div>
    <div class="grid three" id="feasts-grid"></div>
  </section>
''',
    'story': '''  <section class="sec" aria-labelledby="story-h">
    <div class="story">
      <figure><img src="{story}" alt="Inside a Chettinad mansion in Karaikudi" width="1200" height="800" loading="lazy"><figcaption>A Chettinad mansion, Karaikudi</figcaption></figure>
      <div class="txt">
        <h2 id="story-h">Since 1964</h2>
        <p>Anjappar opened in Chennai in 1964, serving the food of Chettinad, the region around Karaikudi in Tamil Nadu. It now has restaurants in India and abroad, including three in the Greater Toronto Area.</p>
        <dl class="facts"><div><dt>First kitchen</dt><dd>Chennai, 1964</dd></div><div><dt>Cuisine</dt><dd>Chettinad</dd></div><div><dt>In the GTA</dt><dd>3 branches</dd></div><div><dt>Pantry</dt><dd>Ships Canada-wide</dd></div></dl>
      </div>
    </div>
  </section>
''',
    'visit': '''  <section class="sec" id="visit" aria-labelledby="visit-h">
    <div class="sec-head"><div><h2 id="visit-h">Visit, book or cater</h2><p>Three branches, open every day. Book a table or tell us about your event.</p></div></div>
    <div class="visit-grid" id="branch-grid"></div>
    <div class="forms">
      <form class="form" data-concept="Thank you. In the live site this request goes to the branch, and they confirm by text.">
        <h3>Book a table</h3><p>Groups of up to 20. Larger groups, use catering.</p>
        <div class="fields">
          <label>Name<input name="name" autocomplete="name" required></label>
          <label>Phone<input name="phone" type="tel" autocomplete="tel" required></label>
          <label>Branch<select name="branch"><option>Scarborough</option><option>Mississauga</option><option>Brampton</option></select></label>
          <label>Guests<input name="guests" type="number" min="1" max="20" value="4" required></label>
          <label>Date<input name="date" type="date" required></label>
          <label>Time<input name="time" type="time" min="11:30" max="21:30" value="19:00" required></label>
        </div>
        <button class="btn" type="submit">Request the table</button>
        <p class="form-done" role="status" hidden></p>
      </form>
      <form class="form" id="catering" data-concept="Thank you. In the live site the catering team replies with a menu and a quote.">
        <h3>Catering enquiry</h3><p>Weddings, poojas, birthdays and office lunches, 20 to 500 guests.</p>
        <div class="fields">
          <label>Name<input name="cname" autocomplete="name" required></label>
          <label>Email or phone<input name="contact" required></label>
          <label>Event date<input name="edate" type="date" required></label>
          <label>Guests<input name="eguests" type="number" min="20" max="500" value="80" required></label>
          <label class="full">Event and menu ideas<textarea name="notes" placeholder="For example: wedding lunch, half vegetarian, banana leaf service"></textarea></label>
        </div>
        <button class="btn" type="submit">Send enquiry</button>
        <p class="form-done" role="status" hidden></p>
      </form>
    </div>
  </section>
''',
}
SLIDER = '''    <section class="slider" data-slider aria-roledescription="carousel" aria-label="Highlights">
      <div class="slide" data-title="Chettinad food since 1964">
        <div class="copy">
          <h1>Chettinad food since 1964</h1>
          <p>Pepper chicken, mutton biryani and banana leaf meals from Scarborough, Mississauga and Brampton. Order for pickup or delivery.</p>
          <div class="acts"><a class="btn" href="#dishes">Order food</a><a class="btn alt" href="#visit">Book a table</a></div>
        </div>
        <div class="pic"><img src="../img/{s1}.jpg" alt="" width="1344" height="756" fetchpriority="high"></div>
      </div>
      <div class="slide" data-title="Masalas shipped across Canada">
        <div class="copy">
          <h2>Chettinad masalas, shipped across Canada</h2>
          <p>Masalas, pickles and sweets for your kitchen. Free shipping on orders over $75.</p>
          <div class="acts"><a class="btn" href="#shop">Shop the pantry</a><a class="btn alt" href="#shop">See gift boxes</a></div>
        </div>
        <div class="pic"><img src="../img/{s2}.jpg" alt="" width="1344" height="756" loading="lazy"></div>
      </div>
      <div class="slide" data-title="Catering for 20 to 500 guests">
        <div class="copy">
          <h2>Catering for 20 to 500 guests</h2>
          <p>Weddings, poojas and office events. Send the date and guest count for a menu and quote.</p>
          <div class="acts"><a class="btn" href="#catering">Plan catering</a><a class="btn alt" href="#feasts">Party trays</a></div>
        </div>
        <div class="pic"><img src="../img/{s3}.jpg" alt="" width="1344" height="756" loading="lazy"></div>
      </div>
      <div class="ctrl"><button type="button" data-prev aria-label="Previous slide">{ICON_PREV}</button><div class="dots"></div><button type="button" data-next aria-label="Next slide">{ICON_NEXT}</button></div>
    </section>
'''
PROMOS2 = '''    <div class="promos">
      <a class="promo" href="#feasts"><img src="../img/{p1}.jpg" alt="" width="672" height="378" loading="lazy"><h2>Family feast for 4</h2><p>Pepper chicken, biryani, chicken 65 and more · <span class="price-tag">$89.95</span></p></a>
      <a class="promo" href="#shop"><img src="../img/{p2}.jpg" alt="" width="672" height="378" loading="lazy"><h2>Chettinad spice box</h2><p>Seven masalas in a steel box · <span class="price-tag">$59.00</span></p></a>
    </div>
'''
PROMOS3 = """  <section class="promo-row" aria-label="Offers">
    <a class="promo" href="#feasts"><img src="../img/{p1}.jpg" alt="" width="672" height="378" loading="lazy"><h2>Family feast for 4</h2><p>Pepper chicken, biryani, chicken 65 and more · <span class="price-tag">$89.95</span></p></a>
    <a class="promo" href="#shop"><img src="../img/{p2}.jpg" alt="" width="672" height="378" loading="lazy"><h2>Chettinad spice box</h2><p>Seven masalas in a steel box · <span class="price-tag">$59.00</span></p></a>
    <a class="promo" href="#catering"><img src="../img/meals.jpg" alt="" width="672" height="378" loading="lazy"><h2>Catering</h2><p>Weddings, poojas and office events, 20 to 500 guests</p></a>
  </section>
"""


def page(slug: str, t: dict) -> str:
    css = (ROOT / slug / "theme.css").read_text(encoding="utf-8")
    nav = "".join(f'<a href="../{s}/"{" aria-current=\"page\"" if s == slug else ""}>{label}</a>' for s, label in OPTIONS)
    s1, s2, s3 = t["slides"]
    p1, p2 = t["promos"]
    v = dict(s1=s1, s2=s2, s3=s3, p1=p1, p2=p2, story=t["story"], ICON_PREV=ICON_PREV, ICON_NEXT=ICON_NEXT)
    slider = SLIDER.format(**v)
    pre = ""
    parts = []
    for k in t["order"]:
        if k == "hero-split":
            parts.append('  <div class="hero">\n' + slider + PROMOS2.format(**v) + '  </div>\n')
        elif k == "hero-wide":
            parts.append('  <div class="hero hero-wide">\n' + slider + '  </div>\n')
        elif k == "hero-full":
            pre = '<div class="hero hero-full">\n' + slider + '</div>\n'
        elif k == "promos3":
            parts.append(PROMOS3.format(**v))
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
<meta name="description" content="Design concept for Anjappar Chettinad Canada: order Chettinad food for pickup or delivery in the GTA, and shop Chettinad masalas, pickles and sweets shipped across Canada.">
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
  <span>Design concept for Anjappar Chettinad Canada. Sample products, photos, prices and hours.</span>
  <nav aria-label="Concept options"><a href="../">All options</a>{nav}</nav>
</div>

<header class="topbar">
  <div class="wrap">
    <a class="logo" href="#top"><b>Anjappar</b><span class="ta" lang="ta">அஞ்சப்பர் செட்டிநாடு · since 1964</span></a>
    <nav class="mainnav" aria-label="Main"><a href="#shop">Shop</a><a href="#dishes">Restaurant</a><a href="#feasts">Feasts</a><a href="#visit">Branches</a><a href="#catering">Catering</a></nav>
    <div class="tools">
      <label class="search">{ICON_SEARCH}<span class="sr">Search products and dishes</span><input type="search" data-search placeholder="Search biryani, masala, pickle"></label>
      <button type="button" class="cartbtn" data-cart-open>{ICON_BAG}<span>Cart</span><span data-cart-count>0</span></button>
    </div>
  </div>
</header>
<div class="servicebar"><div class="wrap">
  <span>Restaurant: <b data-status>Open today</b> · pickup or delivery from Scarborough, Mississauga and Brampton</span>
  <span>Pantry ships across Canada · free shipping over $75</span>
</div></div>

<div class="band" aria-hidden="true"></div>

{pre}<div class="wrap layout" id="top">
<main class="content">
  <p data-search-note role="status"></p>
{body}</main>

<aside class="minicart" aria-label="Your cart">
  <h2>Your cart</h2>
  <div class="mc-body"></div>
</aside>
</div>

<footer class="foot">
  <div class="band" aria-hidden="true"></div>
  <div class="wrap">
    <div class="foot-grid">
      <div class="brand"><b>Anjappar</b><span class="ta" lang="ta">அஞ்சப்பர் செட்டிநாடு</span><p>Chettinad cooking since 1964. Restaurant food in the GTA, pantry shipped across Canada.</p></div>
      <div><h2>Shop</h2><ul><li><a href="#shop">Masalas</a></li><li><a href="#shop">Pickles</a></li><li><a href="#shop">Sweets and snacks</a></li><li><a href="#shop">Gift boxes</a></li></ul></div>
      <div><h2>Restaurant</h2><ul><li><a href="#dishes">Order food</a></li><li><a href="#feasts">Family feasts</a></li><li><a href="#visit">Book a table</a></li><li><a href="#catering">Catering</a></li></ul></div>
      <div><h2>Branches</h2><ul><li>Scarborough, 3090 Eglinton Ave E</li><li>Mississauga, 4310 Sherwood Towne Blvd</li><li>Brampton, 1 Bartley Bull Pkwy</li></ul></div>
      <div class="newsbox"><h2>Festival offers by email</h2><form class="news" data-concept="Thanks. In the live site you would now be on the list."><label class="sr" for="news-{slug}">Email address</label><input id="news-{slug}" type="email" autocomplete="email" placeholder="you@example.com" required><button class="btn-sm" type="submit">Join</button></form><p class="form-done" role="status" hidden></p><ul style="margin-top:14px"><li>Shipping: 2 to 5 business days</li><li>Pickup and delivery from 11:30 am</li></ul></div>
    </div>
    <div class="legal">
      <p>Design concept by Mi Media Labs for Anjappar Chettinad Canada, not the live site. Products, prices, hours and photos are samples. Prices in CAD plus 13% HST.</p>
      <details class="credits"><summary>Photo credits</summary><p>{{CREDITS}}</p></details>
    </div>
  </div>
</footer>

<script src="../shared/data.js"></script>
<script src="../shared/cart.js"></script>
<script src="../shared/shop.js"></script>
<script>
document.documentElement.classList.add('js');
AJHome.init({{ key: 'aj-{slug}', imgBase: '../img/' }});
(function () {{
  /* all dishes + veg only */
  const grid = document.getElementById('dishes-grid'), all = document.querySelector('[data-all-dishes]'), veg = document.querySelector('[data-veg-only]');
  function applyVeg() {{ grid.querySelectorAll('.card').forEach((c) => {{ c.hidden = veg.checked && c.dataset.veg !== 'true'; }}); }}
  all.addEventListener('click', () => {{ grid.innerHTML = AJ.dishes.map((d) => AJHome.card(d, {{ cls: 'dish', desc: false }})).join(''); all.parentElement.hidden = true; applyVeg(); }});
  veg.addEventListener('change', applyVeg);
  /* mini cart (shown as a sticky column in the market design) */
  const mc = document.querySelector('.mc-body');
  function drawMini(e) {{
    const items = (e && e.detail ? e.detail.items : AJCart.state.items), t = AJCart.totals();
    mc.innerHTML = items.length ? `<ul class="mc-list">${{items.map((i) => {{ const d = AJ.byId(i.id); return `<li><span>${{i.qty}} × ${{d.name}}</span><span>${{AJ.money(d.price * i.qty)}}</span></li>`; }}).join('')}}</ul>
      <p class="mc-total"><span>Subtotal</span><span>${{AJ.money(t.sub)}}</span></p><button type="button" class="btn" data-cart-open>Review and checkout</button>`
      : `<p class="mc-empty">Your cart is empty. Add a dish for tonight or a masala for your kitchen.</p>`;
    const left = Math.max(0, 75 - t.shopSub), st = AJ.status();
    mc.insertAdjacentHTML('beforeend', `<p class="mc-ship">${{t.shopSub === 0 ? 'Pantry orders over $75 ship free across Canada.' : left ? `Add ${{AJ.money(left)}} more from the pantry for free shipping.` : 'Your pantry order ships free.'}}
      <span class="mc-meter" aria-hidden="true"><i style="transform:scaleX(${{Math.min(1, t.shopSub / 75)}})"></i></span></p>
      <p class="mc-status"><b>Restaurant</b><span>${{st.text}}. Pickup in about 25 minutes from Scarborough, Mississauga or Brampton.</span></p>`);
  }}
  document.addEventListener('aj:cart', drawMini); drawMini();
}})();
</script>
</body>
</html>
"""


USED = ["chettinad-mansion-colors", "a-banana-leaf-with-tamil-bites-murukku", "athirasam-of-salem", "south-indian-traditional-sweets-called-seedai-in",
        "mango-pickle-in-plate-4", "mango-pickle-home-made-style", "idli-podi", "sambar-powder", "garam-masala-new-2008",
        "garam-masala-used-for-making-biryani-and", "masala-dabba-stainless-steel", "paal-payasam"]


def credits() -> str:
    import html, json
    data = {Path(c["file"]).stem: c for c in json.loads((ROOT / "assets" / "credits.json").read_text(encoding="utf-8"))}
    parts = []
    for k in USED:
        c = data[k]
        parts.append(f'<a href="{html.escape(c["page"])}">“{html.escape(c["title"][:60])}”</a> by {html.escape(c["creator"] or "unknown")}, {html.escape(c["license"])}')
    return "Found photos, used as samples until the client's own: " + "; ".join(parts) + ". Dish photos without a credit are generated samples."


def main() -> None:
    for slug, t in THEMES.items():
        out = ROOT / slug / "index.html"
        out.write_text(page(slug, t).replace("{CREDITS}", credits()), encoding="utf-8")
        print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
