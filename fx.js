/* Effets visuels (lumière, particules, parallaxe). Désactivés si « moins d'animations » est demandé. */
(() => {
  'use strict';
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const fine = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  if (reduce) return;

  // 1. Les cartes s'éclairent là où passe la souris
  if (fine) {
    document.addEventListener('pointermove', (e) => {
      const t = e.target.closest && e.target.closest('.offer-list li, .faq-list details');
      if (!t) return;
      const r = t.getBoundingClientRect();
      t.style.setProperty('--mx', (e.clientX - r.left).toFixed(0) + 'px');
      t.style.setProperty('--my', (e.clientY - r.top).toFixed(0) + 'px');
    }, { passive: true });
  }

  // 2. Parallaxe du hero : la lune et les virgules suivent la souris et le scroll
  const hero = document.getElementById('hero');
  if (hero) {
    let tx = 0, ty = 0, cx = 0, cy = 0, raf = 0, lastS = -1;
    const step = () => {
      raf = 0;
      cx += (tx - cx) * 0.07;
      cy += (ty - cy) * 0.07;
      hero.style.setProperty('--hx', cx.toFixed(3));
      hero.style.setProperty('--hy', cy.toFixed(3));
      if (Math.abs(tx - cx) > 0.003 || Math.abs(ty - cy) > 0.003) raf = requestAnimationFrame(step);
    };
    if (fine) {
      window.addEventListener('pointermove', (e) => {
        tx = (e.clientX / window.innerWidth - 0.5) * 2;
        ty = (e.clientY / window.innerHeight - 0.5) * 2;
        if (!raf) raf = requestAnimationFrame(step);
      }, { passive: true });
    }
    let sTick = false;
    window.addEventListener('scroll', () => {
      if (sTick) return;
      sTick = true;
      requestAnimationFrame(() => {
        sTick = false;
        const y = Math.min(window.scrollY, 1400);
        if (y !== lastS) { lastS = y; hero.style.setProperty('--hs', String(y)); }
      });
    }, { passive: true });
  }

  // 4. Pétales : la virgule du logo, emportée par le vent (rafales), qui fuit la souris et se soulève au défilement
  /*COMMA*/ const COMMA = { d: "M63.97 48.46 L63.87 48.21 L63.62 48.30 L63.39 48.36 L63.16 48.39 L62.94 48.38 L62.74 48.35 L62.56 48.28 L62.39 48.19 L62.25 48.07 L62.13 47.92 L62.04 47.76 L61.97 47.57 L61.94 47.37 L61.93 47.16 L61.96 46.93 L62.02 46.69 L62.11 46.44 L62.23 46.19 L62.39 45.94 L62.59 45.69 L62.82 45.44 L63.08 45.20 L63.38 44.96 L63.71 44.73 L64.07 44.52 L64.47 44.32 L64.90 44.14 L65.36 43.98 L65.84 43.83 L66.36 43.71 L66.91 43.62 L67.48 43.55 L68.07 43.51 L68.69 43.50 L69.33 43.52 L69.99 43.57 L70.67 43.66 L71.37 43.78 L72.08 43.94 L72.81 44.14 L73.55 44.37 L74.29 44.64 L75.05 44.96 L75.81 45.32 L76.58 45.71 L77.34 46.15 L78.11 46.64 L78.88 47.16 L79.64 47.73 L80.40 48.35 L81.15 49.00 L81.89 49.70 L82.62 50.45 L83.33 51.24 L84.03 52.07 L84.71 52.94 L85.38 53.86 L86.02 54.82 L86.64 55.83 L87.23 56.87 L87.80 57.95 L88.35 59.08 L88.86 60.24 L89.34 61.44 L89.79 62.69 L90.22 63.96 L90.61 65.28 L90.97 66.63 L91.31 68.01 L91.69 69.44 L91.69 69.44 L92.12 68.02 L92.43 66.59 L92.67 65.15 L92.84 63.71 L92.95 62.27 L93.01 60.84 L93.01 59.41 L92.97 57.99 L92.87 56.58 L92.72 55.18 L92.52 53.79 L92.27 52.42 L91.98 51.06 L91.64 49.72 L91.25 48.40 L90.82 47.10 L90.34 45.82 L89.83 44.56 L89.26 43.33 L88.66 42.12 L88.02 40.94 L87.33 39.79 L86.61 38.67 L85.85 37.59 L85.06 36.53 L84.23 35.51 L83.37 34.52 L82.47 33.57 L81.54 32.65 L80.58 31.78 L79.59 30.94 L78.57 30.14 L77.53 29.39 L76.46 28.67 L75.37 28.01 L74.25 27.38 L73.11 26.80 L71.96 26.27 L70.78 25.79 L69.59 25.35 L68.38 24.96 L67.16 24.63 L65.92 24.34 L64.68 24.11 L63.43 23.92 L62.17 23.80 L60.90 23.72 L59.64 23.70 L58.37 23.74 L57.10 23.83 L55.83 23.98 L54.57 24.19 L53.32 24.45 L52.08 24.77 L50.85 25.16 L49.64 25.60 L48.44 26.10 L47.26 26.66 L46.11 27.28 L44.98 27.96 L43.88 28.70 L42.82 29.50 L41.79 30.36 L40.80 31.27 L39.85 32.25 L38.95 33.27 L38.10 34.36 L37.31 35.49 L36.57 36.68 L36.03 37.54 Z", x0: 22.00, y0: 10.70, w: 84.01, h: 71.74, hx: 50.00, hy: 43.00, hw: 15.0, gx: 91.69, gy: 69.44 }; /*FIN COMMA*/
  const pc = document.getElementById('heroPetals');
  if (pc && pc.getContext && hero && window.Path2D) {
    const ctx = pc.getContext('2d');
    const small = window.innerWidth < 700;
    const N = small ? 9 : 20;
    let w = 0, h = 0, dpr = 1, running = false, raf = 0, last = 0, seen = true;
    let mx = -999, my = -999, mvx = 0, mvy = 0, lmx = 0, lmy = 0, lmt = 0, kick = 0, lastY = window.scrollY;

    // Trois teintes de la palette, dessinées une seule fois (halo compris) puis recopiées
    const sprite = (c0, c1) => {
      const W = 128, k = W / COMMA.w, cv = document.createElement('canvas');
      cv.width = W; cv.height = Math.round(COMMA.h * k);
      const g = cv.getContext('2d');
      g.scale(k, k); g.translate(-COMMA.x0, -COMMA.y0);
      const grad = g.createLinearGradient(COMMA.hx, COMMA.hy, COMMA.gx, COMMA.gy);
      grad.addColorStop(0, c0); grad.addColorStop(1, c1);
      g.shadowColor = 'rgba(127, 166, 214, 0.95)'; g.shadowBlur = 12 / k; g.fillStyle = grad;
      g.fill(new Path2D(COMMA.d));
      g.beginPath(); g.arc(COMMA.hx, COMMA.hy, COMMA.hw, 0, 6.2832); g.fill();
      return cv;
    };
    const sprites = [sprite('#FFFFFF', '#7FA6D6'), sprite('#EAF1F9', '#5C82B8'), sprite('#BFD3EC', '#3E6CA8')];
    const ratio = COMMA.h / COMMA.w;

    const resize = () => {
      dpr = Math.min(window.devicePixelRatio || 1, 1.5);
      w = pc.clientWidth; h = pc.clientHeight;
      pc.width = Math.round(w * dpr); pc.height = Math.round(h * dpr);
    };
    const rnd = (a, b) => a + Math.random() * (b - a);
    const make = (anywhere) => {
      const z = rnd(0.3, 1);
      return {
        z, size: (22 + 72 * z * rnd(0.5, 1)) * (small ? 0.72 : 1), alpha: 0.42 + 0.5 * z, spr: sprites[(Math.random() * 3) | 0],
        x: anywhere ? rnd(-40, w + 40) : rnd(-120, -40), y: rnd(-30, h + 30),
        vx: 0, vy: 0, a: rnd(0, 6.2832), spin: rnd(0.5, 2.1) * (Math.random() < 0.5 ? -1 : 1),
        f: rnd(0, 6.2832), fs: rnd(1.6, 3.4), sw: rnd(0, 6.2832), sws: rnd(0.8, 1.8), k: rnd(0.8, 1.25), lift: rnd(0.5, 1.2),
      };
    };
    let petals = [];

    const frame = (now) => {
      if (!running) { raf = 0; return; }
      const dt = Math.min(0.05, (now - last) / 1000 || 0.016); last = now;
      const t = now / 1000;
      kick *= Math.exp(-dt * 1.8);
      // Rafale : le vent monte et retombe (0 à 1), plus fort quand on défile
      const gust = Math.pow(0.5 + 0.5 * Math.sin(t * 0.5 + 0.8 * Math.sin(t * 0.21)), 2.2);
      const wind = 38 + 250 * gust + Math.min(kick, 420);
      ctx.setTransform(1, 0, 0, 1, 0, 0);
      ctx.clearRect(0, 0, pc.width, pc.height);
      mvx *= Math.exp(-dt * 3); mvy *= Math.exp(-dt * 3);
      for (const p of petals) {
        const zk = Math.pow(p.z, 0.6) * p.k;
        const tvx = wind * zk, tvy = 20 * p.z - (gust * 62 + Math.min(kick, 300) * 0.2) * p.lift * p.z;
        const e = Math.min(1, dt * 1.7);
        p.vx += (tvx - p.vx) * e; p.vy += (tvy - p.vy) * e;
        // La souris souffle les pétales proches
        const dx = p.x - mx, dy = p.y - my, d2 = dx * dx + dy * dy;
        if (d2 < 22500) {
          const d = Math.sqrt(d2) || 1, f = 1 - d / 150, f2 = f * f * 14;
          p.vx += (dx / d * 340 + mvx * 0.9) * f2 * dt;
          p.vy += (dy / d * 340 + mvy * 0.9) * f2 * dt;
        }
        p.vx = Math.max(-700, Math.min(700, p.vx)); p.vy = Math.max(-700, Math.min(700, p.vy));
        p.sw += dt * p.sws * (1 + gust);
        p.x += (p.vx + Math.sin(p.sw) * 26 * p.z) * dt;
        p.y += (p.vy + Math.cos(p.sw * 0.8) * 16 * p.z) * dt;
        p.a += (p.spin + gust * 2.4 * Math.sign(p.spin)) * dt;
        p.f += dt * (p.fs + gust * 4);
        if (p.x > w + 80) { p.x = -80; p.y = rnd(-20, h + 20); }
        else if (p.x < -140) { p.x = w + 80; p.y = rnd(-20, h + 20); }
        if (p.y > h + 80) { p.y = -70; p.x = rnd(-60, w); }
        else if (p.y < -120) { p.y = h + 70; p.x = rnd(-60, w); }
        const c = Math.cos(p.f), sy = (c < 0 ? -1 : 1) * Math.max(0.34, Math.abs(c));
        const co = Math.cos(p.a), si = Math.sin(p.a);
        ctx.setTransform(dpr * co, dpr * si, -dpr * si * sy, dpr * co * sy, dpr * p.x, dpr * p.y);
        ctx.globalAlpha = p.alpha * (0.55 + 0.45 * Math.abs(c));
        ctx.drawImage(p.spr, -p.size / 2, -p.size * ratio / 2, p.size, p.size * ratio);
      }
      raf = requestAnimationFrame(frame);
    };
    const start = () => { if (!running && seen && !document.hidden) { running = true; last = performance.now(); raf = requestAnimationFrame(frame); } };
    const stop = () => { running = false; };

    resize();
    petals = Array.from({ length: N }, () => make(true)).sort((a, b) => a.z - b.z);
    window.addEventListener('resize', resize, { passive: true });
    if (fine) {
      window.addEventListener('pointermove', (e) => {
        const r = pc.getBoundingClientRect(), now = performance.now();
        mx = e.clientX - r.left; my = e.clientY - r.top;
        const dtm = Math.max(16, now - lmt);
        mvx = Math.max(-1200, Math.min(1200, (mx - lmx) / dtm * 1000)); mvy = Math.max(-1200, Math.min(1200, (my - lmy) / dtm * 1000));
        lmx = mx; lmy = my; lmt = now;
      }, { passive: true });
      document.documentElement.addEventListener('mouseleave', () => { mx = my = -999; });
    }
    window.addEventListener('scroll', () => { const y = window.scrollY; kick += Math.min(Math.abs(y - lastY) * 5, 160); lastY = y; }, { passive: true });
    if ('IntersectionObserver' in window) {
      new IntersectionObserver((en) => { seen = en[0].isIntersecting; seen ? start() : stop(); }, { threshold: 0.05 }).observe(hero);
    } else { start(); }
    document.addEventListener('visibilitychange', () => { document.hidden ? stop() : start(); });
  }

  // Met en pause les animations quand on ne les voit pas
  if ('IntersectionObserver' in window) {
    if (hero) new IntersectionObserver((en) => hero.classList.toggle('is-off', !en[0].isIntersecting), { threshold: 0 }).observe(hero);
    const box = document.querySelector('.cta-box');
    if (box) new IntersectionObserver((en) => box.classList.toggle('fx-live', en[0].isIntersecting), { threshold: 0 }).observe(box);
  }

  // 3. Poussière lumineuse dans le hero (s'arrête quand on ne la voit plus)
  const canvas = document.getElementById('heroDust');
  if (canvas && canvas.getContext && hero) {
    const ctx = canvas.getContext('2d');
    const N = window.innerWidth < 700 ? 34 : 72;
    let w = 0, h = 0, parts = [], running = false, raf = 0;

    const resize = () => {
      const dpr = Math.min(window.devicePixelRatio || 1, 1.5);
      w = canvas.clientWidth; h = canvas.clientHeight;
      canvas.width = Math.round(w * dpr); canvas.height = Math.round(h * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    };
    const make = (anywhere) => ({
      x: Math.random() * w, y: anywhere ? Math.random() * h : h + 10,
      r: 0.5 + Math.random() * 1.5, vy: 0.08 + Math.random() * 0.28, vx: (Math.random() - 0.5) * 0.12,
      a: Math.random() * 6.283, s: 0.4 + Math.random() * 1.2, blue: Math.random() < 0.45,
    });
    const frame = (t) => {
      if (!running) { raf = 0; return; }
      ctx.clearRect(0, 0, w, h);
      for (const p of parts) {
        p.y -= p.vy; p.x += p.vx + Math.sin(t / 2200 + p.a) * 0.08;
        if (p.y < -10) Object.assign(p, make(false));
        ctx.globalAlpha = (0.3 + 0.7 * Math.abs(Math.sin(t / 1000 * p.s + p.a))) * 0.85;
        ctx.fillStyle = p.blue ? '#7FA6D6' : '#EAF1F9';
        ctx.beginPath(); ctx.arc(p.x, p.y, p.r, 0, 6.283); ctx.fill();
      }
      raf = requestAnimationFrame(frame);
    };
    const start = () => { if (!running) { running = true; raf = requestAnimationFrame(frame); } };
    const stop = () => { running = false; };

    resize();
    parts = Array.from({ length: N }, () => make(true));
    window.addEventListener('resize', () => { resize(); }, { passive: true });
    if ('IntersectionObserver' in window) {
      new IntersectionObserver((en) => { en[0].isIntersecting && !document.hidden ? start() : stop(); }, { threshold: 0.05 }).observe(hero);
    } else { start(); }
    document.addEventListener('visibilitychange', () => { document.hidden ? stop() : start(); });
  }
})();
