/* Round 2: shop products, feasts, better dish photos, and the shared homepage renderer.
   All products, sizes and prices are SAMPLES for the client to confirm. */
(function () {
  const remap = { 'chicken-65': 'chicken65', 'mutton-sukka': 'mutton-sukka', 'nandu-masala': 'crab', 'meen-kuzhambu': 'fish-curry',
    'kothu-parotta': 'kothu', 'paal-payasam': 'payasam' };
  AJ.menu.forEach((d) => { d.kind = d.kind || 'dish'; if (remap[d.id]) d.img = remap[d.id]; });

  const shop = [
    ['p-pepper-masala', 'Masalas', 'Pepper chicken masala', 'மிளகு கோழி மசாலா', '200 g', 8.99, 'The blend behind our pepper chicken: Tellicherry pepper, fennel and kalpasi, roasted and stone-ground.', true],
    ['p-biryani-masala', 'Masalas', 'Biryani masala', 'பிரியாணி மசாலா', '200 g', 8.99, 'Whole spices roasted for seeraga samba biryani. One pack makes four family pots.', true],
    ['p-sambar-powder', 'Masalas', 'Sambar powder', 'சாம்பார் பொடி', '500 g', 10.99, 'Coriander, red chilli, toor dal and fenugreek, ground coarse the Chettinad way.', false],
    ['p-idli-podi', 'Masalas', 'Idli podi with sesame', 'இட்லி பொடி', '250 g', 7.49, 'Roasted lentils, chilli and sesame. Mix with gingelly oil for idli and dosa.', true],
    ['p-kuzhambu-paste', 'Ready to cook', 'Chettinad kuzhambu paste', 'செட்டிநாடு குழம்பு', '300 g', 9.99, 'Add chicken or vegetables and water. Dinner for four in twenty-five minutes.', false],
    ['p-mango-pickle', 'Pickles', 'Cut mango pickle', 'மாங்காய் ஊறுகாய்', '300 g', 9.49, 'Raw mango pieces in sesame oil, chilli and mustard, aged in the jar for a month.', true],
    ['p-mango-thokku', 'Pickles', 'Mango thokku', 'மாங்காய் தொக்கு', '300 g', 8.49, 'Grated raw mango cooked down with chilli and mustard until it turns jammy.', false],
    ['p-athirasam', 'Sweets and snacks', 'Athirasam', 'அதிரசம்', '10 pieces', 12.99, 'The Chettinad festival sweet: rice flour and jaggery, fried soft at the centre.', true],
    ['p-murukku', 'Sweets and snacks', 'Kara murukku', 'கார முறுக்கு', '250 g', 6.99, 'Crisp rice and urad spirals with chilli and ajwain. Tea-time in a tin.', false],
    ['p-seepu-seedai', 'Sweets and snacks', 'Seepu seedai', 'சீப்பு சீடை', '200 g', 6.99, 'Comb-pressed rice rings, a Chettinad Deepavali snack, crunchy and light.', false],
    ['p-gift-box', 'Gift boxes', 'Chettinad spice box', 'அஞ்சறைப் பெட்டி', '7 masalas', 59.0, 'A steel anjarai petti filled with our seven everyday masalas. The gift every new kitchen needs.', true]
  ].map(([id, cat, name, ta, size, price, desc, best]) => ({ id, kind: 'shop', cat, name, ta, size, price, desc, best, img: id === 'p-kuzhambu-paste' ? 'spices' : id, spice: 0, veg: true }));

  const feasts = [
    { id: 'feast-4', kind: 'feast', cat: 'Family feasts', name: 'Chettinad family feast for 4', ta: 'குடும்ப விருந்து', size: 'Serves 4', price: 89.95, img: 'mutton-sukka', spice: 3, veg: false,
      desc: 'Pepper chicken, mutton biryani, chicken 65, four parottas with salna and paal payasam.' },
    { id: 'veg-feast-4', kind: 'feast', cat: 'Family feasts', name: 'Vegetarian feast for 4', ta: 'சைவ விருந்து', size: 'Serves 4', price: 69.95, img: 'meals', spice: 2, veg: true,
      desc: 'Banana leaf meals for four with poondu kuzhambu, gobi 65, two poriyal and payasam.' },
    { id: 'biryani-tray', kind: 'feast', cat: 'Family feasts', name: 'Biryani party tray', ta: 'பிரியாணி தட்டு', size: 'Serves 10', price: 129.95, img: 'biryani', spice: 3, veg: false,
      desc: 'Mutton biryani for ten with brinjal curry, raita and boiled eggs, packed hot.' }
  ];
  AJ.menu.push(...shop, ...feasts);
  AJ.shop = shop; AJ.feasts = feasts;
  AJ.dishes = AJ.menu.filter((d) => d.kind === 'dish');
  AJ.cats = [
    { name: 'Masalas', img: 'p-pepper-masala', note: '4 blends' },
    { name: 'Pickles', img: 'p-mango-pickle', note: 'Mango, thokku' },
    { name: 'Sweets and snacks', img: 'p-murukku', note: 'Athirasam, murukku' },
    { name: 'Ready to cook', img: 'spices', note: 'Kuzhambu paste' },
    { name: 'Gift boxes', img: 'p-gift-box', note: 'Spice box' },
    { name: 'Restaurant food', img: 'hero-chicken', note: 'Pickup or delivery', href: '#dishes' }
  ];
})();

window.AJHome = (function () {
  let img = '../img/';
  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const vegMark = (d) => `<span class="vm ${d.veg ? 'veg' : 'nonveg'}" role="img" aria-label="${d.veg ? 'Vegetarian' : 'Non-vegetarian'}"></span>`;
  const heat = (d) => d.spice ? `<span class="heat" role="img" aria-label="Spice ${d.spice} of 5">${'<i class="on"></i>'.repeat(d.spice)}${'<i></i>'.repeat(5 - d.spice)}</span>` : '';
  function stepper(d) {
    const q = AJCart.qtyOf(d.id);
    return q ? `<div class="stepper" role="group" aria-label="Quantity of ${esc(d.name)}">
        <button type="button" data-step="${d.id}" data-d="-1" aria-label="One less ${esc(d.name)}">−</button><output>${q}</output>
        <button type="button" data-step="${d.id}" data-d="1" aria-label="One more ${esc(d.name)}">+</button></div>`
      : `<button type="button" class="add" data-step="${d.id}" data-d="1" aria-label="Add ${esc(d.name)}, ${AJ.money(d.price)}">Add to cart</button>`;
  }
  function card(d, opts) {
    const o = opts || {};
    return `<article class="card ${o.cls || ''}" data-id="${d.id}" data-cat="${esc(d.cat)}" data-veg="${d.veg}" data-spice="${d.spice}" data-name="${esc((d.name + ' ' + d.ta + ' ' + d.cat).toLowerCase())}">
      <div class="card-media"><img src="${img}${d.img}.jpg" alt="${esc(d.name)}" width="672" height="378" loading="lazy" decoding="async">${d.best && o.badge !== false ? '<span class="flag">Bestseller</span>' : ''}</div>
      <div class="card-body">
        <h3 class="card-name">${esc(d.name)}</h3>
        <p class="card-ta ta" lang="ta">${d.ta}</p>
        <p class="card-meta">${vegMark(d)}<span>${d.size || (d.kind === 'dish' ? d.cat : '')}</span>${heat(d)}</p>
        ${o.desc === false ? '' : `<p class="card-desc">${esc(d.desc)}</p>`}
        <div class="card-foot"><span class="price">${AJ.money(d.price)}</span><span class="step-slot" data-slot="${d.id}">${stepper(d)}</span></div>
      </div></article>`;
  }
  function refreshSteppers() {
    document.querySelectorAll('[data-slot]').forEach((s) => { const d = AJ.byId(s.dataset.slot); const html = stepper(d); if (s.innerHTML !== html) s.innerHTML = html; });
  }
  function fill(sel, html) { const el = document.querySelector(sel); if (el) el.innerHTML = html; }

  function branches() {
    const st = AJ.status();
    return AJ.branches.map((b) => `<article class="branch">
      <h3>${b.name}</h3>
      <p class="addr">${b.street}<br>${b.city}</p>
      <p class="now ${st.open ? 'open' : ''}">${st.text}</p>
      <div class="branch-acts"><button type="button" class="btn-sm" data-order-branch="${b.id}">Order from ${b.name}</button><a class="lnk" href="${b.map}" target="_blank" rel="noopener">Directions</a></div>
    </article>`).join('');
  }

  function slider(root) {
    const slides = [...root.querySelectorAll('.slide')], dots = root.querySelector('.dots');
    let i = 0, t;
    const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (dots) dots.innerHTML = slides.map((s, k) => `<button type="button" aria-label="Show slide ${k + 1}: ${esc(s.dataset.title || '')}"></button>`).join('');
    function go(n) {
      i = (n + slides.length) % slides.length;
      slides.forEach((s, k) => { s.classList.toggle('on', k === i); s.setAttribute('aria-hidden', k !== i); s.inert = k !== i; });
      if (dots) [...dots.children].forEach((b, k) => b.setAttribute('aria-current', k === i));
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

  function forms() {
    document.querySelectorAll('form[data-concept]').forEach((f) => f.addEventListener('submit', (e) => {
      e.preventDefault();
      if (!f.reportValidity()) return;
      const out = f.querySelector('.form-done') || f.parentElement.querySelector('.form-done'); out.hidden = false;
      out.textContent = f.dataset.concept;
    }));
  }

  function search() {
    const inp = document.querySelector('[data-search]'); if (!inp) return;
    const note = document.querySelector('[data-search-note]');
    inp.addEventListener('input', () => {
      const q = inp.value.trim().toLowerCase(); let n = 0;
      document.querySelectorAll('.card[data-name]').forEach((c) => { const hit = !q || c.dataset.name.includes(q); c.hidden = !hit; if (hit && q) n++; });
      if (note) note.textContent = q ? (n ? `${n} match${n === 1 ? '' : 'es'} for “${inp.value.trim()}”` : `Nothing matches “${inp.value.trim()}”. Try biryani, masala or pickle.`) : '';
    });
  }

  function init(opts) {
    img = (opts && opts.imgBase) || img;
    AJCart.init({ key: opts.key, imgBase: img });
    fill('#cats', AJ.cats.map((c) => `<a class="cat" href="${c.href || '#shop'}" data-cat-link="${esc(c.name)}"><span class="cat-media"><img src="${img}${c.img}.jpg" alt="" width="400" height="300" loading="lazy"></span><span class="cat-name">${c.name}</span><span class="cat-note">${c.note}</span></a>`).join(''));
    fill('#best', AJ.shop.map((d) => card(d)).join('') + `<a class="card ship-tile" href="#shop" data-filter-go="Gift boxes">
      <svg viewBox="0 0 64 64" aria-hidden="true"><path d="M6 20h32v24H6zM38 28h10l8 9v7H38z" fill="none" stroke="currentColor" stroke-width="3" stroke-linejoin="round"/><circle cx="16" cy="46" r="5" fill="currentColor"/><circle cx="46" cy="46" r="5" fill="currentColor"/></svg>
      <div><h3>Free shipping over $75</h3><p>Packed in our kitchen and shipped anywhere in Canada in 2 to 5 business days. Under $75, shipping is $9.99.</p></div>
      <span class="ship-cta">Shop the spice box</span></a>`);
    fill('#dishes-grid', AJ.dishes.filter((d) => ['pepper-chicken', 'mutton-biryani', 'eral-masala', 'idiyappam', 'nandu-masala', 'chicken-65', 'kothu-parotta', 'veg-meals'].includes(d.id)).map((d) => card(d, { cls: 'dish', desc: false })).join(''));
    fill('#feasts-grid', AJ.feasts.map((d) => card(d, { cls: 'feast' })).join(''));
    fill('#branch-grid', branches());
    document.addEventListener('click', (e) => {
      const s = e.target.closest('[data-step]');
      if (s) { const id = s.dataset.step, d = +s.dataset.d, q = AJCart.qtyOf(id); if (q === 0 && d > 0) AJCart.add(id, 1); else AJCart.setQty(id, q + d); }
      const ob = e.target.closest('[data-order-branch]');
      if (ob) { AJCart.state.branch = ob.dataset.orderBranch; AJCart.setQty('__none__', 0); document.getElementById('dishes').scrollIntoView({ behavior: 'smooth' }); }
      const fg = e.target.closest('[data-filter-go]');
      if (fg) { const tab = document.querySelector(`[data-filter="${fg.dataset.filterGo}"]`); if (tab) tab.click(); }
      const cl = e.target.closest('[data-cat-link]');
      if (cl && cl.getAttribute('href') === '#shop') { const tab = document.querySelector(`[data-filter="${cl.dataset.catLink}"]`); if (tab) tab.click(); }
    });
    document.addEventListener('aj:cart', refreshSteppers);
    // shop tabs
    document.querySelectorAll('[data-filter]').forEach((b) => b.addEventListener('click', () => {
      document.querySelectorAll('[data-filter]').forEach((x) => x.setAttribute('aria-pressed', x === b));
      const f = b.dataset.filter;
      document.querySelectorAll('#best .card').forEach((c) => { c.hidden = f !== 'All' && c.dataset.cat !== f; });
    }));
    document.querySelectorAll('[data-slider]').forEach(slider);
    forms(); search();
    const st = AJ.status(); document.querySelectorAll('[data-status]').forEach((el) => { el.textContent = st.text; el.classList.toggle('open', st.open); });
  }
  return { init, card };
})();
