"""Build options 7 to 9 (feast, split, plate). Run from the project root: python tools/build_round4.py
Each page has its own layout here and its own look in <folder>/theme.css. Photos, type and solid colour only."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OPTIONS = [("ivory", "4"), ("teak", "5"), ("market", "6"), ("feast", "7"), ("split", "8"), ("plate", "9")]
ABOUT = "Anjappar opened in Chennai in 1964, serving the food of Chettinad, the region around Karaikudi in Tamil Nadu. There are now more than 50 Anjappar restaurants around the world, three of them in the Greater Toronto Area."

FORM = '''<form class="cform" data-concept="Thank you. In the live site this goes to the branch you picked.">
      <h3>Ask about catering</h3>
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
    </form>'''
CATER = f'''<section class="cater" id="catering" aria-labelledby="cater-h">
    <div class="cater-list">
      <h2 id="cater-h">Catering</h2>
      <p>Small, medium and large trays, and thali meals for 20, 25 or 30 people.</p>
      <div class="tabs" id="tray-tabs" role="group" aria-label="Catering sections"></div>
      <table class="trays" id="trays"></table>
    </div>
    {FORM}
  </section>'''
BRANCHES = '''<section class="branches" id="visit" aria-label="Branches">
    <div class="branch-grid" id="branch-grid"></div>
  </section>'''
LEGAL = '''<footer class="legal"><p>Open every day. Delivery is through DoorDash, Uber Eats and SkipTheDishes. <a href="mailto:info@anjapparcanada.ca">info@anjapparcanada.ca</a> · <a href="https://www.instagram.com/anjapparcan">Instagram</a> · <a href="https://www.facebook.com/AnjapparCan">Facebook</a></p>
  <p>Design concept by Mi Media Labs, not the live site. Menu and prices from anjapparcanada.ca, to be confirmed before launch. Most food photos are generated samples. Prices in CAD plus 13% HST. Payasam photo: <a href="https://commons.wikimedia.org/w/index.php?curid=40990418">“Paal payasam”</a> by Ross thres, CC BY-SA 4.0.{credit}</p></footer>'''
CREDIT = ' Painted house photo: “Chettinad mansion colors” by Kvenkat07, CC0, via Wikimedia Commons.'
LOGO = '<a href="#top" class="logo"><img src="../img/logo-red.png" alt="Anjappar South Indian Cuisine" width="400" height="110"></a>'
ORDER = '<button type="button" class="btn" data-cart-open>Order <span data-cart-count>0</span></button>'

# ---------------------------------------------------------------- 7. Feast Table
TABLE = [("mutton-chukka-biriyani-boneless", "Mutton Biriyani"), ("paper-dosa", "Paper Dosa"), ("pepper-chicken-fry-chicken-milagu-varuval", "Pepper Chicken Fry"), ("crab-roast-nandu-varuval", "Crab Roast"),
         ("prawn-fry-eral-varuval", "Prawn Fry"), ("chicken-65", "Chicken 65"), ("parotta", "Parotta"), ("idlies-3-pieces", "Idli, 3 pieces")]
# section, photo ('' = solid colour), size class
WALL = [("Biriyani", "biryani", "big"), ("Starters", "chicken65", "wide"), ("Chicken", "hero-chicken", "tall"), ("Egg", "close-egg", ""), ("Mutton", "mutton-sukka", "wide"), ("Uttappam", "", "c2"),
        ("Seafood", "prawn", "big"), ("Vegetarian", "sig-kathirikkai", ""), ("Soups", "", "c3"), ("Dosa", "close-dosa", "big"), ("Rice and noodles", "sig-prawn-noodles", ""), ("Idli and vadai", "table-idli", ""),
        ("Meals", "meals", "big"), ("Kothu parotta", "kothu", "wide"), ("Breads", "close-parotta", "tall"), ("Desserts", "payasam", ""), ("Kids", "", "c2"), ("Drinks", "coffee", ""), ("Bar", "", "c1 last")]


def feast() -> tuple[str, str]:
    tiles = "".join(f'<button type="button" class="seat s{i}" data-id="{d}" data-name="{n}"><span class="tag"></span></button>' for i, (d, n) in enumerate(TABLE))
    wall = "".join(f'<button type="button" class="tile {c}" data-open="{n}">' + (f'<img src="../img/{p}.jpg" alt="" loading="lazy">' if p else "") + f'<span class="t-name">{n}</span></button>' for n, p, c in WALL)
    body = f'''<header class="head" id="top">
  {LOGO}
  <nav aria-label="Main"><a href="#menu">Menu</a><a href="#catering">Catering</a><a href="#visit">Branches</a></nav>
  {ORDER}
</header>
<main>
  <section class="intro"><h1>Chettinad food since 1964</h1><p>Tap any dish on the table to add it to your order. <b data-status></b>.</p></section>
  <section class="table" aria-label="Dishes on the table">{tiles}</section>
  <section class="offers" aria-label="Offers">
    <a href="#menu"><b>20% off takeout</b><span>On your whole bill when the order is $50 or more before tax.</span></a>
    <button type="button" data-open="Biriyani"><b>Buy 3 biriyanis, 4th free</b><span>Dine-in only. The lowest priced one is free.</span></button>
    <button type="button" data-open="Meals"><b>Buy 3 thalis, 4th free</b><span>Dine-in only. The lowest priced one is free.</span></button>
  </section>
  <section id="menu" aria-labelledby="menu-h"><h2 id="menu-h" class="wall-h">The menu</h2><div class="wall">{wall}</div></section>
  {CATER}
  <section class="about" id="about"><img src="../assets/chettinad-mansion-colors.jpg" alt="A painted Chettinad house" loading="lazy"><div><h2>From Chennai to Toronto</h2><p>{ABOUT}</p></div></section>
  {BRANCHES}
</main>
{LEGAL.format(credit=CREDIT)}
<dialog class="sheet" aria-labelledby="sheet-h"><div class="sheet-pic"><img alt=""></div><div class="sheet-body"><div class="sheet-top"><h2 id="sheet-h"></h2><button type="button" class="btn" data-close>Close</button></div><ul class="sheet-list"></ul></div></dialog>'''
    js = '''
  function labels() { document.querySelectorAll('.seat').forEach((b) => { const d = AJ.byId(b.dataset.id), q = AJCart.qtyOf(d.id);
    b.classList.toggle('on', q > 0); b.setAttribute('aria-label', `Add ${b.dataset.name}, ${AJ.money(d.price)}${q ? `, ${q} in your order` : ''}`);
    b.firstElementChild.innerHTML = `${b.dataset.name} <b>${q ? q + ' added' : AJ.money(d.price)}</b>`; }); }
  document.querySelectorAll('.seat').forEach((b) => b.addEventListener('click', () => AJCart.add(b.dataset.id, 1)));
  document.addEventListener('aj:cart', labels); labels();
  const sheet = document.querySelector('.sheet'), pic = sheet.querySelector('.sheet-pic');
  document.querySelectorAll('[data-open]').forEach((b) => b.addEventListener('click', () => {
    const c = b.dataset.open, im = document.querySelector(`.tile[data-open="${c}"] img`);
    sheet.querySelector('h2').textContent = c; sheet.querySelector('.sheet-list').innerHTML = AJHome.list(c);
    pic.hidden = !im; if (im) pic.firstElementChild.src = im.src;
    sheet.showModal(); sheet.querySelector('.sheet-body').scrollTop = 0; }));
  sheet.addEventListener('click', (e) => { if (e.target === sheet || e.target.closest('[data-close], a[href="#visit"]')) sheet.close(); });'''
    return body, js


# ---------------------------------------------------------------- 8. Side by Side
SPLIT = [("Biriyani", "biryani"), ("Starters", "chicken65"), ("Chicken", "hero-chicken"), ("Mutton", "mutton-sukka"), ("Seafood", "prawn"), ("Vegetarian", "sig-kathirikkai"), ("Egg", "close-egg"), ("Meals", "meals"),
         ("Dosa", "close-dosa"), ("Uttappam", "close-dosa"), ("Idli and vadai", "table-idli"), ("Kothu parotta", "kothu"), ("Breads", "close-parotta"), ("Rice and noodles", "sig-prawn-noodles"), ("Soups", "fish-curry"), ("Kids", "close-parotta"), ("Desserts", "payasam"), ("Drinks", "coffee"), ("Bar", "sig-garlic-chicken")]


def split() -> tuple[str, str]:
    pics = list(dict.fromkeys(p for _, p in SPLIT))
    imgs = "".join(f'<img src="../img/{p}.jpg" alt="" data-pic="{p}"' + (' class="on"' if i == 0 else "") + ">" for i, p in enumerate(pics))
    slug = lambda n: n.lower().replace(" ", "-")
    jump = "".join(f'<a href="#m-{slug(n)}">{n}</a>' for n, _ in SPLIT) + '<a href="#catering">Catering</a><a href="#visit">Branches</a>'
    secs = "".join(f'<section class="msec" id="m-{slug(n)}" data-pic-for="{p}" data-name="{n}"><h2>{n}</h2><ul data-list="{n}"></ul></section>' for n, p in SPLIT)
    body = f'''<div class="pane" aria-hidden="true">{imgs}<p class="pane-name">Biriyani</p></div>
<div class="side" id="top">
  <header class="head">{LOGO}
    <nav aria-label="Main"><a href="#catering">Catering</a><a href="#visit">Branches</a></nav>
    {ORDER}</header>
  <nav class="jump" aria-label="Menu sections">{jump}</nav>
  <main>
    <section class="intro"><h1>Chettinad food since 1964</h1><p>The whole menu is on this page. Add what you want and pick it up in Scarborough, Mississauga or Brampton. <b data-status></b>.</p>
      <div class="deals"><p><b>20% off takeout</b> Orders of $50 or more before tax.</p><p><b>Buy 3, 4th free</b> Biriyanis and thalis. Dine-in only.</p></div></section>
    {secs}
    <div data-pic-for="kothu" data-name="Catering">{CATER}</div>
    <div data-pic-for="meals" data-name="Branches"><section class="about"><h2>Since 1964</h2><p>{ABOUT}</p></section>
    {BRANCHES}</div>
  </main>
  {LEGAL.format(credit="")}
</div>'''
    js = '''
  document.querySelectorAll('[data-list]').forEach((u) => { u.innerHTML = AJHome.list(u.dataset.list); });
  const name = document.querySelector('.pane-name'), jump = document.querySelector('.jump'), secs = [...document.querySelectorAll('[data-pic-for]')];
  let now = '';
  function follow() {
    const line = innerWidth > 900 ? innerHeight * .45 : innerHeight * .6;
    const s = secs.filter((x) => x.getBoundingClientRect().top < line).pop() || secs[0];
    if (s.dataset.name === now) return; now = s.dataset.name;
    name.textContent = now;
    document.querySelectorAll('.pane img').forEach((i) => i.classList.toggle('on', i.dataset.pic === s.dataset.picFor));
    jump.querySelectorAll('a').forEach((a) => { const on = a.textContent === now; if (on) { a.setAttribute('aria-current', 'true'); jump.scrollTo({ left: a.offsetLeft - 24 }); } else a.removeAttribute('aria-current'); });
  }
  let tick = 0; addEventListener('scroll', () => { if (!tick) tick = requestAnimationFrame(() => { tick = 0; follow(); }); }, { passive: true });
  addEventListener('resize', follow); follow();'''
    return body, js


# ---------------------------------------------------------------- 9. Big Plate
PLATES = [("mutton-chukka-biriyani-boneless", "Mutton Biriyani", "plate-biriyani", "gold"), ("masala-dosa", "Masala Dosa", "plate-dosa", "leaf"), ("chicken-65", "Chicken 65", "plate-chicken65", "steel"),
          ("crab-roast-nandu-varuval", "Crab Roast", "plate-crab", "orange"), ("vegetarian-meal", "Veg Thali", "plate-thali", "coco"), ("parotta", "Parotta", "plate-parotta", "plum")]
BARS = [("Biriyani", "biryani"), ("Starters", "plate-chicken65"), ("Chicken", "hero-chicken"), ("Mutton", "mutton-sukka"), ("Seafood", "plate-crab"), ("Vegetarian", "sig-kathirikkai"), ("Meals", "plate-thali"), ("Dosa", "plate-dosa"), ("Uttappam", ""), ("Idli and vadai", "table-idli"),
        ("Kothu parotta", "kothu"), ("Breads", "plate-parotta"), ("Rice and noodles", "sig-prawn-noodles"), ("Egg", "close-egg"), ("Soups", ""), ("Kids", ""), ("Desserts", "payasam"), ("Drinks", "coffee"), ("Bar", "")]
COLS = ["gold", "leaf", "orange", "plum", "steel", "coco"]


def plate() -> tuple[str, str]:
    imgs = "".join(f'<img src="../img/{p}.jpg" alt="{n}" class="dish{" on" if i == 0 else ""}" width="900" height="900">' for i, (_, n, p, _c) in enumerate(PLATES))
    thumbs = "".join(f'<button type="button" data-plate="{i}" aria-pressed="{"true" if i == 0 else "false"}" aria-label="Show {n}"><img src="../img/{p}.jpg" alt="" width="120" height="120"></button>' for i, (_, n, p, _c) in enumerate(PLATES))
    bars = "".join(f'<details name="menu" class="bar {COLS[i % 6]}" id="b-{i}"{" open" if i == 0 else ""}><summary><span class="b-name">{n}</span>' + (f'<img class="b-pic" src="../img/{p}.jpg" alt="" width="400" height="400" loading="lazy">' if p else "") + f'<span class="b-count" data-count="{n}"></span></summary><ul data-list="{n}"></ul></details>' for i, (n, p) in enumerate(BARS))
    data = "[" + ",".join(f"['{d}','{n}','{c}']" for d, n, _p, c in PLATES) + "]"
    body = f'''<main id="top">
  <section class="hero gold">
    <header class="head">{LOGO}
      <nav aria-label="Main"><a href="#menu">Menu</a><a href="#catering">Catering</a><a href="#visit">Branches</a></nav>
      {ORDER}</header>
    <div class="say"><h1 class="kicker">Chettinad food since 1964</h1><h2 class="huge" aria-live="polite"></h2><p class="say-desc"></p><div class="say-buy"><span class="say-price"></span><span class="step-slot"></span></div></div>
    <div class="plates">{imgs}</div>
    <div class="thumbs" role="group" aria-label="Pick a dish">{thumbs}</div>
  </section>
  <section class="offers" aria-label="Offers">
    <a class="plum" href="#menu"><b>20% off</b><span>Takeout orders of $50 or more before tax, on the whole bill.</span></a>
    <a class="leaf" href="#b-0" data-bar="0"><b>4th biriyani free</b><span>When you buy 3. Dine-in only, the lowest priced one is free.</span></a>
    <a class="orange" href="#b-6" data-bar="6"><b>4th thali free</b><span>When you buy 3. Dine-in only, the lowest priced one is free.</span></a>
  </section>
  <section id="menu" aria-label="Menu">{bars}</section>
  <div class="coco">{CATER}</div>
  <section class="about plum" id="about"><h2>Since 1964</h2><p>{ABOUT}</p></section>
  <div class="gold">{BRANCHES}</div>
</main>
<div class="coco">{LEGAL.format(credit="")}</div>'''
    js = '''
  const P = %s, hero = document.querySelector('.hero'), dishes = [...hero.querySelectorAll('.dish')], th = [...hero.querySelectorAll('[data-plate]')];
  let cur = -1;
  function show(i) {
    i = (i + P.length) %% P.length; if (i === cur) return; const [id, name, col] = P[i], d = AJ.byId(id);
    dishes.forEach((el, k) => { el.classList.toggle('on', k === i); el.classList.toggle('past', k < i); });
    th.forEach((b, k) => b.setAttribute('aria-pressed', k === i));
    hero.className = 'hero ' + col; cur = i;
    hero.querySelector('.huge').textContent = name; hero.querySelector('.say-desc').textContent = d.desc; hero.querySelector('.say-price').textContent = AJ.money(d.price);
    const s = hero.querySelector('.step-slot'); s.dataset.slot = id; s.innerHTML = AJHome.stepper(d);
  }
  th.forEach((b, k) => b.addEventListener('click', () => show(k)));
  hero.addEventListener('keydown', (e) => { if (e.key === 'ArrowRight') show(cur + 1); if (e.key === 'ArrowLeft') show(cur - 1); });
  let x0 = null; const pl = hero.querySelector('.plates');
  pl.addEventListener('pointerdown', (e) => { x0 = e.clientX; });
  addEventListener('pointerup', (e) => { if (x0 === null) return; const dx = e.clientX - x0; x0 = null; if (Math.abs(dx) > 40) show(cur + (dx < 0 ? 1 : -1)); });
  addEventListener('pointercancel', () => { x0 = null; });
  pl.addEventListener('dragstart', (e) => e.preventDefault());
  show(0);
  document.querySelectorAll('[data-list]').forEach((u) => { u.innerHTML = AJHome.list(u.dataset.list); });
  document.querySelectorAll('[data-count]').forEach((c) => { const k = c.dataset.count; c.textContent = AJ.menu.filter((d) => d.cat === k).length + (['Drinks', 'Bar'].includes(k) ? ' drinks' : ' dishes'); });
  document.querySelectorAll('[data-bar]').forEach((a) => a.addEventListener('click', () => { document.getElementById('b-' + a.dataset.bar).open = true; }));''' % data
    return body, js


PAGES = {
    "feast": ("7", "Feast Table", "family=Arima:wght@500;700&family=Hind+Madurai:wght@400;600;700", feast),
    "split": ("8", "Side by Side", "family=Anek+Tamil:wdth,wght@75..100,400..800", split),
    "plate": ("9", "Big Plate", "family=Baloo+Thambi+2:wght@500;600;800&family=Mukta:wght@400;600;700", plate),
}


def main() -> None:
    for slug, (n, name, fonts, fn) in PAGES.items():
        body, js = fn()
        css = (ROOT / slug / "theme.css").read_text(encoding="utf-8")
        nav = "".join(f'<a href="../{s}/"' + (' aria-current="page"' if s == slug else "") + f">{label}</a>" for s, label in OPTIONS)
        html = f'''<!DOCTYPE html>
<html lang="en-CA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Anjappar Canada · Option {n}, {name} (design concept)</title>
<meta name="description" content="Design concept for Anjappar Canada: Chettinad restaurant menu, takeout and catering in Scarborough, Mississauga and Brampton.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?{fonts}&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../shared/concept.css">
<link rel="stylesheet" href="../shared/base.css">
<link rel="stylesheet" href="../shared/cart.css">
<style>
{css}</style>
</head>
<body class="t-{slug}">
<div class="concept-bar"><span>Design concept {n}. Menu, prices and hours are from your current website.</span><nav aria-label="Concept options"><a href="../">All options</a>{nav}</nav></div>
{body}
<script src="../shared/data.js"></script>
<script src="../shared/menu.js"></script>
<script src="../shared/cart.js"></script>
<script src="../shared/shop.js"></script>
<script>
AJHome.init({{ key: 'aj3-{slug}', imgBase: '../img/' }});
(function () {{{js}
}})();
</script>
</body>
</html>
'''
        (ROOT / slug / "index.html").write_text(html, encoding="utf-8")
        print("wrote", slug)


if __name__ == "__main__":
    main()
