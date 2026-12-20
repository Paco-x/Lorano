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
