/* Anjappar Canada concept: shared cart + order drawer. Each theme styles it through its own CSS tokens. */
window.AJCart = (function () {
  const HST = 0.13, DELIVERY_FEE = 4.99;
  let key = 'aj-cart', state, dlg, imgBase = '../img/';

  function load() {
    try { state = JSON.parse(localStorage.getItem(key)) || null; } catch (e) { state = null; }
    if (!state || !Array.isArray(state.items)) state = { items: [], branch: 'scarborough', mode: 'pickup', slot: '' };
    state.items = state.items.filter((i) => AJ.byId(i.id));
  }
  function save() { try { localStorage.setItem(key, JSON.stringify(state)); } catch (e) {} emit(); }
  function count() { return state.items.reduce((a, i) => a + i.qty, 0); }
  function totals() {
    const sub = state.items.reduce((a, i) => a + AJ.byId(i.id).price * i.qty, 0);
    const food = state.items.some((i) => AJ.byId(i.id).kind !== 'shop');
    const shopSub = state.items.reduce((a, i) => a + (AJ.byId(i.id).kind === 'shop' ? AJ.byId(i.id).price * i.qty : 0), 0);
    const fee = food && state.mode === 'delivery' && sub > 0 ? DELIVERY_FEE : 0;
    const ship = shopSub > 0 && shopSub < 75 ? 9.99 : 0;
    const off = AJ.takeout && sub >= AJ.takeout.min ? sub * AJ.takeout.rate : 0;
    const tax = (sub - off + fee + ship) * HST;
    return { sub, off, fee, ship, shopSub, food, tax, total: sub - off + fee + ship + tax };
  }
  function emit() {
    document.querySelectorAll('[data-cart-count]').forEach((el) => { el.textContent = count(); });
    document.dispatchEvent(new CustomEvent('aj:cart', { detail: { items: state.items.slice(), count: count(), totals: totals() } }));
    if (dlg && dlg.open) render();
  }
  function add(id, qty) {
    const it = state.items.find((i) => i.id === id);
    if (it) it.qty += qty || 1; else state.items.push({ id, qty: qty || 1 });
    save(); announce(AJ.byId(id).name + ' added. ' + count() + ' in your order.');
  }
  function setQty(id, qty) {
    const it = state.items.find((i) => i.id === id); if (!it) return;
    it.qty = qty; if (it.qty <= 0) state.items = state.items.filter((i) => i.id !== id);
    save();
  }
  let live;
  function announce(msg) { if (live) { live.textContent = ''; setTimeout(() => { live.textContent = msg; }, 30); } }

  function render() {
    const t = totals(), b = AJ.branches.find((x) => x.id === state.branch) || AJ.branches[0];
    const slots = AJ.slots();
    const items = state.items.map((i) => {
      const d = AJ.byId(i.id);
      return `<li class="aj-line${d.img ? '' : ' no-img'}">
        ${d.img ? `<img src="${imgBase}${d.img}.jpg" alt="" width="64" height="64" loading="lazy">` : ''}
        <div class="aj-line-main"><span class="aj-line-name">${d.name}${d.size ? ' · ' + d.size : ''}</span><span class="aj-line-price">${AJ.money(d.price * i.qty)}</span>
          <div class="aj-qty" role="group" aria-label="Quantity of ${d.name}">
            <button type="button" data-q="${i.id}" data-d="-1" aria-label="One less ${d.name}">−</button>
            <span aria-live="polite">${i.qty}</span>
            <button type="button" data-q="${i.id}" data-d="1" aria-label="One more ${d.name}">+</button>
          </div></div></li>`;
    }).join('');
    dlg.querySelector('.aj-cart-body').innerHTML = state.items.length ? `
      <ul class="aj-lines">${items}</ul>
      ${t.food ? `<div class="aj-form">
        <label>Branch<select data-f="branch">${AJ.branches.map((x) => `<option value="${x.id}"${x.id === state.branch ? ' selected' : ''}>${x.name}, ${x.street}</option>`).join('')}</select></label>
        ${AJ.takeout ? '' : `<fieldset class="aj-mode"><legend>How you get it</legend>
          <label><input type="radio" name="aj-mode" value="pickup"${state.mode === 'pickup' ? ' checked' : ''}> Pickup at ${b.name}</label>
          <label><input type="radio" name="aj-mode" value="delivery"${state.mode === 'delivery' ? ' checked' : ''}> Delivery, within 8 km</label>
        </fieldset>`}
        <label>${state.mode === 'pickup' ? 'Pickup time' : 'Delivery time'}<select data-f="slot">${slots.map((s) => `<option value="${s.v}"${s.v === state.slot ? ' selected' : ''}>${s.t}</option>`).join('')}</select></label>
      </div>` : ''}
      ${t.shopSub ? `<p class="aj-ship-note">Shop items ship across Canada in 2 to 5 business days${t.ship ? ', free over $75' : ', free shipping on this order'}.</p>` : ''}
      <dl class="aj-totals">
        <div><dt>Subtotal</dt><dd>${AJ.money(t.sub)}</dd></div>
        ${t.off ? `<div><dt>Takeout offer, 20% off</dt><dd>−${AJ.money(t.off)}</dd></div>` : ''}
        ${t.fee ? `<div><dt>Delivery</dt><dd>${AJ.money(t.fee)}</dd></div>` : ''}
        ${t.shopSub ? `<div><dt>Shipping</dt><dd>${t.ship ? AJ.money(t.ship) : 'Free'}</dd></div>` : ''}
        <div><dt>HST 13%</dt><dd>${AJ.money(t.tax)}</dd></div>
        <div class="aj-total"><dt>Total</dt><dd>${AJ.money(t.total)} CAD</dd></div>
      </dl>
      ${AJ.takeout ? `<p class="aj-ship-note">${t.off ? '' : `Add ${AJ.money(AJ.takeout.min - t.sub)} more for 20% off takeout. `}For delivery, find us on DoorDash, Uber Eats and SkipTheDishes.</p>` : ''}
      <button type="button" class="aj-pay">How checkout would work</button>
      <p class="aj-pay-note" hidden>This is a design concept. Checkout is not connected, so no payment or order is submitted. Your selections remain in this browser.</p>`
      : `<p class="aj-empty">Nothing on your leaf yet. Pick a dish from the menu and it lands here.</p>`;
  }

  function build() {
    dlg = document.createElement('dialog');
    dlg.className = 'aj-cart';
    dlg.setAttribute('aria-labelledby', 'aj-cart-title');
    dlg.innerHTML = `<div class="aj-cart-head"><h2 id="aj-cart-title">Your order</h2>
      <button type="button" class="aj-close" aria-label="Close your order">Close</button></div>
      <div class="aj-cart-body"></div>`;
    document.body.appendChild(dlg);
    live = document.createElement('p');
    live.className = 'aj-sr'; live.setAttribute('aria-live', 'polite');
    document.body.appendChild(live);
    dlg.addEventListener('click', (e) => {
      if (e.target === dlg) return close();
      const q = e.target.closest('[data-q]');
      if (q) { const it = state.items.find((i) => i.id === q.dataset.q); setQty(q.dataset.q, it.qty + Number(q.dataset.d)); return; }
      if (e.target.closest('.aj-close')) return close();
      if (e.target.closest('.aj-pay')) { dlg.querySelector('.aj-pay-note').hidden = false; }
    });
    dlg.addEventListener('change', (e) => {
      if (e.target.dataset.f === 'branch') state.branch = e.target.value;
      if (e.target.dataset.f === 'slot') state.slot = e.target.value;
      if (e.target.name === 'aj-mode') state.mode = e.target.value;
      save();
    });
  }
  function open() { render(); dlg.showModal(); document.documentElement.classList.add('aj-locked'); }
  function close() { dlg.classList.add('aj-closing'); setTimeout(() => { dlg.close(); dlg.classList.remove('aj-closing'); document.documentElement.classList.remove('aj-locked'); }, 220); }

  function init(opts) {
    key = (opts && opts.key) || key; imgBase = (opts && opts.imgBase) || imgBase;
    load(); build();
    document.addEventListener('click', (e) => {
      const a = e.target.closest('[data-add]');
      if (a) {
        e.preventDefault(); add(a.dataset.add, 1);
        const old = a.dataset.label || a.textContent; a.dataset.label = old;
        a.textContent = 'Added'; a.classList.add('is-added');
        clearTimeout(a._t); a._t = setTimeout(() => { a.textContent = old; a.classList.remove('is-added'); }, 1200);
      }
      if (e.target.closest('[data-cart-open]')) { e.preventDefault(); open(); }
    });
    dlg.addEventListener('close', () => document.documentElement.classList.remove('aj-locked'));
    emit();
  }
  function qtyOf(id) { const it = state.items.find((i) => i.id === id); return it ? it.qty : 0; }
  return { init, add, open, count, totals, setQty, qtyOf, get state() { return state; } };
})();
