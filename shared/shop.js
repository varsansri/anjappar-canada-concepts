/* Round 3: restaurant only. Uses the client's real menus (shared/menu.js) and renders the homepages. */
(function () {
  /* signature dishes, from the client's Signature page; id points at the dining menu so the price is always the same */
  const sig = [
    ['mutton-chukka-biriyani-boneless', 'Mutton Biriyani', 'மட்டன் பிரியாணி', 'biryani'],
    ['pepper-chicken-fry-chicken-milagu-varuval', 'Pepper Chicken Fry', 'மிளகு கோழி வறுவல்', 'sig-pepper-chicken'],
    ['prawn-fry-eral-varuval', 'Prawn Fry', 'இறால் வறுவல்', 'sig-prawn-fry'],
    ['crab-roast-nandu-varuval', 'Crab Roast', 'நண்டு வறுவல்', 'sig-crab'],
    ['garlic-chicken', 'Garlic Chicken', 'பூண்டு சிக்கன்', 'sig-garlic-chicken'],
    ['king-fish-curry-vanjaram-kuzhambu', 'King Fish Curry', 'வஞ்சிரம் மீன் குழம்பு', 'sig-king-fish'],
    ['ennai-kathirikkai-kuzhambu', 'Ennai Kathirikkai Kuzhambu', 'எண்ணெய் கத்தரிக்காய் குழம்பு', 'sig-kathirikkai'],
    ['prawn-noodles', 'Prawn Noodles', 'இறால் நூடுல்ஸ்', 'sig-prawn-noodles']
  ];
  AJ.menu.length = 0;
  AJ.menu.push(...AJ_DINING.map((d) => ({ ...d, kind: 'dish', img: null })));
  AJ.signature = sig.map(([id, name, ta, img]) => { const d = AJ.byId(id); d.img = img; return { ...d, short: name, ta }; });
  AJ.byId('ennai-kathirikkai-kuzhambu').desc = AJ.signature[6].desc = 'Indian eggplant sauteed and cooked with South Indian spices';
  AJ.catNames = ['Biriyani', 'Starters', 'Chicken', 'Mutton', 'Seafood', 'Vegetarian', 'Egg', 'Meals', 'Dosa', 'Uttappam', 'Idli and vadai', 'Kothu parotta', 'Breads', 'Rice and noodles', 'Soups', 'Kids', 'Desserts', 'Drinks', 'Bar'];
  AJ.cats = [['Biriyani', 'biryani'], ['Chicken', 'hero-chicken'], ['Mutton', 'mutton-sukka'], ['Seafood', 'prawn'], ['Vegetarian', 'sig-kathirikkai'], ['Meals', 'meals']]
    .map(([name, img]) => ({ name, img, note: AJ.menu.filter((d) => d.cat === name).length + ' on the menu' }));
  const phones = { scarborough: '416-265-2695', mississauga: '905-272-2232', brampton: '905-450-7575' };
  const near = { scarborough: 'Eglinton and Markham', mississauga: 'Hurontario and Rathburn', brampton: 'Steeles and Highway 10' };
  AJ.branches.forEach((b) => { b.phone = phones[b.id]; b.near = near[b.id]; });
  /* the client's takeout offer; delivery is through their partners, so the cart is pickup only */
  AJ.takeout = { min: 50, rate: 0.2 };
})();

window.AJHome = (function () {
  let img = '../img/';
  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const vegMark = (d) => d.veg === null ? '' : `<span class="vm ${d.veg ? 'veg' : 'nonveg'}" role="img" aria-label="${d.veg ? 'Vegetarian' : 'Non-vegetarian'}"></span>`;
  const price = (d) => d.price === null ? '<span class="price ask">Special</span>' : `<span class="price">${AJ.money(d.price)}</span>`;
  function stepper(d) {
    if (d.cat === 'Bar') return '';
    if (d.price === null) return '<a class="lnk" href="#visit">Call for price</a>';
    const q = AJCart.qtyOf(d.id);
    return q ? `<div class="stepper" role="group" aria-label="Quantity of ${esc(d.name)}">
        <button type="button" data-step="${d.id}" data-d="-1" aria-label="One less ${esc(d.name)}">−</button><output>${q}</output>
        <button type="button" data-step="${d.id}" data-d="1" aria-label="One more ${esc(d.name)}">+</button></div>`
      : `<button type="button" class="add" data-step="${d.id}" data-d="1" aria-label="Add ${esc(d.name)}, ${AJ.money(d.price)}">Add</button>`;
  }
  const slot = (d) => `<span class="step-slot" data-slot="${d.id}">${stepper(d)}</span>`;
  function card(d) {
    return `<article class="card dish">
      <div class="card-media"><img src="${img}${d.img}.jpg" alt="${esc(d.short)}" width="600" height="600" loading="lazy" decoding="async"></div>
      <div class="card-body">
        <h3 class="card-name">${esc(d.short)}</h3>
        <p class="card-ta ta" lang="ta">${d.ta}</p>
        <p class="card-desc">${vegMark(d)} ${esc(d.desc)}</p>
        <div class="card-foot">${price(d)}${slot(d)}</div>
      </div></article>`;
  }
  const row = (d) => `<li class="row">
      <div class="row-main"><h4>${vegMark(d)}<span>${esc(d.name)}</span></h4>${d.desc ? `<p>${esc(d.desc)}</p>` : ''}</div>
      ${price(d)}${slot(d)}</li>`;
  function refreshSteppers() {
    document.querySelectorAll('[data-slot]').forEach((s) => { const h = stepper(AJ.byId(s.dataset.slot)); if (s.innerHTML !== h) s.innerHTML = h; });
  }
  function fill(sel, html) { const el = document.querySelector(sel); if (el) el.innerHTML = html; }

  function branches() {
    const st = AJ.status();
    return AJ.branches.map((b) => `<article class="branch">
      <h3>${b.name}</h3>
      <p class="addr">${b.street}<br>${b.city}<br><span class="near">${b.near}</span></p>
      <p class="now ${st.open ? 'open' : ''}">${st.text}</p>
      <dl class="hrs">${AJ.hoursRows.map(([d, h]) => `<div><dt>${d}</dt><dd>${h}</dd></div>`).join('')}</dl>
      <div class="branch-acts"><a class="btn-sm" href="tel:+1${b.phone.replace(/-/g, '')}">Call ${b.phone}</a><a class="lnk" href="${b.map}" target="_blank" rel="noopener">Directions</a></div>
    </article>`).join('');
  }

  /* full menu: one category at a time, or every match while searching */
  let cat = 'Biriyani', query = '', vegOnly = false;
  function drawMenu() {
    const q = query.trim().toLowerCase();
    let list = AJ.menu.filter((d) => (q ? (d.name + ' ' + d.cat + ' ' + d.desc).toLowerCase().includes(q.replace(/biryani/g, 'biriyani')) : d.cat === cat));
    if (vegOnly) list = list.filter((d) => d.veg !== false);
    const none = q ? `Nothing on the menu matches “${esc(query.trim())}”.` : `No vegetarian dishes under ${cat}. Try Vegetarian, Dosa or Starters.`;
    fill('#menu-list', list.length ? list.map(row).join('') : `<li class="row-none">${none}</li>`);
    fill('#menu-title', q ? `${list.length} result${list.length === 1 ? '' : 's'} for “${esc(query.trim())}”` : cat);
    document.querySelectorAll('[data-filter]').forEach((b) => b.setAttribute('aria-pressed', !q && b.dataset.filter === cat));
    const note = document.querySelector('[data-search-note]');
    if (note) note.innerHTML = q ? `${list.length} result${list.length === 1 ? '' : 's'} for “${esc(query.trim())}”. <a href="#menu">See them in the menu</a>` : '';
  }
  function setCat(c) { cat = c; query = ''; document.querySelectorAll('[data-search]').forEach((i) => { i.value = ''; }); drawMenu(); }

  function catering() {
    const tabs = document.querySelector('#tray-tabs'); if (!tabs) return;
    tabs.innerHTML = AJ_CATERING.map((c, i) => `<button type="button" data-tray="${i}" aria-pressed="${i === 1}">${c.name}</button>`).join('');
    const draw = (i) => { const c = AJ_CATERING[i];
      fill('#trays', `<thead><tr><th scope="col">${c.name}</th>${c.sizes.map((s) => `<th scope="col">${s}</th>`).join('')}</tr></thead><tbody>${c.rows.map((r) => `<tr><th scope="row">${esc(r[0])}</th>${r.slice(1).map((p) => `<td>$${p}</td>`).join('')}</tr>`).join('')}</tbody>`); };
    tabs.addEventListener('click', (e) => { const b = e.target.closest('[data-tray]'); if (!b) return;
      tabs.querySelectorAll('button').forEach((x) => x.setAttribute('aria-pressed', x === b)); draw(+b.dataset.tray); });
    draw(1);
  }

  function slider(root) {
    const slides = [...root.querySelectorAll('.slide')], dots = root.querySelector('.dots');
    let i = 0, t;
    const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
    dots.innerHTML = slides.map((s, k) => `<button type="button" aria-label="Show slide ${k + 1}: ${esc(s.dataset.title || '')}"></button>`).join('');
    function go(n) {
      i = (n + slides.length) % slides.length;
      slides.forEach((s, k) => { s.classList.toggle('on', k === i); s.setAttribute('aria-hidden', k !== i); s.inert = k !== i; });
      [...dots.children].forEach((b, k) => b.setAttribute('aria-current', k === i));
    }
    function auto() { clearInterval(t); if (!reduce) t = setInterval(() => go(i + 1), 6500); }
    root.addEventListener('click', (e) => {
      if (e.target.closest('[data-prev]')) { go(i - 1); auto(); }
      if (e.target.closest('[data-next]')) { go(i + 1); auto(); }
      const d = e.target.closest('.dots button'); if (d) { go([...dots.children].indexOf(d)); auto(); }
    });
    root.addEventListener('mouseenter', () => clearInterval(t)); root.addEventListener('mouseleave', auto);
    root.addEventListener('focusin', () => clearInterval(t));
    go(0); auto();
  }

  function init(opts) {
    img = opts.imgBase || img; cat = opts.start || cat;
    AJCart.init({ key: opts.key, imgBase: img });
    fill('#cats', AJ.cats.map((c) => `<a class="cat" href="#menu" data-cat-link="${esc(c.name)}"><span class="cat-media"><img src="${img}${c.img}.jpg" alt="" width="400" height="300" loading="lazy"></span><span class="cat-name">${c.name}</span><span class="cat-note">${c.note}</span></a>`).join(''));
    fill('#dishes-grid', AJ.signature.map(card).join('') + `<a class="card offer-tile" href="#menu"><h3>20% off takeout</h3><p>On your whole bill when the order is $50 or more before tax.</p><span class="offer-cta">See the full menu</span></a>`);
    fill('#menu-tabs', AJ.catNames.map((c) => `<button type="button" data-filter="${c}" aria-pressed="false">${c}</button>`).join(''));
    fill('#branch-grid', branches());
    drawMenu(); catering();
    document.addEventListener('click', (e) => {
      const s = e.target.closest('[data-step]');
      if (s) { const id = s.dataset.step, d = +s.dataset.d, q = AJCart.qtyOf(id); if (q === 0 && d > 0) AJCart.add(id, 1); else AJCart.setQty(id, q + d); }
      const f = e.target.closest('[data-filter]'); if (f) setCat(f.dataset.filter);
      const cl = e.target.closest('[data-cat-link]'); if (cl) setCat(cl.dataset.catLink);
    });
    document.querySelectorAll('[data-search]').forEach((inp) => {
      inp.addEventListener('input', () => { query = inp.value; document.querySelectorAll('[data-search]').forEach((o) => { if (o !== inp) o.value = inp.value; }); drawMenu(); });
      inp.addEventListener('keydown', (e) => { if (e.key === 'Enter') document.getElementById('menu').scrollIntoView(); });
    });
    const v = document.querySelector('[data-veg-only]'); if (v) v.addEventListener('change', () => { vegOnly = v.checked; drawMenu(); });
    document.addEventListener('aj:cart', refreshSteppers);
    document.querySelectorAll('[data-slider]').forEach(slider);
    document.querySelectorAll('form[data-concept]').forEach((f) => f.addEventListener('submit', (e) => {
      e.preventDefault(); const out = f.querySelector('.form-done'); out.hidden = false; out.textContent = f.dataset.concept;
    }));
    const st = AJ.status(); document.querySelectorAll('[data-status]').forEach((el) => { el.textContent = st.text; el.classList.toggle('open', st.open); });
  }
  const list = (c) => AJ.menu.filter((d) => d.cat === c).map(row).join('');
  return { init, row, list, stepper, slot, esc };
})();
