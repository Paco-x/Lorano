// Cabinet Lauzière & Barrère — site de démonstration (Lorano)
(function () {
  'use strict';
  var root = document.documentElement;

  // En-tête : ombre au scroll
  var header = document.querySelector('.site-header');
  var onScroll = function () { if (header) header.classList.toggle('scrolled', window.scrollY > 8); };
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });

  // Menu mobile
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

  // Formulaire de contact (démonstration : rien n'est envoyé)
  var form = document.getElementById('rdv');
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
      msg.textContent = 'Merci ! Ceci est un site de démonstration : aucun message n’a été envoyé. Sur un vrai site, votre demande serait transmise au cabinet et vous recevriez une confirmation sous 48 h ouvrées.';
      form.reset();
      msg.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    });
  }
})();
