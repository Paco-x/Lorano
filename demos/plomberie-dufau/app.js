// Dufau Plomberie & Chauffage — site de démonstration (Lorano)
(function () {
  'use strict';
  var root = document.documentElement;

  // En-tête : filet au scroll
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
    window.addEventListener('resize', function () { if (window.innerWidth > 860) setMenu(false); });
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

  // Compteurs animés (chiffres clés)
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var counters = document.querySelectorAll('[data-count]');
  var runCount = function (el) {
    var end = parseFloat(el.getAttribute('data-count'));
    var suffix = el.getAttribute('data-suffix') || '';
    if (reduce) { el.textContent = end + suffix; return; }
    var t0 = null;
    var step = function (t) {
      if (t0 === null) t0 = t;
      var p = Math.min(1, (t - t0) / 1200);
      var v = Math.round(end * (1 - Math.pow(1 - p, 3)));
      el.textContent = v + suffix;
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

  // Formulaire de contact (démonstration : rien n'est envoyé)
  var form = document.getElementById('contact-form');
  if (form) {
    var msg = document.getElementById('form-msg');
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var ok = form.checkValidity();
      msg.className = 'form-msg show' + (ok ? '' : ' err');
      if (!ok) {
        msg.textContent = 'Merci de remplir les champs obligatoires et de cocher la case de consentement.';
        form.reportValidity();
        return;
      }
      msg.textContent = 'Merci ! Ceci est un site de démonstration : aucun message n’a été envoyé. Sur un vrai site, votre demande arriverait directement chez l’artisan et vous recevriez une confirmation par e-mail.';
      form.reset();
      msg.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    });
  }

  // ---------- Devis en ligne : tunnel en 4 étapes ----------
  var quiz = document.getElementById('quiz');
  if (!quiz) return;

  var TYPES = {
    depannage: { label: 'Dépannage / fuite', min: 90, max: 350, note: 'Déplacement et première demi-heure inclus ; pièces en sus selon la panne.' },
    chaudiere: { label: 'Chaudière ou chauffage', min: 3500, max: 7500, note: 'Remplacement d’une chaudière gaz à condensation, pose et mise en service comprises.' },
    pac: { label: 'Pompe à chaleur', min: 11000, max: 17000, note: 'Avant déduction des aides éventuelles (MaPrimeRénov’, CEE) selon votre situation.' },
    sdb: { label: 'Salle de bain', min: 6000, max: 14000, note: 'Rénovation complète : dépose, plomberie, pose des équipements, hors carrelage haut de gamme.' },
    entretien: { label: 'Entretien annuel', min: 120, max: 180, note: 'Visite d’entretien avec attestation ; tarif dégressif avec un contrat.' },
    autre: { label: 'Autre besoin', min: 0, max: 0, note: 'Nous vous recontactons pour cadrer le besoin ; une visite peut être nécessaire.' }
  };
  var DELAIS = { urgent: 'Urgent (sous 24 h)', semaine: 'Cette semaine', mois: 'Dans le mois', projet: 'Projet à planifier' };
  var LOGEMENTS = { maison: 'Maison', appartement: 'Appartement', local: 'Local professionnel' };
  var AGES = { recent: 'Après 2005', ancien: 'Avant 2005' };

  var steps = [].slice.call(quiz.querySelectorAll('.qstep'));
  var fill = document.getElementById('qfill');
  var count = document.getElementById('qcount');
  var back = document.getElementById('qback');
  var next = document.getElementById('qnext');
  var err = document.getElementById('qerr');
  var result = document.getElementById('qresult');
  var wrapper = document.getElementById('qwrap');
  var cur = 0;

  var fmt = function (n) { return n.toString().replace(/\B(?=(\d{3})+(?!\d))/g, ' '); };
  var val = function (name) { var c = quiz.querySelector('input[name="' + name + '"]:checked'); return c ? c.value : ''; };
  var esc = function (s) { return String(s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };

  var show = function (i) {
    cur = i;
    steps.forEach(function (s, k) { s.classList.toggle('on', k === i); });
    fill.style.width = ((i + 1) / steps.length * 100) + '%';
    count.textContent = 'Étape ' + (i + 1) + ' sur ' + steps.length;
    back.hidden = i === 0;
    next.querySelector('span').textContent = i === steps.length - 1 ? 'Obtenir mon estimation' : 'Continuer';
    err.textContent = '';
    var first = steps[i].querySelector('input:checked, input, select, textarea');
    if (first && i > 0 && window.innerWidth > 860) { try { first.focus({ preventScroll: true }); } catch (e) { first.focus(); } }
  };

  var validate = function (i) {
    if (i === 0 && !val('type')) return 'Choisissez le type de besoin pour continuer.';
    if (i === 1 && (!val('logement') || !val('age'))) return 'Indiquez le type de logement et son ancienneté.';
    if (i === 2 && !val('delai')) return 'Indiquez dans quel délai vous souhaitez intervenir.';
    if (i === 3) {
      var f = steps[3];
      var inputs = [].slice.call(f.querySelectorAll('input[required], select[required], textarea[required]'));
      for (var k = 0; k < inputs.length; k++) {
        if (!inputs[k].checkValidity()) { inputs[k].focus(); return inputs[k].type === 'checkbox' ? 'Merci de cocher la case de consentement.' : 'Vérifiez le champ « ' + (inputs[k].getAttribute('data-label') || 'obligatoire') + ' ».'; }
      }
    }
    return '';
  };

  var finish = function () {
    var t = TYPES[val('type')];
    var log = val('logement'), age = val('age');
    var min = t.min, max = t.max;
    if (max) {
      var k = 1;
      if (log === 'maison' && (val('type') === 'chaudiere' || val('type') === 'pac' || val('type') === 'sdb')) k = 1.12;
      if (log === 'appartement') k = 0.94;
      if (age === 'ancien' && val('type') !== 'depannage' && val('type') !== 'entretien') k *= 1.06;
      min = Math.round(min * k / 10) * 10;
      max = Math.round(max * k / 10) * 10;
    }
    var prenom = esc(document.getElementById('q-prenom').value.trim());
    var commune = esc(document.getElementById('q-commune').value.trim());
    var range = max ? ('De ' + fmt(min) + ' € à ' + fmt(max) + ' € TTC') : 'Sur visite';
    var urgent = val('delai') === 'urgent';
    result.innerHTML =
      '<span class="eyebrow">Votre demande est enregistrée</span>' +
      '<h2 style="margin-top:.8rem">Merci' + (prenom ? ' ' + prenom : '') + ', c’est noté.</h2>' +
      '<p class="lead">' + (urgent ? 'Votre demande est marquée urgente : un technicien vous rappelle dans les 30 minutes (aux horaires d’ouverture).' : 'Un conseiller vous rappelle sous 24 h ouvrées pour confirmer et fixer une visite si nécessaire.') + '</p>' +
      '<div class="estim"><small>Estimation indicative</small><strong>' + range + '</strong><p>' + esc(t.note) + ' Estimation fictive, calculée par ce site de démonstration : le prix réel est confirmé après visite.</p></div>' +
      '<dl class="recap">' +
      '<div><dt>Besoin</dt><dd>' + esc(t.label) + '</dd></div>' +
      '<div><dt>Logement</dt><dd>' + esc(LOGEMENTS[log]) + ' · ' + esc(AGES[age]) + '</dd></div>' +
      '<div><dt>Délai</dt><dd>' + esc(DELAIS[val('delai')]) + '</dd></div>' +
      (commune ? '<div><dt>Commune</dt><dd>' + commune + '</dd></div>' : '') +
      '</dl>' +
      '<div class="mail"><div class="mh">Aperçu · e-mail de confirmation envoyé automatiquement</div>' +
      '<p><strong>Objet : Votre demande de devis — Dufau Plomberie &amp; Chauffage</strong></p>' +
      '<p>Bonjour' + (prenom ? ' ' + prenom : '') + ',</p>' +
      '<p>Nous avons bien reçu votre demande (' + esc(t.label.toLowerCase()) + '). ' + (urgent ? 'Un technicien vous appelle très vite.' : 'Nous vous rappelons sous 24 h ouvrées.') + '</p>' +
      '<p>À bientôt,<br>L’équipe Dufau</p></div>' +
      '<p class="note" style="margin-top:1.2rem"><strong>Site de démonstration :</strong> aucune donnée n’a été envoyée ni enregistrée. Sur un vrai site, la demande arriverait dans un tableau de suivi, avec cet e-mail au client et une alerte à l’artisan.</p>' +
      '<div style="display:flex;gap:.8rem;flex-wrap:wrap;margin-top:1.4rem"><a class="btn" href="index.html"><span>Retour à l’accueil</span><span class="arr" aria-hidden="true">→</span></a><button type="button" class="btn dark" id="qagain"><span>Nouvelle demande</span></button></div>';
    wrapper.hidden = true;
    quiz.querySelector('.qbar').hidden = true;
    result.classList.add('on');
    result.setAttribute('tabindex', '-1');
    result.focus({ preventScroll: true });
    quiz.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' });
    document.getElementById('qagain').addEventListener('click', function () {
      quiz.querySelector('form').reset();
      [].forEach.call(quiz.querySelectorAll('.opt'), function (o) { o.classList.remove('sel'); });
      result.classList.remove('on'); result.innerHTML = '';
      wrapper.hidden = false; quiz.querySelector('.qbar').hidden = false; show(0);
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
      // Étapes à choix unique : on avance automatiquement
      if (cur === 0 || cur === 2) { setTimeout(function () { if (!validate(cur)) show(cur + 1); }, 220); }
    }
  });

  // Pré-sélection depuis un lien (?type=pac) : le besoin est déjà choisi, on passe à l'étape suivante
  var m = /[?&]type=([a-z]+)/.exec(window.location.search);
  var pre = false;
  if (m && TYPES[m[1]]) {
    var r = quiz.querySelector('input[name="type"][value="' + m[1] + '"]');
    if (r) { r.checked = true; r.closest('.opt').classList.add('sel'); pre = true; }
  }
  show(pre ? 1 : 0);
})();
