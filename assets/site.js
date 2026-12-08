/* Success Media — shared behaviour for the inner pages:
   cursor, magnetic buttons, tilt cards, reveals, count-ups, header, mobile menu, FAQ, aurora drift, camera mascot */
(() => {
  const fine = matchMedia('(pointer: fine)').matches;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!reduce) document.documentElement.classList.add('anim');

  /* ---------- pointer ---------- */
  const P = { x: innerWidth / 2, y: innerHeight * .4, active: false };
  addEventListener('pointermove', e => { P.x = e.clientX; P.y = e.clientY; P.active = true; }, { passive: true });

  /* ---------- cursor: gold ring + label, navy over white sections ---------- */
  document.body.insertAdjacentHTML('afterbegin', '<div class="c-dot"></div><div class="c-ring"><span></span></div>');
  const dot = document.querySelector('.c-dot'), ring = document.querySelector('.c-ring'), ringTxt = ring.querySelector('span');
  const R = { x: P.x, y: P.y };
  let hoverEl = null;
  const lightAt = el => !!(el && el.closest && el.closest('section.light'));
  document.addEventListener('pointerover', e => {
    hoverEl = e.target.closest('[data-cursor], a, button');
    document.body.classList.toggle('on-light', lightAt(e.target));
  });
  addEventListener('scroll', () => { if (P.active) document.body.classList.toggle('on-light', lightAt(document.elementFromPoint(P.x, P.y))); }, { passive: true });
  addEventListener('pointerdown', () => ring.classList.add('is-down'));
  addEventListener('pointerup', () => ring.classList.remove('is-down'));

  /* ---------- magnetic buttons (gentle, capped) ---------- */
  const mags = [...document.querySelectorAll('[data-magnetic]')].map(el => ({ el, x: 0, y: 0 }));

  /* ---------- tilt + spotlight cards ---------- */
  document.querySelectorAll('.tilt, .feature, .info-card').forEach(el => {
    el.addEventListener('pointermove', e => {
      const r = el.getBoundingClientRect(), px = (e.clientX - r.left) / r.width, py = (e.clientY - r.top) / r.height;
      el.style.setProperty('--mx', `${px * 100}%`); el.style.setProperty('--my', `${py * 100}%`);
      if (el.classList.contains('tilt') && fine && !reduce) {
        el.classList.add('is-tilting');
        el.style.setProperty('--ry', `${(px - .5) * 10}deg`); el.style.setProperty('--rx', `${(.5 - py) * 10}deg`);
      }
    });
    el.addEventListener('pointerleave', () => { el.classList.remove('is-tilting'); el.style.setProperty('--rx', '0deg'); el.style.setProperty('--ry', '0deg'); });
  });

  /* ---------- reveals + count-ups ---------- */
  const io = new IntersectionObserver(es => es.forEach(en => {
    if (!en.isIntersecting) return;
    io.unobserve(en.target);
    const el = en.target;
    if (el.dataset.count) {
      const to = +el.dataset.count, suf = el.dataset.suffix || '', t0 = performance.now();
      if (reduce) { el.textContent = to.toLocaleString('en-GB') + suf; return; }
      (function step(now) { const k = Math.min((now - t0) / 1800, 1); el.textContent = Math.round(to * (1 - Math.pow(1 - k, 3))).toLocaleString('en-GB') + suf; if (k < 1) requestAnimationFrame(step); })(t0);
    } else {
      el.classList.add('is-in');
      // package cards: tick each feature in turn
      if (el.classList.contains('pkg')) el.querySelectorAll('li').forEach((li, i) => setTimeout(() => li.classList.add('tk'), reduce ? 0 : 300 + i * 140));
    }
  }), { threshold: .12 });
  document.querySelectorAll('.reveal, [data-count]').forEach(el => io.observe(el));
  // stagger siblings in grids
  document.querySelectorAll('[data-stagger]').forEach(g => [...g.children].forEach((c, i) => { c.style.transitionDelay = Math.min(i * 80, 560) + 'ms'; }));

  /* ---------- header + mobile menu ---------- */
  const header = document.getElementById('header');
  const setHeader = () => header && header.classList.toggle('is-scrolled', scrollY > 40);
  addEventListener('scroll', setHeader, { passive: true }); setHeader(); addEventListener('load', setHeader);
  const drawer = document.getElementById('drawer');
  document.getElementById('burger')?.addEventListener('click', () => drawer.classList.add('is-open'));
  document.getElementById('drawerClose')?.addEventListener('click', () => drawer.classList.remove('is-open'));
  drawer?.querySelectorAll('a').forEach(a => a.addEventListener('click', () => drawer.classList.remove('is-open')));

  /* ---------- FAQ ---------- */
  document.querySelectorAll('.qa').forEach(qa => {
    const b = qa.querySelector('button');
    b?.addEventListener('click', () => {
      const open = !qa.classList.contains('is-open');
      qa.classList.toggle('is-open', open); b.setAttribute('aria-expanded', String(open));
      b.dataset.cursor = open ? 'Close' : 'Open';
      if (b.matches(':hover')) ringTxt.textContent = b.dataset.cursor;
    });
  });

  /* ---------- share: copy link ---------- */
  document.querySelectorAll('[data-copy-link]').forEach(btn => btn.addEventListener('click', async () => {
    try { await navigator.clipboard.writeText(location.href); btn.textContent = 'Link copied'; } catch (_) { btn.textContent = 'Copy failed'; }
    setTimeout(() => { btn.textContent = 'Copy link'; }, 2000);
  }));

  /* ---------- camera mascot: the head follows the cursor ---------- */
  document.body.insertAdjacentHTML('beforeend', `
<div class="cam-bot" id="camBot" aria-hidden="true">
  <svg viewBox="0 0 120 140" width="120" height="140">
    <defs>
      <linearGradient id="camBody" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b2550"/><stop offset="1" stop-color="#0a1230"/></linearGradient>
      <radialGradient id="camGlass" cx=".35" cy=".35" r=".8"><stop offset="0" stop-color="#8B5BFF"/><stop offset=".55" stop-color="#2a1f5c"/><stop offset="1" stop-color="#05081a"/></radialGradient>
    </defs>
    <g stroke="#04091E" stroke-width="4.6" stroke-linecap="round" fill="none" opacity=".55">
      <path d="M60 70 L24 134"/><path d="M60 70 L96 134"/><path d="M60 70 L60 136"/>
      <path d="M41 104 L79 104" stroke-width="3.4"/><path d="M53 68 L36 80" stroke-width="4.2"/>
    </g>
    <g stroke="#EDCB88" stroke-width="2.2" stroke-linecap="round" fill="none" opacity=".9">
      <path d="M60 70 L24 134"/><path d="M60 70 L96 134"/><path d="M60 70 L60 136"/>
      <path d="M41 104 L79 104" stroke-width="1.4" opacity=".7"/>
    </g>
    <g fill="#EDCB88" stroke="#04091E" stroke-width="1" stroke-opacity=".55"><circle cx="24" cy="134" r="2.4"/><circle cx="96" cy="134" r="2.4"/><circle cx="60" cy="136" r="2.4"/></g>
    <rect x="53" y="62" width="14" height="10" rx="2.5" fill="#0a1230" stroke="#EDCB88" stroke-width="1.6"/>
    <path d="M53 68 L36 80" stroke="#EDCB88" stroke-width="2" stroke-linecap="round" opacity=".75"/>
    <g transform="translate(60 56)"><g id="camAim">
      <rect x="-6" y="4" width="12" height="4" rx="1.5" fill="#EDCB88"/>
      <rect x="-26" y="-16" width="38" height="22" rx="5" fill="url(#camBody)" stroke="#EDCB88" stroke-width="1.6"/>
      <rect x="-33" y="-13" width="8" height="11" rx="2" fill="#0a1230" stroke="#EDCB88" stroke-width="1.4"/>
      <rect x="-18" y="-23" width="20" height="5" rx="2" fill="none" stroke="#EDCB88" stroke-width="1.4"/>
      <circle cx="-17" cy="-8" r="2.6" fill="#FF4D3D" class="cam-tally"/>
      <rect x="12" y="-12" width="14" height="16" rx="2.5" fill="#0a1230" stroke="#EDCB88" stroke-width="1.6"/>
      <path d="M26 -14 L36 -18 L36 10 L26 6 Z" fill="#0a1230" stroke="#EDCB88" stroke-width="1.6" stroke-linejoin="round"/>
      <ellipse cx="35.5" cy="-4" rx="3.2" ry="12" fill="url(#camGlass)"/>
      <ellipse cx="35" cy="-10" rx="1.2" ry="3" fill="#fff" opacity=".8"/>
    </g></g>
  </svg>
</div>`);
  const camBot = document.getElementById('camBot'), camAim = document.getElementById('camAim');
  const CAM = { a: -30, fs: 1 };

  /* ---------- one animation loop ---------- */
  const aurora = document.querySelector('.aurora'), A = { x: 0, y: 0 };
  (function loop() {
    R.x += (P.x - R.x) * .2; R.y += (P.y - R.y) * .2;
    dot.style.transform = `translate3d(${P.x}px,${P.y}px,0)`;
    ring.style.transform = `translate3d(${R.x}px,${R.y}px,0)`;
    const label = hoverEl && hoverEl.closest('[data-cursor]')?.dataset.cursor;
    ring.classList.toggle('is-label', !!label); ring.classList.toggle('is-hover', !!hoverEl && !label);
    if (label) ringTxt.textContent = label;

    if (fine) for (const m of mags) {
      const r = m.el.getBoundingClientRect();
      if (r.bottom < -100 || r.top > innerHeight + 100) continue;
      const cx = r.left + r.width / 2 - m.x, cy = r.top + r.height / 2 - m.y, dx = P.x - cx, dy = P.y - cy;
      const inside = Math.hypot(dx, dy) < Math.max(r.width, r.height) / 2 + 30, cap = v => Math.max(-6, Math.min(6, v));
      m.x += ((inside ? cap(dx * .12) : 0) - m.x) * .18; m.y += ((inside ? cap(dy * .14) : 0) - m.y) * .18;
      m.el.style.transform = `translate3d(${m.x.toFixed(2)}px,${m.y.toFixed(2)}px,0)`;
    }

    if (aurora && !reduce) {
      A.x += ((P.x / innerWidth - .5) * 60 - A.x) * .03; A.y += ((P.y / innerHeight - .5) * 40 - A.y) * .03;
      aurora.style.setProperty('--ax', A.x.toFixed(1) + 'px'); aurora.style.setProperty('--ay', A.y.toFixed(1) + 'px');
    }

    const cr = camBot.getBoundingClientRect();
    if (cr.width) {
      const k = cr.width / 120, px = cr.left + 60 * k, py = cr.top + 56 * k;
      let t = Math.atan2(P.y - py, P.x - px) * 180 / Math.PI;
      const left = Math.abs(t) > 90;
      if (left) t = t > 0 ? 180 - t : -180 - t;
      t = Math.max(-80, Math.min(35, t));
      CAM.a += (t - CAM.a) * .12; CAM.fs += ((left ? -1 : 1) - CAM.fs) * .2;
      camAim.setAttribute('transform', `scale(${CAM.fs.toFixed(3)} 1) rotate(${CAM.a.toFixed(2)})`);
    }
    requestAnimationFrame(loop);
  })();
})();
