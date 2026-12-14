/* Anjappar Canada concept: shared sample data. Prices, hours and dish list are SAMPLES for the client to confirm. */
window.AJ = (function () {
  const branches = [
    { id: 'scarborough', name: 'Scarborough', street: '3090 Eglinton Ave E', city: 'Scarborough, ON M1J 2H1',
      map: 'https://www.google.com/maps/search/?api=1&query=Anjappar+Chettinad+3090+Eglinton+Ave+E+Scarborough' },
    { id: 'mississauga', name: 'Mississauga', street: '4310 Sherwood Towne Blvd, Unit 1', city: 'Mississauga, ON L4Z 4C4',
      map: 'https://www.google.com/maps/search/?api=1&query=Anjappar+Chettinad+4310+Sherwood+Towne+Blvd+Unit+1+Mississauga' },
    { id: 'brampton', name: 'Brampton', street: '1 Bartley Bull Pkwy, Unit 5', city: 'Brampton, ON L6W 3T7',
      map: 'https://www.google.com/maps/search/?api=1&query=Anjappar+Chettinad+1+Bartley+Bull+Pkwy+Brampton' }
  ];

  /* day 0 = Sunday. [open, close] in 24h decimal hours, Toronto time. Reconfirm before launch. */
  const hours = { 0: [10, 22], 1: [11.5, 22], 2: [11.5, 22], 3: [11.5, 22], 4: [11.5, 22], 5: [11.5, 23], 6: [10, 23] };
  const hoursRows = [['Monday to Thursday', '11:30 am – 10 pm'], ['Friday', '11:30 am – 11 pm'], ['Saturday', '10 am – 11 pm'], ['Sunday', '10 am – 10 pm']];

  const menu = [
    { id: 'pepper-chicken', cat: 'Chettinad classics', name: 'Chettinad pepper chicken', ta: 'மிளகு கோழி', price: 19.95, spice: 4, veg: false,
      img: 'hero-chicken', desc: 'Bone-in chicken roasted dry with black pepper, fennel and curry leaves until the masala clings.' },
    { id: 'mutton-biryani', cat: 'Biryani', name: 'Mutton biryani', ta: 'மட்டன் பிரியாணி', price: 22.95, spice: 3, veg: false,
      img: 'biryani', desc: 'Seeraga samba rice cooked with goat on the bone, served with brinjal curry and raita.' },
    { id: 'eral-masala', cat: 'From the sea', name: 'Karaikudi prawn masala', ta: 'இறால் மசாலா', price: 23.95, spice: 4, veg: false,
      img: 'prawn', desc: 'Tiger prawns in a thick onion, tomato and kalpasi masala, finished with lime.' },
    { id: 'idiyappam', cat: 'Chettinad classics', name: 'Idiyappam and chicken kuzhambu', ta: 'இடியாப்பம்', price: 17.95, spice: 3, veg: false,
      img: 'idiyappam', desc: 'Steamed rice-string hoppers with Chettinad chicken curry and fresh coconut milk.' },
    { id: 'meen-kuzhambu', cat: 'From the sea', name: 'Meen kuzhambu', ta: 'மீன் குழம்பு', price: 20.95, spice: 4, veg: false,
      img: 'prawn', desc: 'Kingfish simmered in tamarind, sesame oil and sun-dried chillies. Better the next day.' },
    { id: 'mutton-sukka', cat: 'Chettinad classics', name: 'Mutton sukka', ta: 'மட்டன் சுக்கா', price: 22.95, spice: 5, veg: false,
      img: 'spices', desc: 'Goat cooked down with shallots and a freshly ground Chettinad spice blend. Our hottest dish.' },
    { id: 'nandu-masala', cat: 'From the sea', name: 'Nandu masala', ta: 'நண்டு மசாலா', price: 26.95, spice: 4, veg: false,
      img: 'prawn', desc: 'Whole blue crab in a pepper and coconut masala. Bibs on the table.' },
    { id: 'chicken-65', cat: 'Starters', name: 'Chicken 65', ta: 'சிக்கன் 65', price: 15.95, spice: 3, veg: false,
      img: 'hero-chicken', desc: 'Boneless chicken marinated in red chilli and ginger, fried crisp with curry leaves.' },
    { id: 'gobi-65', cat: 'Starters', name: 'Gobi 65', ta: 'கோபி 65', price: 13.95, spice: 2, veg: true,
      img: 'spices', desc: 'Cauliflower florets in a spiced batter, fried hard and tossed with green chilli.' },
    { id: 'poondu-kuzhambu', cat: 'Vegetarian', name: 'Poondu kuzhambu', ta: 'பூண்டு குழம்பு', price: 15.95, spice: 3, veg: true,
      img: 'meals', desc: 'Whole garlic cloves in tamarind and tomato gravy, the way a Chettiar kitchen makes it.' },
    { id: 'veg-meals', cat: 'Banana leaf meals', name: 'Vegetarian banana leaf meal', ta: 'சைவ சாப்பாடு', price: 18.95, spice: 2, veg: true,
      img: 'meals', desc: 'Rice, sambar, rasam, kootu, two poriyal, appalam, curd and payasam on a fresh leaf.' },
    { id: 'nonveg-meals', cat: 'Banana leaf meals', name: 'Chettinad non-veg meal', ta: 'அசைவ சாப்பாடு', price: 23.95, spice: 3, veg: false,
      img: 'meals', desc: 'The full leaf with chicken kuzhambu, mutton gravy, fish fry and egg.' },
    { id: 'kothu-parotta', cat: 'Chettinad classics', name: 'Kothu parotta', ta: 'கொத்து பரோட்டா', price: 16.95, spice: 3, veg: false,
      img: 'idiyappam', desc: 'Flaky parotta chopped on the hot griddle with egg, chicken and salna.' },
    { id: 'filter-coffee', cat: 'Sweets and coffee', name: 'Filter coffee', ta: 'ஃபில்டர் காபி', price: 4.50, spice: 0, veg: true,
      img: 'coffee', desc: 'Chicory-blend decoction and boiled milk, poured high in a brass dabarah.' },
    { id: 'paal-payasam', cat: 'Sweets and coffee', name: 'Paal payasam', ta: 'பால் பாயசம்', price: 6.95, spice: 0, veg: true,
      img: 'coffee', desc: 'Rice slow-cooked in milk with cardamom, cashew and a little ghee.' }
  ];

  function torontoNow() {
    const parts = new Intl.DateTimeFormat('en-CA', { timeZone: 'America/Toronto', weekday: 'short', hour: 'numeric', minute: 'numeric', hour12: false })
      .formatToParts(new Date());
    const get = (t) => (parts.find((p) => p.type === t) || {}).value;
    const days = { Sun: 0, Mon: 1, Tue: 2, Wed: 3, Thu: 4, Fri: 5, Sat: 6 };
    const h = parseInt(get('hour'), 10) % 24, m = parseInt(get('minute'), 10);
    return { day: days[get('weekday')], t: h + m / 60, h, m };
  }
  function fmtTime(t) {
    let h = Math.floor(t), m = Math.round((t - h) * 60);
    if (m === 60) { h += 1; m = 0; }
    const ap = h >= 12 && h < 24 ? 'pm' : 'am';
    const hh = h % 12 === 0 ? 12 : h % 12;
    return hh + (m ? ':' + String(m).padStart(2, '0') : '') + ' ' + ap;
  }
  function status() {
    const n = torontoNow();
    const [o, c] = hours[n.day];
    if (n.t >= o && n.t < c - 0.5) return { open: true, text: 'Open now, kitchen closes ' + fmtTime(c), closes: c, now: n };
    if (n.t < o) return { open: false, text: 'Opens today at ' + fmtTime(o), opens: o, now: n };
    const next = hours[(n.day + 1) % 7][0];
    return { open: false, text: 'Closed now, opens tomorrow at ' + fmtTime(next), opens: next, tomorrow: true, now: n };
  }
  /* pickup slots: every 15 min from now+25 min until close-15, or tomorrow's opening if closed */
  function slots() {
    const s = status(), out = [];
    let start, end, label = 'Today';
    if (s.open) { start = Math.ceil((s.now.t + 25 / 60) * 4) / 4; end = s.closes - 0.25; out.push({ v: 'asap', t: 'As soon as possible (about 25 min)' }); }
    else if (!s.tomorrow) { start = s.opens + 0.25; end = hours[s.now.day][1] - 0.25; }
    else { start = s.opens + 0.25; end = hours[(s.now.day + 1) % 7][1] - 0.25; label = 'Tomorrow'; }
    for (let t = start; t <= end && out.length < 40; t += 0.25) out.push({ v: label + ' ' + fmtTime(t), t: label + ', ' + fmtTime(t) });
    return out;
  }
  const money = (n) => '$' + n.toFixed(2);
  const byId = (id) => menu.find((d) => d.id === id);
  return { branches, hours, hoursRows, menu, status, slots, money, byId, fmtTime };
})();
