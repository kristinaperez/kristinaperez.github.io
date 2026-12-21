// Hojas que salen volando del escritorio al hacer scroll. Sin librerías.
document.querySelectorAll('[data-fly]').forEach(root => {
  const $ = s => root.querySelector(s);
  const stage = $('.fly__stage'), scene = $('.fly__scene'), copy = $('.fly__copy'),
        source = $('.fly__source'), gallery = $('.fly__gallery'), inner = $('.fly__inner'),
        row = $('.fly__row'), layer = $('.fly__layer');
  const fades = [...root.querySelectorAll('[data-fly-late]')];      // lo que aparece al final
  const allCards = [...row.children], cards = allCards;
  if (!cards.length) return;

  // ---- ajustes del movimiento ----
  const BANDS = 7;        // tiras por hoja: 5–9
  const SPAN = .5;       // parte del scroll que dura el vuelo de una hoja
  const STAGGER = cards.length > 1 ? (.96 - SPAN) / (cards.length - 1) : 0;
  const PERSPECTIVE = 1100, LIFT = .2, BEND = 78, LIE = 77;

  const calm = matchMedia('(prefers-reduced-motion: reduce)');
  const lerp = (a, b, t) => a + (b - a) * t;
  const part = (v, a, b) => Math.min(1, Math.max(0, (v - a) / (b - a)));
  const ease = t => t * t * (3 - 2 * t);
  const el = (cls, parent) => { const d = document.createElement('div'); d.className = cls; parent.append(d); return d; };

  let mode = 'static', geo = null, sheets = [], raf = 0, last = -1;

  function build() {
    sheets = cards.map(card => {
      const shadow = el('fly__shadow', layer), sheet = el('fly__sheet', layer), strips = [];
      sheet.style.setProperty('--bands', BANDS);
      sheet.style.setProperty('--paper', getComputedStyle(card).getPropertyValue('--paper'));
      let parent = sheet;
      for (let i = 0; i < BANDS; i++) {
        const strip = el('fly__strip', parent);
        const face = el('fly__face', strip); face.style.setProperty('--i', i);
        const paper = document.createElement('div');              // copia decorativa, sin enlace
        paper.className = 'fly__paper';
        paper.innerHTML = card.querySelector('.fly__paper').innerHTML;
        face.append(paper);
        strip.classList.toggle('is-last', i === BANDS - 1);
        el('fly__back', strip);
        strips.push(strip); parent = strip;
      }
      return { sheet, shadow, strips };
    });
  }
  function setMode(next) {
    mode = next;
    root.classList.toggle('is-pinned', next === 'pinned');
    root.classList.toggle('is-flow', next === 'flow');
    [scene, gallery, layer, ...fades, ...allCards].forEach(n => { n.style.opacity = n.style.visibility = n.style.pointerEvents = ''; });
    scene.inert = false;
    if (next !== 'static' && !sheets.length) build();
  }
  // La fila completa tiene que caber en la pantalla fija; si no, modo normal.
  const fit = () => {
    const c = getComputedStyle(gallery);
    return inner.offsetHeight <= stage.clientHeight - parseFloat(c.paddingTop) - parseFloat(c.paddingBottom);
  };
  function measure() {
    if (calm.matches) { setMode('static'); return; }
    setMode(innerWidth > 740 && innerHeight >= 550 ? 'pinned' : 'flow');
    if (mode === 'pinned' && (copy.offsetHeight > stage.clientHeight || !fit())) setMode('flow');

    const box = stage.getBoundingClientRect(), s = source.getBoundingClientRect();
    const top = parseFloat(getComputedStyle(root).getPropertyValue('--top')) || 0;
    const view = innerHeight - top;
    const to = cards.map(c => {
      const r = c.firstElementChild.getBoundingClientRect();
      return { x: Math.min(r.left - box.left + row.scrollLeft, box.width) + r.width / 2,
               y: r.top - box.top + r.height / 2, w: r.width, h: r.height };
    });
    const from = { x: s.left - box.left + s.width / 2, y: s.top - box.top + s.height / 2, w: s.width };
    const begin = mode === 'pinned' ? 0 : Math.max(0, from.y - view * .85);
    const end = mode === 'pinned' ? root.offsetHeight - stage.offsetHeight : Math.max(begin + 1, to[0].y - view * .5);
    geo = { from, to, view, top, begin, end };
    sheets.forEach(({ sheet, shadow }, i) => {
      sheet.style.setProperty('--w', to[i].w + 'px');
      sheet.style.setProperty('--h', to[i].h + 'px');
      shadow.style.width = from.w * 1.05 + 'px';
      shadow.style.height = from.w * .16 + 'px';
    });
    last = -1; draw();
  }
  function draw() {
    raf = 0;
    if (mode === 'static' || !geo) return;
    const { from, to, view, top, begin, end } = geo;
    const p = part(top - root.getBoundingClientRect().top, begin, end);   // scroll → 0…1
    if (Math.abs(p - last) < .0002) return;
    last = p;
    if (mode === 'pinned') {
      scene.style.opacity = 1 - ease(part(p, .5, .88));
      scene.inert = p > .6;
      fades.forEach(n => { n.style.opacity = ease(part(p, .55, .88)); });
      gallery.style.pointerEvents = p > .96 ? '' : 'none';
    }

    sheets.forEach(({ sheet, shadow, strips }, i) => {
      const t0 = i * STAGGER, t = part(p, t0, t0 + SPAN);
      const q = ease(t), arc = Math.sin(Math.PI * t), side = i % 2 ? -1 : 1;
      const peel = Math.sin(Math.PI * part(p, t0, t0 + .1));              // la hoja se despega
      const { x, y, w, h } = to[i];
      const cx = lerp(from.x, x, q) - arc * 16 * side;
      const cy = lerp(from.y + i, y, q) - arc * view * LIFT;
      const k = lerp(from.w / w, 1, q);
      const rx = LIE * (1 - q) + arc * 60 * side, ry = -arc * 75 * side, rz = 3 * (1 - q) + arc * 14 * side;
      sheet.style.visibility = t < 1 ? '' : 'hidden';
      sheet.style.zIndex = cards.length - i;
      sheet.style.opacity = 1 - part(t, .985, 1);
      sheet.style.transform = `translate(${cx - w / 2}px,${cy - h / 2}px) perspective(${PERSPECTIVE}px) rotateZ(${rz}deg) rotateX(${rx}deg) rotateY(${ry}deg) scale3d(${k},${k},${k})`;
      const bend = BEND * side * arc - 45 * peel, sum = BANDS * (BANDS - 1) / 2;
      strips.forEach((n, b) => { n.style.transform = `rotateY(${bend * b / sum}deg)`; });
      cards[i].style.opacity = part(t, .96, .985);                        // la tarjeta real aparece debajo
      shadow.style.opacity = .25 * (1 - part(t, 0, .35));
      shadow.style.transform = `translate(${from.x - from.w * .52}px,${from.y - from.w * .04}px) rotate(3deg)`;
    });
  }
  const queue = () => { if (!raf) raf = requestAnimationFrame(draw); };
  let rz = 0; const remeasure = () => { cancelAnimationFrame(rz); rz = requestAnimationFrame(measure); };
  addEventListener('scroll', queue, { passive: true });
  addEventListener('resize', remeasure);
  addEventListener('load', remeasure);
  calm.addEventListener('change', remeasure);
  document.fonts?.ready.then(remeasure);
  // Si el teclado llega a una tarjeta aún invisible, ir al final
  gallery.addEventListener('focusin', () => {
    if (mode === 'pinned' && last < .96) scrollTo({ behavior: 'instant', top: scrollY + root.getBoundingClientRect().top - geo.top + geo.end });
  });
  measure();
});
