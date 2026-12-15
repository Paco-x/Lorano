// Rampe — site de démonstration (Lorano). Rien n'est envoyé : tout reste dans le navigateur.
(function () {
  'use strict';
  var root = document.documentElement;
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // En-tête : ombre au scroll
  var header = document.querySelector('.site-header');
  var onScroll = function () { if (header) header.classList.toggle('scrolled', window.scrollY > 8); };
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });

  // Menu mobile (plein écran sous l'en-tête)
  var burger = document.getElementById('burger');
  var nav = document.getElementById('nav');
  var setMenu = function (open) {
    if (!burger || !nav) return;
    if (open && header) nav.style.setProperty('--nav-top', Math.round(header.getBoundingClientRect().bottom) + 'px');
    nav.classList.toggle('open', open);
    burger.setAttribute('aria-expanded', String(open));
    burger.setAttribute('aria-label', open ? 'Fermer le menu' : 'Ouvrir le menu');
    root.classList.toggle('scroll-locked', open);
  };
  if (burger && nav) {
    burger.addEventListener('click', function () { setMenu(burger.getAttribute('aria-expanded') !== 'true'); });
    nav.addEventListener('click', function (e) { if (e.target.closest('a')) setMenu(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') setMenu(false); });
    window.addEventListener('resize', function () { if (window.innerWidth > 900) setMenu(false); });
  }

  // Apparition au scroll
  var items = document.querySelectorAll('.rv');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add('in'); });
  }

  // Compteurs animés
  var counters = document.querySelectorAll('[data-count]');
  var runCount = function (el) {
    var end = parseFloat(el.getAttribute('data-count'));
    var suffix = el.getAttribute('data-suffix') || '';
    if (reduce) { el.textContent = end + suffix; return; }
    var t0 = null;
    var step = function (t) {
      if (t0 === null) t0 = t;
      var p = Math.min(1, (t - t0) / 1200);
      el.textContent = Math.round(end * (1 - Math.pow(1 - p, 3))) + suffix;
      if (p < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  };
  if ('IntersectionObserver' in window && counters.length) {
    var co = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { runCount(en.target); co.unobserve(en.target); } });
    }, { threshold: 0.6 });
    counters.forEach(function (el) { co.observe(el); });
  }

  // ---------- Test d'éligibilité : 6 questions ----------
  var quiz = document.getElementById('quiz');
  if (!quiz) return;

  var PLANS = {
    sprint: { name: 'Sprint', price: '790 €', dur: '6 semaines', text: 'Six séances pour transformer tes entretiens en offres : relecture de tes documents, deux simulations filmées, messagerie en semaine.' },
    cap: { name: 'Cap', price: '1 490 €', dur: '12 semaines', text: 'Le programme complet, de la visibilité à la signature : 12 séances, CV et profil réécrits, trois simulations, négociation de l’offre.' },
    elite: { name: 'Élite', price: '2 290 €', dur: '12 semaines + 6 mois de suivi', text: 'Le programme Cap, puis un suivi mensuel après la signature, la relecture de ton contrat et ton plan des 90 premiers jours.' }
  };
  var LABELS = {
    situation: { poste: 'En poste', recherche: 'En recherche', freelance: 'Freelance', reconversion: 'En reconversion' },
    exp: { moins1: 'Moins d’un an', '1-3': '1 à 3 ans', '3-7': '3 à 7 ans', '7plus': 'Plus de 7 ans' },
    objectif: { poste: 'Un nouveau poste', salaire: 'Un meilleur salaire', senior: 'Passer senior ou lead', freelance: 'Me lancer en freelance' },
    blocage: { cv: 'Aucune réponse aux candidatures', entretien: 'Entretiens qui n’aboutissent pas', visibilite: 'Manque de visibilité', nego: 'Négociation' },
    dispo: { moins2: 'Moins de 2 h', '2-4': '2 à 4 h', '5plus': '5 h ou plus' }
  };
  var SLOTS = ['Mardi · 18 h 00', 'Mercredi · 12 h 15', 'Jeudi · 18 h 30'];

  var steps = [].slice.call(quiz.querySelectorAll('.qstep'));
  var fill = document.getElementById('qfill');
  var count = document.getElementById('qcount');
  var back = document.getElementById('qback');
  var next = document.getElementById('qnext');
  var err = document.getElementById('qerr');
  var result = document.getElementById('qresult');
  var wrapper = document.getElementById('qwrap');
  var nav2 = quiz.querySelector('.qnav');
  var cur = 0;

  var val = function (name) { var c = quiz.querySelector('input[name="' + name + '"]:checked'); return c ? c.value : ''; };
  var esc = function (s) { return String(s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };
  var NAMES = ['situation', 'exp', 'objectif', 'blocage', 'dispo'];
  var MSG = ['Choisis ta situation pour continuer.', 'Indique ton expérience pour continuer.', 'Dis-nous ce que tu veux obtenir.', 'Choisis ce qui te bloque le plus.', 'Indique le temps dont tu disposes.'];

  var show = function (i) {
    cur = i;
    steps.forEach(function (s, k) { s.classList.toggle('on', k === i); });
    fill.style.width = ((i + 1) / steps.length * 100) + '%';
    count.textContent = 'Question ' + (i + 1) + ' sur ' + steps.length;
    back.hidden = i === 0;
    next.querySelector('span').textContent = i === steps.length - 1 ? 'Voir mon résultat' : 'Continuer';
    err.textContent = '';
    if (i === steps.length - 1 && window.innerWidth > 900) {
      var f = document.getElementById('q-prenom'); if (f) { try { f.focus({ preventScroll: true }); } catch (e) { f.focus(); } }
    }
  };

  var validate = function (i) {
    if (i < NAMES.length) return val(NAMES[i]) ? '' : MSG[i];
    var fields = [].slice.call(steps[i].querySelectorAll('input[required]'));
    for (var k = 0; k < fields.length; k++) {
      if (!fields[k].checkValidity()) {
        fields[k].focus();
        return fields[k].type === 'checkbox' ? 'Coche la case pour qu’on puisse te recontacter.' : 'Vérifie le champ « ' + (fields[k].getAttribute('data-label') || 'obligatoire') + ' ».';
      }
    }
    return '';
  };

  var choosePlan = function () {
    var q = /[?&]formule=([a-z]+)/.exec(window.location.search);
    if (q && PLANS[q[1]]) return q[1];
    var exp = val('exp'), obj = val('objectif'), blo = val('blocage');
    if ((blo === 'entretien' || blo === 'nego') && (exp === '3-7' || exp === '7plus')) return 'sprint';
    if (obj === 'senior' || obj === 'freelance') return 'elite';
    return 'cap';
  };

  var finish = function () {
    var prenom = esc(document.getElementById('q-prenom').value.trim());
    var email = esc(document.getElementById('q-email').value.trim());
    var exp = val('exp'), dispo = val('dispo');
    var ok = exp !== 'moins1' && dispo !== 'moins2';
    var html = '';
    if (ok) {
      var plan = PLANS[choosePlan()];
      html =
        '<span class="tag">Bonne nouvelle</span>' +
        '<h2>' + (prenom ? prenom + ', t' : 'T') + 'u es éligible.</h2>' +
        '<p class="res-lead">D’après tes réponses, le programme peut vraiment t’aider. Voici la formule qui te correspond le mieux.</p>' +
        '<div class="plan-box"><small>Formule conseillée</small><strong>' + plan.name + ' · ' + plan.price + '</strong><p>' + plan.dur + '. ' + plan.text + '</p></div>' +
        '<dl class="recap">' +
        '<div><dt>Situation</dt><dd>' + esc(LABELS.situation[val('situation')]) + '</dd></div>' +
        '<div><dt>Expérience</dt><dd>' + esc(LABELS.exp[exp]) + '</dd></div>' +
        '<div><dt>Objectif</dt><dd>' + esc(LABELS.objectif[val('objectif')]) + '</dd></div>' +
        '<div><dt>Blocage principal</dt><dd>' + esc(LABELS.blocage[val('blocage')]) + '</dd></div>' +
        '</dl>' +
        '<p class="slots-title">Réserve ton appel découverte gratuit (20 min, en visio) :</p>' +
        '<div class="slots" role="group" aria-label="Créneaux disponibles">' +
        SLOTS.map(function (s) { return '<button type="button" class="slot">' + s + '</button>'; }).join('') +
        '</div>' +
        '<div id="booked"></div>' +
        '<p class="note" style="margin-top:1.4rem"><strong>Site de démonstration :</strong> aucune donnée n’a été envoyée ni enregistrée. Sur un vrai site, ta demande arriverait dans un tableau de suivi et tu recevrais cet e-mail automatiquement.</p>' +
        '<div class="res-actions"><a class="btn ghost" href="tarifs.html"><span>Voir les tarifs</span><span class="arr" aria-hidden="true">→</span></a><button type="button" class="btn ghost" id="qagain"><span>Refaire le test</span><span class="arr" aria-hidden="true">↺</span></button></div>';
    } else {
      var why = exp === 'moins1'
        ? 'Avec moins d’un an d’expérience en entreprise, un coaching individuel arrive un peu tôt : tes meilleurs leviers sont tes projets et ton premier réseau.'
        : 'Avec moins de 2 heures par semaine, tu n’aurais pas le temps de mettre le plan en pratique, et ce serait dommage pour ton argent.';
      html =
        '<span class="tag no">Pas tout de suite</span>' +
        '<h2>' + (prenom ? prenom + ', ce n’est' : 'Ce n’est') + ' pas le bon moment.</h2>' +
        '<p class="res-lead">' + why + ' On préfère te le dire franchement plutôt que de te vendre quelque chose d’inutile.</p>' +
        '<div class="plan-box"><small>Ce que tu peux faire dès ce soir</small><strong>Nos conseils gratuits</strong><p>Un CV qui passe, un entretien technique préparé en deux semaines, une négociation salariale en 4 étapes.</p></div>' +
        '<div class="res-actions"><a class="btn" href="ressources.html"><span>Lire les conseils</span><span class="arr" aria-hidden="true">→</span></a><button type="button" class="btn ghost" id="qagain"><span>Refaire le test</span><span class="arr" aria-hidden="true">↺</span></button></div>' +
        '<p class="note" style="margin-top:1.4rem"><strong>Site de démonstration :</strong> aucune donnée n’a été envoyée ni enregistrée.</p>';
    }
    wrapper.hidden = true;
    nav2.hidden = true;
    err.textContent = '';
    quiz.querySelector('.qbar').hidden = true;
    result.innerHTML = html;
    result.classList.add('on');
    result.setAttribute('tabindex', '-1');
    result.focus({ preventScroll: true });
    quiz.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' });

    [].forEach.call(result.querySelectorAll('.slot'), function (b) {
      b.addEventListener('click', function () {
        [].forEach.call(result.querySelectorAll('.slot'), function (x) { x.classList.toggle('sel', x === b); });
        var slot = b.textContent;
        document.getElementById('booked').innerHTML =
          '<div class="booked"><h3>C’est noté pour ' + esc(slot) + '.</h3><p>Un e-mail de confirmation est parti à ' + (email || 'ton adresse') + ' avec le lien de la visio.</p>' +
          '<div class="mail"><div class="mh">Aperçu · e-mail de confirmation envoyé automatiquement</div>' +
          '<p><strong>Objet : Ton appel découverte avec Rampe — ' + esc(slot) + '</strong></p>' +
          '<p>Salut' + (prenom ? ' ' + prenom : '') + ',</p>' +
          '<p>Ton appel de 20 minutes est confirmé. Prépare ton CV et une annonce qui t’intéresse : on les regardera ensemble.</p>' +
          '<p>À très vite,<br>Camille</p></div></div>';
      });
    });
    var again = document.getElementById('qagain');
    if (again) again.addEventListener('click', function () {
      quiz.querySelector('form').reset();
      [].forEach.call(quiz.querySelectorAll('.opt'), function (o) { o.classList.remove('sel'); });
      result.classList.remove('on'); result.innerHTML = '';
      wrapper.hidden = false; nav2.hidden = false; quiz.querySelector('.qbar').hidden = false; show(0);
      quiz.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' });
    });
  };

  next.addEventListener('click', function () {
    var m = validate(cur);
    if (m) { err.textContent = m; return; }
    if (cur < steps.length - 1) { show(cur + 1); } else { finish(); }
  });
  back.addEventListener('click', function () { if (cur > 0) show(cur - 1); });
  quiz.querySelector('form').addEventListener('submit', function (e) { e.preventDefault(); next.click(); });
  quiz.addEventListener('change', function (e) {
    var t = e.target;
    if (t.type === 'radio') {
      [].forEach.call(quiz.querySelectorAll('input[name="' + t.name + '"]'), function (r) { r.closest('.opt').classList.toggle('sel', r.checked); });
      err.textContent = '';
      // Questions à choix unique : on avance automatiquement
      if (cur < NAMES.length) { setTimeout(function () { if (!validate(cur)) show(cur + 1); }, 240); }
    }
  });

  // Pré-sélection depuis un lien (?blocage=cv) : la réponse est déjà cochée à la question 4
  var m = /[?&]blocage=([a-z]+)/.exec(window.location.search);
  if (m && LABELS.blocage[m[1]]) {
    var r = quiz.querySelector('input[name="blocage"][value="' + m[1] + '"]');
    if (r) { r.checked = true; r.closest('.opt').classList.add('sel'); }
  }
  show(0);
})();
