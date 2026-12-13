document.addEventListener('DOMContentLoaded', () => {
  // 1. Navbar au scroll
  const navbar = document.querySelector('.navbar');
  const handleNavbar = () => {
    if (navbar) navbar.classList.toggle('scrolled', window.scrollY > 24);
  };
  handleNavbar();
  window.addEventListener('scroll', handleNavbar, { passive: true });

  // 2. Menu mobile / plein écran
  const burger = document.getElementById('burger');
  const drawer = document.getElementById('drawer');
  const drawerClose = document.getElementById('drawerClose');

  const toggleDrawer = (open) => {
    if (!drawer || !burger) return;
    drawer.classList.toggle('open', open);
    burger.setAttribute('aria-expanded', String(open));
    drawer.setAttribute('aria-hidden', String(!open));
  };

  if (burger && drawer) {
    burger.addEventListener('click', () => toggleDrawer(true));
    if (drawerClose) drawerClose.addEventListener('click', () => toggleDrawer(false));
    drawer.querySelectorAll('a').forEach((link) => {
      link.addEventListener('click', () => toggleDrawer(false));
    });
  }

  // 3. Prompt interactif dans le Hero -> pré-remplit le formulaire de contact
  const heroPromptForm = document.getElementById('heroPromptForm');
  const heroPromptInput = document.getElementById('heroPromptInput');
  const contactMessage = document.getElementById('message');
  const contactSection = document.getElementById('contact');

  if (heroPromptForm && heroPromptInput && contactMessage && contactSection) {
    heroPromptForm.addEventListener('submit', (e) => {
      e.preventDefault();
      const text = heroPromptInput.value.trim();
      if (text) {
        contactMessage.value = text;
      }
      contactSection.scrollIntoView({ behavior: 'smooth' });
      setTimeout(() => contactMessage.focus(), 550);
    });
  }

  // 4. Révélation au scroll
  const revealElements = document.querySelectorAll('.reveal-scroll');
  const observer = new IntersectionObserver(
    (entries, obs) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          obs.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.12, rootMargin: '0px 0px -40px 0px' }
  );
  revealElements.forEach((el) => observer.observe(el));

  // 5. Anneau 3D de projets (tourne avec le scroll + drag + clic modale)
  const ringViewport = document.getElementById('ringViewport');
  const ringSpinner = document.getElementById('ringSpinner');
  const ringCards = document.querySelectorAll('.ring-card');
  const ringPrev = document.getElementById('ringPrev');
  const ringNext = document.getElementById('ringNext');

  let manualOffset = 0;
  let currentAngle = 0;
  let isDragging = false;
  let dragStartX = 0;
  let dragDistance = 0;

  // Orbite elliptique : les cartes lointaines sont plus petites, plus floues et plus transparentes
  let ringRx = 420;
  let ringRy = 70;
  const renderRing = () => {
    const total = ringCards.length;
    if (!total) return;
    const step = 360 / total;
    ringCards.forEach((card, idx) => {
      const th = ((idx * step + currentAngle) * Math.PI) / 180;
      const c = Math.cos(th);
      const d = (1 + c) / 2; // 1 = devant, 0 = tout au fond
      const x = Math.sin(th) * ringRx;
      const y = c * ringRy;
      const sc = 0.5 + 0.5 * d;
      card.style.transform = `translate3d(${x.toFixed(1)}px, ${y.toFixed(1)}px, 0) scale(${sc.toFixed(3)})`;
      card.style.opacity = (0.08 + 0.92 * Math.pow(d, 1.8)).toFixed(3);
      card.style.filter = `blur(${((1 - d) * 3).toFixed(1)}px)`;
      card.style.zIndex = String(Math.round(d * 100));
      card.style.pointerEvents = d > 0.62 ? 'auto' : 'none';
    });
  };

  const layoutRing = () => {
    ringRx = Math.min(window.innerWidth * 0.34, 520);
    ringRy = window.innerWidth < 600 ? 40 : 70;
    renderRing();
  };

  layoutRing();
  window.addEventListener('resize', layoutRing, { passive: true });

  if (ringSpinner && ringCards.length) {
    const stepAngle = 360 / ringCards.length;

    if (ringPrev) {
      ringPrev.addEventListener('click', () => {
        manualOffset += stepAngle;
      });
    }
    if (ringNext) {
      ringNext.addEventListener('click', () => {
        manualOffset -= stepAngle;
      });
    }

    // Glisser souris / tactile sur l'anneau
    if (ringViewport) {
      ringViewport.addEventListener('pointerdown', (e) => {
        isDragging = true;
        dragStartX = e.clientX;
        dragDistance = 0;
      });

      window.addEventListener('pointermove', (e) => {
        if (!isDragging) return;
        const dx = e.clientX - dragStartX;
        dragStartX = e.clientX;
        dragDistance += Math.abs(dx);
        manualOffset += dx * 0.35;
      });

      window.addEventListener('pointerup', () => {
        isDragging = false;
      });
    }

    // Boucle fluide liant le scroll de la page à la rotation 3D
    const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    let ringRunning = false;
    function animateRing() {
      if (!ringRunning) return;
      const scrollAngle = reduceMotion ? 0 : -window.scrollY * 0.14;
      const targetAngle = scrollAngle + manualOffset;
      currentAngle += (targetAngle - currentAngle) * 0.08;
      renderRing();
      requestAnimationFrame(animateRing);
    }
    if ('IntersectionObserver' in window && ringViewport) {
      new IntersectionObserver((entries) => {
        entries.forEach((en) => {
          if (en.isIntersecting && !ringRunning) { ringRunning = true; requestAnimationFrame(animateRing); }
          else if (!en.isIntersecting) { ringRunning = false; }
        });
      }).observe(ringViewport);
    } else {
      ringRunning = true;
      requestAnimationFrame(animateRing);
    }
  }

  // 6. Modale Aperçu Projet (au clic sur une carte de l'anneau)
  const projectModal = document.getElementById('projectModal');
  const pmClose = document.getElementById('pmClose');
  const pmTitle = document.getElementById('pmTitle');
  const pmTag = document.getElementById('pmTag');
  const pmLoc = document.getElementById('pmLoc');
  const pmDesc = document.getElementById('pmDesc');
  const pmFeatures = document.getElementById('pmFeatures');
  const pmBanner = document.getElementById('pmBanner');
  const pmCta = document.getElementById('pmCta');

  const closeProjectModal = () => {
    if (!projectModal) return;
    projectModal.classList.remove('open');
    projectModal.setAttribute('aria-hidden', 'true');
  };

  ringCards.forEach((card) => {
    card.setAttribute('tabindex', '0');
    card.setAttribute('role', 'button');
    card.addEventListener('keydown', (e) => {
      if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); card.click(); }
    });
    card.addEventListener('click', () => {
      if (dragDistance > 8) return; // Ignore si l'utilisateur était en train de glisser
      if (card.dataset.slot) {
        if (contactSection) contactSection.scrollIntoView({ behavior: 'smooth' });
        return;
      }
      if (!projectModal) return;

      const title = card.dataset.title || '';
      const tag = card.dataset.tag || '';
      const loc = card.dataset.location || '';
      const desc = card.dataset.desc || '';
      const features = (card.dataset.features || '').split(',');
      const accent = card.dataset.accent || '#FF3D00';

      pmTitle.textContent = title;
      pmTag.textContent = tag;
      pmLoc.textContent = loc;
      pmDesc.textContent = desc;
      pmBanner.style.background = `linear-gradient(135deg, #16110F 0%, ${accent} 140%)`;

      pmFeatures.innerHTML = '';
      features.forEach((feat) => {
        const clean = feat.trim();
        if (clean) {
          const li = document.createElement('li');
          li.textContent = clean;
          pmFeatures.appendChild(li);
        }
      });

      projectModal.classList.add('open');
      projectModal.setAttribute('aria-hidden', 'false');
      if (pmClose) pmClose.focus();
    });
  });

  if (pmClose) pmClose.addEventListener('click', closeProjectModal);
  if (projectModal) {
    projectModal.addEventListener('click', (e) => {
      if (e.target === projectModal) closeProjectModal();
    });
  }
  if (pmCta && contactSection && contactMessage) {
    pmCta.addEventListener('click', () => {
      const chosenProject = pmTitle ? pmTitle.textContent : '';
      closeProjectModal();
      contactMessage.value = `Bonjour, je souhaite un site dans l'esprit du projet "${chosenProject}".`;
      contactSection.scrollIntoView({ behavior: 'smooth' });
    });
  }

  // Touche Échap : ferme la modale projet et le menu
  document.addEventListener('keydown', (e) => {
    if (e.key !== 'Escape') return;
    closeProjectModal();
    toggleDrawer(false);
  });

  // Curseur personnalisé (souris uniquement, pas sur tactile)
  if (window.matchMedia('(hover: hover) and (pointer: fine)').matches) {
    const dot = document.createElement('div');
    const ring = document.createElement('div');
    const label = document.createElement('span');
    dot.className = 'cursor-dot';
    ring.className = 'cursor-ring';
    ring.appendChild(label);
    document.body.append(ring, dot);
    document.documentElement.classList.add('has-cursor');

    let mx = -100, my = -100, rx = -100, ry = -100;
    window.addEventListener('pointermove', (e) => {
      mx = e.clientX;
      my = e.clientY;
      dot.style.transform = `translate3d(${mx}px, ${my}px, 0)`;
      dot.classList.add('on');
      ring.classList.add('on');
    }, { passive: true });
    document.documentElement.addEventListener('mouseleave', () => {
      dot.classList.remove('on');
      ring.classList.remove('on');
    });

    (function followCursor() {
      rx += (mx - rx) * 0.18;
      ry += (my - ry) * 0.18;
      ring.style.transform = `translate3d(${rx.toFixed(1)}px, ${ry.toFixed(1)}px, 0)`;
      requestAnimationFrame(followCursor);
    })();

    const labels = { view: 'VOIR', cta: 'PARLER', drag: 'GLISSER' };
    document.addEventListener('pointerover', (e) => {
      const t = e.target;
      if (!(t instanceof Element)) return;
      const card = t.closest('.ring-card');
      let state = '';
      if (t.closest('input, textarea, select')) state = 'field';
      else if (card && card.style.pointerEvents !== 'none') state = card.dataset.slot ? 'cta' : 'view';
      else if (t.closest('a, button, summary, label')) state = 'link';
      else if (t.closest('#ringViewport')) state = 'drag';
      ring.dataset.state = state;
      dot.classList.toggle('off', state === 'field');
      label.textContent = labels[state] || '';
    });
  }

  // Lueur qui suit la souris sur les cartes
  document.querySelectorAll('.bento-card, .step-item, .cmp-card').forEach((el) => {
    el.addEventListener('pointermove', (e) => {
      const r = el.getBoundingClientRect();
      el.style.setProperty('--mx', (e.clientX - r.left) + 'px');
      el.style.setProperty('--my', (e.clientY - r.top) + 'px');
    });
  });

  // 7. Modale Cookies (Vos préférences de suivi)
  const STORAGE_KEY = 'lorano_cookie_consent';
  const cookieOverlay = document.getElementById('cookieOverlay');
  const cookieDetails = document.getElementById('cookieDetails');
  const ckCustomize = document.getElementById('ckCustomize');
  const ckSaveCustom = document.getElementById('ckSaveCustom');
  const ckRejectAll = document.getElementById('ckRejectAll');
  const ckAcceptAll = document.getElementById('ckAcceptAll');
  const toggleAudience = document.getElementById('toggleAudience');
  const toggleAds = document.getElementById('toggleAds');
  const openCookieModalBtn = document.getElementById('openCookieModal');

  const showCookieBanner = (expanded = false) => {
    if (!cookieOverlay) return;
    cookieOverlay.classList.add('visible');
    cookieOverlay.setAttribute('aria-hidden', 'false');
    if (cookieDetails && ckCustomize && ckSaveCustom) {
      cookieDetails.hidden = !expanded;
      ckCustomize.hidden = expanded;
      ckSaveCustom.hidden = !expanded;
    }
  };

  const saveConsent = (prefs) => {
    localStorage.setItem(
      STORAGE_KEY,
      JSON.stringify({
        necessary: true,
        audience: Boolean(prefs.audience),
        ads: Boolean(prefs.ads),
        updatedAt: new Date().toISOString()
      })
    );
    if (cookieOverlay) {
      cookieOverlay.classList.remove('visible');
      cookieOverlay.setAttribute('aria-hidden', 'true');
    }
  };

  // Vérifie si un choix existe déjà
  const savedRaw = localStorage.getItem(STORAGE_KEY);
  if (!savedRaw) {
    setTimeout(() => showCookieBanner(false), 600);
  } else {
    try {
      const parsed = JSON.parse(savedRaw);
      if (toggleAudience) toggleAudience.checked = Boolean(parsed.audience);
      if (toggleAds) toggleAds.checked = Boolean(parsed.ads);
    } catch (_) {
      showCookieBanner(false);
    }
  }

  if (ckCustomize) {
    ckCustomize.addEventListener('click', () => showCookieBanner(true));
  }
  if (ckRejectAll) {
    ckRejectAll.addEventListener('click', () => {
      if (toggleAudience) toggleAudience.checked = false;
      if (toggleAds) toggleAds.checked = false;
      saveConsent({ audience: false, ads: false });
    });
  }
  if (ckAcceptAll) {
    ckAcceptAll.addEventListener('click', () => {
      if (toggleAudience) toggleAudience.checked = true;
      if (toggleAds) toggleAds.checked = true;
      saveConsent({ audience: true, ads: true });
    });
  }
  if (ckSaveCustom) {
    ckSaveCustom.addEventListener('click', () => {
      saveConsent({
        audience: toggleAudience ? toggleAudience.checked : false,
        ads: toggleAds ? toggleAds.checked : false
      });
    });
  }
  if (openCookieModalBtn) {
    openCookieModalBtn.addEventListener('click', () => showCookieBanner(true));
  }

  // 8. Envoi du formulaire vers Google Sheets + Gmail
  const form = document.getElementById('contactForm');
  const statusEl = document.getElementById('formStatus');
  const SCRIPT_URL = 'https://script.google.com/macros/s/AKfycbwL1DSSa_FFSlB-V5Va9P53T-vNlbRSYAXAfIVjJ_i2Nr4lwxyvu6mSHPDMZnzyIMEH6Q/exec';

  if (form && statusEl) {
    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      if (form.website && form.website.value) return; // anti-spam (champ piège)
      const submitBtn = form.querySelector('button[type="submit"]');
      const nom = form.nom.value.trim();
      const email = form.email.value.trim();
      const besoin = form.besoin.options[form.besoin.selectedIndex].text;
      const message = form.message.value.trim();

      if (!nom || !email || !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) {
        statusEl.style.color = '#FF5722';
        statusEl.textContent = 'Merci d’indiquer votre nom et une adresse e-mail valide.';
        return;
      }

      submitBtn.disabled = true;
      submitBtn.textContent = 'ENVOI EN COURS...';
      statusEl.style.color = '#A69F98';
      statusEl.textContent = '';

      try {
        await fetch(SCRIPT_URL, {
          method: 'POST',
          mode: 'no-cors',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ nom, email, besoin, message })
        });

        statusEl.style.color = '#B8D358';
        statusEl.textContent = `Merci ${nom} ! Votre demande est enregistrée (un e-mail de confirmation vient de vous être envoyé).`;
        form.reset();
      } catch (error) {
        statusEl.style.color = '#FF5722';
        statusEl.textContent = 'Une erreur est survenue. Écrivez-nous directement à contact@lorano.fr.';
      } finally {
        submitBtn.disabled = false;
        submitBtn.textContent = 'ENVOYER MA DEMANDE →';
      }
    });
  }
});
