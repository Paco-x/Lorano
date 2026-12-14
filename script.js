document.addEventListener('DOMContentLoaded', () => {
  // 1. Navbar au scroll
  // Lueur globale qui suit la souris même hors des cartes
  if (
    window.matchMedia('(hover: hover) and (pointer: fine)').matches &&
    !window.matchMedia('(prefers-reduced-motion: reduce)').matches
  ) {
    const glow = document.createElement('div');
    glow.className = 'page-glow';
    glow.setAttribute('aria-hidden', 'true');
    document.body.prepend(glow);
    document.body.classList.add('has-page-glow');

    let targetX = window.innerWidth * 0.5;
    let targetY = window.innerHeight * 0.25;
    let curX = targetX;
    let curY = targetY;
    let rafId = null;

    const stepGlow = () => {
      curX += (targetX - curX) * 0.16;
      curY += (targetY - curY) * 0.16;
      glow.style.setProperty('--gx', `${curX.toFixed(1)}px`);
      glow.style.setProperty('--gy', `${curY.toFixed(1)}px`);

      if (Math.abs(targetX - curX) > 0.4 || Math.abs(targetY - curY) > 0.4) {
        rafId = requestAnimationFrame(stepGlow);
      } else {
        rafId = null;
      }
    };

    window.addEventListener(
      'pointermove',
      (e) => {
        targetX = e.clientX;
        targetY = e.clientY;
        if (!rafId) rafId = requestAnimationFrame(stepGlow);
      },
      { passive: true }
    );
  }
  const navbar = document.querySelector('.navbar');
  const handleNavbar = () => {
    if (navbar) navbar.classList.toggle('scrolled', window.scrollY > 24);
  };
  handleNavbar();
  window.addEventListener('scroll', handleNavbar, { passive: true });

  // 1b. Barre de progression + bouton « Devis gratuit » flottant (mobile)
  const progressEl = document.getElementById('scrollProgress');
  const stickyCta = document.getElementById('stickyCta');
  const heroEl = document.getElementById('hero');
  const contactEl = document.getElementById('contact');
  let contactInView = false;
  let progTicking = false;
  const updateProgress = () => {
    progTicking = false;
    const max = document.documentElement.scrollHeight - window.innerHeight;
    const p = max > 0 ? Math.min(1, Math.max(0, window.scrollY / max)) : 0;
    if (progressEl) progressEl.style.transform = 'scaleX(' + p.toFixed(4) + ')';
    if (stickyCta) {
      const past = window.scrollY > (heroEl ? heroEl.offsetHeight * 0.6 : 400);
      stickyCta.classList.toggle('show', past && !contactInView);
    }
  };
  window.addEventListener('scroll', () => {
    if (!progTicking) { progTicking = true; requestAnimationFrame(updateProgress); }
  }, { passive: true });
  window.addEventListener('resize', updateProgress);
  if (contactEl && 'IntersectionObserver' in window) {
    new IntersectionObserver((entries) => {
      contactInView = entries[0].isIntersecting;
      updateProgress();
    }, { threshold: 0.15 }).observe(contactEl);
  }
  updateProgress();

  // 1c. Titre du hero : les mots montent un à un
  const heroTitle = document.querySelector('.hero-title');
  if (heroTitle && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    const label = heroTitle.textContent.trim().replace(/\s+/g, ' ');
    heroTitle.setAttribute('aria-label', label);
    heroTitle.classList.remove('reveal-up');
    heroTitle.classList.add('split');
    heroTitle.innerHTML = label.split(' ').map((w, i) =>
      '<span class="w" aria-hidden="true" style="--wi:' + i + '"><span>' + w + '</span></span>'
    ).join(' ');
  }

  // 1d. Boutons « magnétiques » (souris uniquement)
  if (
    window.matchMedia('(hover: hover) and (pointer: fine)').matches &&
    !window.matchMedia('(prefers-reduced-motion: reduce)').matches
  ) {
    document.querySelectorAll('.magnetic').forEach((el) => {
      el.addEventListener('pointermove', (e) => {
        const r = el.getBoundingClientRect();
        const x = (e.clientX - (r.left + r.width / 2)) * 0.22;
        const y = (e.clientY - (r.top + r.height / 2)) * 0.32;
        el.style.setProperty('--tx', x.toFixed(1) + 'px');
        el.style.setProperty('--ty', y.toFixed(1) + 'px');
      });
      el.addEventListener('pointerleave', () => {
        el.style.setProperty('--tx', '0px');
        el.style.setProperty('--ty', '0px');
      });
    });
  }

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

  // Assistant IA du hero : appelle /api/chat (Cloudflare Workers AI) et, à défaut, répond avec une FAQ locale
  const chatPanel = document.getElementById('heroChat');
  const chatLog = document.getElementById('chatLog');
  const chips = document.querySelectorAll('#chatChips .chip');
  const convo = [];
  let chatBusy = false;

  const RULES = [
    { k: ['prix', 'tarif', 'cout', 'budget', 'combien coute', 'cher', 'euro'], a: 'Chaque projet fait l’objet d’un devis gratuit et détaillé sous 24 h ouvrées, selon le nombre de pages et vos objectifs, sans frais cachés. Le plus simple : remplir le formulaire plus bas.' },
    { k: ['delai', 'combien de temps', 'duree', 'semaine', 'long'], a: 'Comptez entre 2 et 5 semaines selon le nombre de pages et d’automatisations. Le planning précis est fixé dès le devis.' },
    { k: ['automatis', 'zero saisie', 'relance', 'crm', 'e-mail auto', 'email auto'], a: 'On relie votre site à vos e-mails et à votre outil de suivi : quand un client remplit le formulaire, sa demande est enregistrée, il reçoit une confirmation et vous êtes prévenu, sans rien saisir à la main.' },
    { k: ['boutique', 'e-commerce', 'ecommerce', 'vendre en ligne', 'panier', 'paiement'], a: 'Non, Lorano se consacre aux sites vitrines (avec SEO et automatisations) : présenter votre activité, rassurer vos futurs clients et générer des demandes de contact ou de devis.' },
    { k: ['seo', 'google', 'referencement', 'visibilite'], a: 'Oui : structure optimisée, chargement rapide, compatibilité mobile et mise en place pour que Google indexe bien votre site, avec un accent sur le référencement local.' },
    { k: ['ou ', 'landes', 'aquitaine', 'zone', 'distance', 'bordeaux', 'local'], a: 'Lorano est basé dans les Landes, en Aquitaine. On accompagne des entreprises locales et des clients partout en France, à distance.' },
    { k: ['apres', 'maintenance', 'suivi', 'hebergement', 'mise a jour'], a: 'Après la mise en ligne, on reste votre interlocuteur : hébergement, sécurité, corrections, nouvelles pages et mises à jour.' },
    { k: ['exemple', 'projet', 'demo', 'portfolio', 'reference', 'realis'], a: 'Dans la section portfolio, des démos de sites conçues par Lorano. Ce sont des concepts, pas des clients.' },
    { k: ['contact', 'rendez', 'appel', 'joindre', 'mail', 'devis', 'parler'], a: 'Le plus simple : remplir le formulaire plus bas ou écrire à contact@lorano.fr. Réponse sous 24 h ouvrées.' },
    { k: ['bonjour', 'salut', 'hello', 'coucou'], a: 'Bonjour ! Je suis l’assistant de Lorano. Posez-moi vos questions sur votre site vitrine, le SEO et les automatisations.' },
    { k: ['faites', 'faire', 'service', 'site', 'vitrine', 'refonte', 'creer'], a: 'Lorano crée des sites vitrines sur mesure, codés à la main : rapides, parfaits sur mobile, bien référencés sur Google, avec des automatisations (devis, e-mails, relances). Hébergement et suivi possibles après la mise en ligne.' }
  ];
  const norm = (t) => t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '');
  const localAnswer = (q) => {
    const n = ' ' + norm(q) + ' ';
    let best = null, bestScore = 0;
    RULES.forEach((r) => {
      const score = r.k.filter((w) => n.includes(w)).length;
      if (score > bestScore) { best = r; bestScore = score; }
    });
    return best ? best.a : 'Je n’ai pas la réponse exacte, mais vous pouvez écrire à contact@lorano.fr ou utiliser le formulaire plus bas : réponse sous 24 h ouvrées.';
  };

  const addMsg = (role, text) => {
    const el = document.createElement('div');
    el.className = 'msg ' + role;
    el.textContent = text;
    chatLog.appendChild(el);
    chatLog.scrollTop = chatLog.scrollHeight;
    return el;
  };

  const ask = async (question) => {
    const q = question.trim();
    if (!q || chatBusy || !chatPanel) return;
    chatBusy = true;
    chatPanel.hidden = false;
    addMsg('user', q);
    convo.push({ role: 'user', content: q });
    const typing = document.createElement('div');
    typing.className = 'msg bot typing';
    typing.innerHTML = '<i></i><i></i><i></i>';
    chatLog.appendChild(typing);
    chatLog.scrollTop = chatLog.scrollHeight;

    let reply = '';
    try {
      const r = await fetch('/api/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ messages: convo.slice(-8) })
      });
      if (!r.ok) throw new Error('api');
      const data = await r.json();
      reply = (data.reply || '').trim();
      if (!reply) throw new Error('empty');
    } catch (_) {
      await new Promise((res) => setTimeout(res, 700));
      reply = localAnswer(q);
    }
    typing.remove();
    addMsg('bot', reply);
    convo.push({ role: 'assistant', content: reply });
    chatBusy = false;
  };

  if (heroPromptForm && heroPromptInput) {
    heroPromptForm.addEventListener('submit', (e) => {
      e.preventDefault();
      const text = heroPromptInput.value;
      heroPromptInput.value = '';
      ask(text);
    });
  }
  chips.forEach((chip) => chip.addEventListener('click', () => ask(chip.textContent)));

  // Clic sur le logo : recharge le site depuis le haut
  document.querySelectorAll('.studio-logo').forEach((logo) => {
    logo.addEventListener('click', (e) => {
      e.preventDefault();
      if ('scrollRestoration' in history) history.scrollRestoration = 'manual';
      history.replaceState(null, '', location.pathname);
      window.scrollTo(0, 0);
      location.reload();
    });
  });

  // 4. Révélation au scroll
  const revealElements = document.querySelectorAll('.reveal-scroll, .wax-drop, .mega');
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

  // 4b. Planche d'objets : les dessins se tracent avec le scroll (transition hero → projets)
  const platesRow = document.getElementById('platesRow');
  if (platesRow) {
    const plates = [...platesRow.querySelectorAll('.plate')];
    const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    let visible = false;
    let ticking = false;
    const clamp01 = (v) => Math.max(0, Math.min(1, v));
    const update = () => {
      ticking = false;
      const vh = window.innerHeight;
      const top = platesRow.getBoundingClientRect().top;
      // 0 quand la planche entre par le bas, 1 quand elle atteint ~45 % de l'écran
      const base = clamp01((vh * 0.95 - top) / (vh * 0.5));
      plates.forEach((p, i) => {
        const d = clamp01(base * 1.6 - i * 0.15);
        p.style.setProperty('--draw', d.toFixed(3));
      });
    };
    const request = () => { if (!ticking) { ticking = true; requestAnimationFrame(update); } };
    if (reduce) {
      plates.forEach((p) => p.style.setProperty('--draw', '1'));
    } else {
      new IntersectionObserver((entries) => {
        visible = entries[0].isIntersecting;
        if (visible) request();
      }, { rootMargin: '10% 0px' }).observe(platesRow);
      window.addEventListener('scroll', () => { if (visible) request(); }, { passive: true });
      window.addEventListener('resize', request);
      update();
    }
  }

  // 5. Anneau 3D de projets (tourne avec le scroll + drag + clic modale)
  const ringViewport = document.getElementById('ringViewport');
  const ringSpinner = document.getElementById('ringSpinner');
  // Chaque projet apparaît deux fois sur l'orbite (les copies sont décoratives). Mettre false pour désactiver.
  const RING_DUPLICATES = true;
  if (RING_DUPLICATES && ringSpinner && window.innerWidth >= 700) { // pas de copies sur petit écran
    Array.from(ringSpinner.querySelectorAll('.ring-card')).forEach((card) => {
      const copy = card.cloneNode(true);
      copy.setAttribute('aria-hidden', 'true');
      copy.dataset.clone = '1';
      ringSpinner.appendChild(copy);
    });
  }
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
      const d = (1 + c) / 2; // 1 = devant, 0 = au fond
      const x = Math.sin(th) * ringRx;
      const y = c * ringRy;
      const sc = 0.52 + 0.48 * d;
      card.style.transform = `translate3d(${x.toFixed(1)}px, ${y.toFixed(1)}px, 0) scale(${sc.toFixed(3)})`;
      card.style.opacity = (0.12 + 0.88 * Math.pow(d, 1.5)).toFixed(3);
      card.style.filter = `blur(${((1 - d) * 2.5).toFixed(1)}px)`;
      card.style.zIndex = String(Math.round(d * 100));
      card.style.pointerEvents = d > 0.3 ? 'auto' : 'none';
    });
  };

  const layoutRing = () => {
    const narrow = window.innerWidth < 700;
    ringRx = narrow ? window.innerWidth * 0.3 : Math.min(window.innerWidth * 0.4, 620);
    ringRy = narrow ? 80 : Math.min(window.innerWidth * 0.17, 250);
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
      const scrollAngle = reduceMotion || !ringViewport ? 0 : ringViewport.getBoundingClientRect().top * 0.14;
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
  const pmLive = document.getElementById('pmLive');

  const closeProjectModal = () => {
    if (!projectModal) return;
    projectModal.classList.remove('open');
    projectModal.setAttribute('aria-hidden', 'true');
  };

  ringCards.forEach((card) => {
    if (!card.dataset.clone) {
      card.setAttribute('tabindex', '0');
      card.setAttribute('role', 'button');
    }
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
      const shot = card.dataset.img;
      pmBanner.style.background = shot
        ? `linear-gradient(180deg, rgba(11,9,8,0.1) 30%, rgba(11,9,8,0.88) 100%), url("${shot}") center top / cover no-repeat`
        : `linear-gradient(135deg, #16110F 0%, ${accent} 140%)`;

      pmFeatures.innerHTML = '';
      features.forEach((feat) => {
        const clean = feat.trim();
        if (clean) {
          const li = document.createElement('li');
          li.textContent = clean;
          pmFeatures.appendChild(li);
        }
      });

      const liveUrl = card.dataset.url || '';
      if (pmLive) {
        if (liveUrl) {
          pmLive.href = liveUrl;
          pmLive.hidden = false;
        } else {
          pmLive.hidden = true;
        }
      }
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
        const recu = document.getElementById('waxRecu');
        if (recu) {
          recu.classList.remove('is-pressed');
          void recu.getBoundingClientRect();
          recu.classList.add('is-pressed');
          setTimeout(() => recu.classList.remove('is-pressed'), 7000);
        }
      } catch (error) {
        statusEl.style.color = '#FF5722';
        statusEl.textContent = 'Une erreur est survenue. Écrivez-nous directement à contact@lorano.fr.';
      } finally {
        submitBtn.disabled = false;
        submitBtn.textContent = 'RECEVOIR MON DEVIS GRATUIT →';
      }
    });
  }
});