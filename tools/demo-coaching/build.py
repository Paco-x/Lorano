#!/usr/bin/env python3
"""Génère le site de démonstration « Rampe — coaching carrière pour développeurs » (entreprise fictive).

Usage :  python3 tools/demo-coaching/build.py
Sortie :  demos/rampe-coaching/

Brief (méthode Lorano, voir CLAUDE.md)
- Client type : développeur ou développeuse de 24 à 38 ans, 1 à 10 ans d’expérience, bon techniquement mais
  candidatures sans réponse, entretiens qui n’aboutissent pas ou salaire qui stagne. Arrive depuis LinkedIn ou
  une recommandation, le soir, sur mobile. Veut : savoir si c’est pour lui/elle, ce que ça coûte, combien de
  temps ça prend, et être rassuré(e) (preuves, garantie). On le/la tutoie.
- Logo : une bille qui monte sur une rampe (la « rampe de lancement »), vert + lime.
- Palette (5 rôles) : fond #F2F5E9 · texte/sapin #0A2A1E · bouton principal blanc (sur fond sombre) ou sapin (sur fond clair)
  · accent 1 lime #CDF564 · accent 2 vert #1FA05B.
- Polices : Helvetica (équivalent libre Inter) + Garamond (équivalent libre EB Garamond, italique pour les mots clés).
- Conversion : un seul bouton « Découvre si tu es éligible » (tunnel en 6 questions), répété ; barre collée en bas sur mobile ;
  choix par situation ; FAQ qui répond aux objections (prix, durée, garantie) ; preuves (chiffres et avis d’exemple).
"""
import math
import os
import random
import re
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', '..', 'demos', 'rampe-coaching')

FIRM = 'Rampe'
FIRM_LONG = 'Rampe — coaching carrière pour développeurs'
PHONE = '05&nbsp;56&nbsp;00&nbsp;00&nbsp;02'
PHONE_HREF = '+33556000002'
EMAIL = 'bonjour@rampe-coaching.example'
ADDRESS = '8 cours de l’Intendance<br>33000 Bordeaux'
CTA = 'Découvre si tu es éligible'

NAV = [
    ('programme.html', 'Programme'),
    ('resultats.html', 'Résultats'),
    ('tarifs.html', 'Tarifs'),
    ('a-propos.html', 'À propos'),
    ('ressources.html', 'Ressources'),
]

# ---------- Icônes (trait 2 px) ----------
ICONS = {
    'file': '<path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h6"/>',
    'chat': '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 9h8M8 12h5"/>',
    'eye': '<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    'trend': '<path d="M3 17l6-6 4 4 8-8"/><path d="M15 7h6v6"/>',
    'check': '<path d="M5 12.5l4.500 4.500L19 7.500"/>',
    'phone': '<path d="M5 4h4l2 5-2.500 1.500a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>',
    'play': '<path d="M8 5l11 7-11 7z" fill="currentColor"/>',
    'shield': '<path d="M12 3l8 3v6c0 5-3.500 8-8 9-4.500-1-8-4-8-9V6z"/><path d="M8.500 12l2.500 2.500L16 9.500"/>',
    'cal': '<rect x="3" y="5" width="18" height="16" rx="3"/><path d="M3 10h18M8 3v4M16 3v4"/>',
    'users': '<circle cx="9" cy="8" r="3.500"/><path d="M2.500 20c0-3.500 3-6 6.500-6s6.500 2.500 6.500 6"/><path d="M16 5a3.500 3.500 0 0 1 0 7M18 14c2.500.7 4 2.800 4 6"/>',
    'code': '<path d="M8 8l-5 4 5 4M16 8l5 4-5 4M14 5l-4 14"/>',
}


def icon(name, cls='ico'):
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'


BRAND_SVG = ('<svg viewBox="0 0 32 32" fill="none" aria-hidden="true">'
             '<path d="M5 26L27 12v14z" fill="#CDF564"/><circle cx="23" cy="6.500" r="3.200" fill="#CDF564"/></svg>')

STAR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.500l2.900 6 6.600.9-4.800 4.600 1.200 6.500L12 17.400l-5.900 3.100 1.200-6.500L2.500 9.400l6.600-.9z" fill="currentColor"/></svg>'
STARS = f'<span class="stars" role="img" aria-label="5 étoiles sur 5">{STAR * 5}</span>'

# ---------- Contenus ----------
SITUATIONS = [
    ('cv', 'file', 'Je postule, personne ne répond', 'Ton CV et ton profil ne montrent pas ce que tu vaux. On les réécrit pour qu’un recruteur rappelle.'),
    ('entretien', 'chat', 'J’ai des entretiens, mais pas d’offre', 'On travaille l’entretien technique et la façon de te présenter, avec des simulations filmées.'),
    ('visibilite', 'eye', 'Je suis bon, mais invisible', 'LinkedIn, GitHub, réseau : on te rend trouvable par les recruteurs qui cherchent ton profil.'),
    ('nego', 'trend', 'Je veux gagner plus ou monter en grade', 'Négocier une offre, passer senior ou lead, ou te lancer en freelance sans casser ton tarif.'),
]

PILLARS = [
    ('01', 'Ta technique, mise en scène', 'Tu sais coder. On t’apprend à le <em>prouver</em> en 45 minutes face à quelqu’un qui ne te connaît pas.',
     ['Entretien technique : algo, live coding, conception', 'Choix des projets à montrer et de la façon de les raconter', '3 simulations filmées, avec retours détaillés']),
    ('02', 'Ta visibilité, travaillée', 'Les meilleures offres ne sont jamais publiées. On te rend <em>trouvable</em> par ceux qui recrutent.',
     ['CV et profil LinkedIn réécrits autour d’un poste visé', 'GitHub et portfolio qui parlent aux recruteurs', 'Messages types pour activer ton réseau sans te forcer']),
    ('03', 'Ta recherche, pilotée', 'Candidater au hasard fatigue. On installe un plan, des chiffres, et des <em>relances</em> qui rapportent.',
     ['Tableau de bord : candidatures, entretiens, offres', 'Ciblage des entreprises et relances au bon moment', 'Négociation chiffrée et comparaison des offres']),
]

STEPS = [
    ('Appel découverte', '20 minutes, gratuit. On regarde ta situation et on te dit honnêtement si le programme peut t’aider.'),
    ('Diagnostic et plan', 'Semaine 1 : audit de ton CV, de ton profil et de ton marché. Tu repars avec un plan sur 12 semaines.'),
    ('Coaching en tête à tête', 'Une séance en visio par semaine, des exercices courts, un suivi par messagerie entre deux séances.'),
    ('Offres et négociation', 'On compare tes offres, on négocie ensemble, puis on prépare tes 90 premiers jours.'),
]

CASES = [
    ('Nolan K.', 'Développeur back-end · 28 ans', '0 → 4', 'entretiens en 3 semaines', 'Une offre signée à +9 k€, sans passer par un cabinet.', 'N'),
    ('Inès M.', 'Développeuse front · 31 ans', '3 offres', 'en 8 semaines', 'Contactée directement par des recruteurs après la refonte de son profil.', 'I'),
    ('Karim B.', 'Full-stack · 35 ans', '+18 %', 'de salaire en passant lead', 'A négocié son passage en lead dans son entreprise, avec un plan chiffré.', 'K'),
    ('Léa D.', 'Développeuse junior · 26 ans', '9 semaines', 'pour son premier CDI', 'Reconvertie, elle a ciblé 12 entreprises au lieu d’en arroser 200.', 'L'),
    ('Thomas R.', 'DevOps en reconversion · 40 ans', '2 offres', 'à 6 semaines du début', 'A transformé 12 ans d’expérience ailleurs en atout face aux recruteurs.', 'T'),
    ('Sarah P.', 'Développeuse freelance · 33 ans', '420 → 560 €', 'de tarif journalier', 'A repositionné son offre et cessé de négocier à la baisse.', 'S'),
]

REVIEWS = [
    ('Quatre mois sans une seule réponse. Après la réécriture de mon profil et trois semaines de relances ciblées, j’avais quatre entretiens.', 'Nolan K.', 'Développeur back-end', 'N'),
    ('Les simulations filmées m’ont fait grimacer, puis tout changé. Je suis arrivée à l’entretien final avec un autre niveau d’aisance.', 'Inès M.', 'Développeuse front', 'I'),
    ('J’ai négocié +18 % sans me fâcher avec personne. Le script d’entretien salarial vaut à lui seul le prix du programme.', 'Karim B.', 'Développeur full-stack', 'K'),
]

PLANS = [
    {'id': 'sprint', 'name': 'Sprint', 'dur': '6 semaines', 'price': 790, 'tag': 'Tu as déjà des entretiens',
     'for': 'Pour transformer des entretiens en offres.',
     'items': ['6 séances individuelles en visio (45 min)', 'Relecture du CV et du profil', '2 simulations d’entretien filmées', 'Messagerie du lundi au vendredi'],
     'feat': False},
    {'id': 'cap', 'name': 'Cap', 'dur': '12 semaines', 'price': 1490, 'tag': 'Le plus choisi',
     'for': 'Le programme complet, de la visibilité à la signature.',
     'items': ['12 séances individuelles en visio (60 min)', 'CV, profil, GitHub et portfolio réécrits', '3 simulations d’entretien filmées', 'Tableau de bord de recherche', 'Négociation de l’offre, script compris'],
     'feat': True},
    {'id': 'elite', 'name': 'Élite', 'dur': '12 semaines + 6 mois', 'price': 2290, 'tag': 'Passer senior ou freelance',
     'for': 'Le programme Cap, puis un suivi après la signature.',
     'items': ['Tout le programme Cap', 'Une séance par mois pendant 6 mois', 'Relecture du contrat avant signature', 'Plan des 90 premiers jours', 'Accès au cercle des anciens'],
     'feat': False},
]

HOME_FAQ = [
    ('C’est pour moi si je n’ai que 1 ou 2 ans d’expérience ?', 'Oui, à partir d’un an de code en entreprise. Avant, on te conseille plutôt de construire des projets et on te donne des ressources gratuites. Le test d’éligibilité te le dit franchement en deux minutes.'),
    ('Combien de temps faut-il y consacrer ?', 'Compte 3 à 5 heures par semaine : une séance en visio, plus des exercices courts à faire le soir. Les séances se programment après le travail ou sur la pause déjeuner.'),
    ('Et si ça ne marche pas ?', 'Tu es remboursé(e) intégralement si, dans les 30 jours après ta première séance, tu estimes que le programme n’est pas fait pour toi. Aucune justification compliquée : un simple e-mail.'),
    ('Pourquoi payer, alors qu’il y a des tutoriels gratuits ?', 'Les tutoriels t’expliquent la théorie. Ici, quelqu’un regarde ton CV, ton profil et ta façon de répondre, et te dit précisément quoi changer. C’est ce regard extérieur qui fait gagner des mois.'),
    ('Mon employeur sera-t-il au courant ?', 'Non. Tout est confidentiel : aucun contact avec ton entreprise, ni avec les recruteurs sans ton accord. Beaucoup de personnes suivies sont en poste.'),
    ('Puis-je payer en plusieurs fois ?', 'Oui, en 3 fois sans frais pour toutes les formules (exemple de conditions). Le premier paiement n’intervient qu’après l’appel découverte.'),
]

FAQ_GROUPS = [
    ('Avant de commencer', HOME_FAQ[:1] + [
        ('Dois-je déjà avoir passé des entretiens ?', 'Non. Si tu n’en as aucun, on commence par le profil et le ciblage. Si tu en as déjà, la formule Sprint va droit à l’essentiel.'),
        ('Travaillez-vous avec tous les langages ?', 'Oui : le coaching porte sur ton positionnement, ton entretien et ta recherche, pas sur un langage. Pour l’entretien technique, on adapte les exercices à ta stack (web, mobile, données, DevOps).'),
    ] + HOME_FAQ[4:5]),
    ('Pendant le programme', [
        ('Comment se passent les séances ?', 'En visio, en tête à tête, à l’horaire que tu choisis. Chaque séance dure 45 ou 60 minutes et se termine par 2 ou 3 actions à faire avant la suivante.'),
        ('Que se passe-t-il si je rate une séance ?', 'Tu la déplaces gratuitement jusqu’à 24 heures avant. Au-delà, on la reprogramme dès que possible : le programme se prolonge d’une semaine, sans frais.'),
        HOME_FAQ[1],
    ]),
    ('Prix et garantie', [HOME_FAQ[3], HOME_FAQ[2], HOME_FAQ[5],
        ('Y a-t-il des frais cachés ?', 'Non. Le prix affiché comprend les séances, la relecture de tes documents et le suivi par messagerie. Le seul coût en plus est ton temps.')]),
]

TEAM = [
    ('Camille Arnaud', 'Coach principale', 'Ancienne lead développeuse : 11 ans de code et 6 ans à recruter des équipes. Elle a vu des centaines de CV et d’entretiens de l’autre côté de la table.', 'CA'),
    ('Hugo Vidal', 'Coach entretiens', 'Ancien recruteur tech. Il relit tes documents comme le ferait un recruteur pressé, et mène tes simulations d’entretien.', 'HV'),
]

ARTICLES = [
    {
        'slug': 'cv-developpeur-erreurs', 'title': 'CV de développeur : les 7 erreurs qui l’envoient à la corbeille',
        'date': '9 décembre 2026', 'mins': 5, 'icon': 'file',
        'excerpt': 'Un recruteur passe moins d’une minute sur un CV. Voici ce qui le fait fermer le tien, et comment le corriger.',
        'body': '''<p>Un recruteur technique reçoit des dizaines de candidatures par poste. Il ne lit pas ton CV : il le <strong>balaie</strong>, en moins d’une minute. Voici les erreurs que l’on voit le plus souvent.</p>
<h2>1. Une liste de technologies sans contexte</h2>
<p>« React, Node, Docker, AWS » ne dit rien. Qu’as-tu construit avec ? Pour quel résultat ? Remplace la liste par des réalisations : « Refonte du tunnel de paiement en React, temps de chargement divisé par deux ».</p>
<h2>2. Aucun chiffre</h2>
<p>Délais, volumes, économies, taux d’erreur : un chiffre, même approximatif, rend une mission concrète. Si tu n’en as pas, estime-le honnêtement.</p>
<h2>3. Deux pages ou plus</h2>
<p>Jusqu’à dix ans d’expérience, une page suffit. Garde ce qui sert le poste visé, supprime le reste.</p>
<h2>4. Le même CV pour toutes les annonces</h2>
<p>Reprends les mots de l’annonce dans ton résumé et mets en tête les expériences les plus proches du poste.</p>
<h2>5. Un titre vague</h2>
<p>« Développeur » ne suffit pas. « Développeur back-end Python, spécialisé dans les API à fort trafic » indique tout de suite où te classer.</p>
<h2>6. Un GitHub vide ou illisible</h2>
<p>Épingle trois dépôts soignés, avec un README clair, une capture d’écran et une façon de les lancer en une commande.</p>
<h2>7. Des fautes et une mise en page lourde</h2>
<p>Relis à voix haute, fais relire par quelqu’un d’autre, exporte en PDF. Une mise en page sobre se lit toujours mieux.</p>
<div class="callout"><strong>En résumé :</strong> un bon CV de développeur est court, chiffré et orienté vers un poste précis. Si tu postules sans réponse, c’est très souvent là que ça se joue.</div>''',
    },
    {
        'slug': 'entretien-technique-preparation', 'title': 'Entretien technique : le préparer en deux semaines',
        'date': '25 novembre 2026', 'mins': 6, 'icon': 'code',
        'excerpt': 'Un plan simple, jour après jour, pour arriver à l’entretien avec de l’aisance plutôt que du stress.',
        'body': '''<p>L’entretien technique fait peur parce qu’il mélange deux exercices : résoudre un problème <em>et</em> le raconter à voix haute. Les deux se travaillent.</p>
<h2>Semaine 1 : les bases solides</h2>
<ul><li><strong>Jours 1 à 3 :</strong> structures de données courantes (tableaux, tables de hachage, piles, arbres) et leur coût.</li>
<li><strong>Jours 4 et 5 :</strong> dix exercices de difficulté facile à moyenne, chronométrés.</li>
<li><strong>Week-end :</strong> relis tes projets et prépare deux histoires : un problème difficile résolu, un échec dont tu as appris.</li></ul>
<h2>Semaine 2 : se mettre en situation</h2>
<ul><li>Fais deux simulations avec quelqu’un d’autre, en partageant ton écran.</li>
<li>Entraîne-toi à <strong>réfléchir à voix haute</strong> : reformuler la question, annoncer ton plan, tester sur un exemple.</li>
<li>Prépare trois questions sur l’équipe, la façon de livrer et la dette technique.</li></ul>
<h2>Le jour J</h2>
<p>Dors, mange, arrive cinq minutes en avance. Si tu bloques, dis où tu en es : un recruteur préfère un raisonnement clair, même inachevé, à un silence.</p>
<div class="callout"><strong>À retenir :</strong> ce qui impressionne n’est pas la solution parfaite, c’est la clarté de ta démarche.</div>''',
    },
    {
        'slug': 'negocier-salaire-developpeur', 'title': 'Négocier son salaire de développeur en 4 étapes',
        'date': '12 novembre 2026', 'mins': 5, 'icon': 'trend',
        'excerpt': 'Une méthode calme et chiffrée pour demander plus, sans tension, à l’embauche comme en poste.',
        'body': '''<p>Négocier n’a rien d’un bras de fer : c’est une conversation préparée. Quatre étapes suffisent.</p>
<h2>1. Connaître ta valeur de marché</h2>
<p>Compare des offres équivalentes (poste, ville, taille d’entreprise, expérience). Appuie-toi sur plusieurs sources et garde une fourchette, pas un chiffre unique.</p>
<h2>2. Préparer tes arguments</h2>
<p>Liste tes résultats récents, chiffrés si possible : ce que tu as livré, économisé, amélioré. C’est ta base de discussion.</p>
<h2>3. Laisser l’autre donner un chiffre en premier</h2>
<p>À l’embauche, réponds d’abord sur le poste et tes attentes, puis donne une fourchette dont le bas te convient vraiment.</p>
<h2>4. Négocier tout le package</h2>
<p>Au-delà du fixe : variable, télétravail, congés, formation, équipement, date de révision. Parfois, c’est là que se trouve la marge.</p>
<div class="callout"><strong>À retenir :</strong> reste factuel, reste cordial, et accepte de dire « je réfléchis et je reviens vers vous ».</div>''',
    },
]

SLOTS = ['Mardi · 18 h 00', 'Mercredi · 12 h 15', 'Jeudi · 18 h 30']


# ---------- Visuels générés ----------
def stripes_svg():
    """Fond « verre cannelé » vert : bandes verticales de largeurs et de teintes variées."""
    rnd = random.Random(11)
    W, H = 1600, 900
    stops = [(0.0, (8, 52, 36)), (0.5, (31, 160, 91)), (1.0, (160, 236, 170))]

    def mix(t):
        for (a, ca), (b, cb) in zip(stops, stops[1:]):
            if t <= b:
                k = (t - a) / (b - a)
                return tuple(round(ca[i] + (cb[i] - ca[i]) * k) for i in range(3))
        return stops[-1][1]

    rects = []
    x = 0
    while x < W:
        w = rnd.randint(26, 78)
        c = x + w / 2
        t = math.exp(-(((c - W * 0.5) / (W * 0.30)) ** 2))
        t = max(0.0, min(1.0, t * 0.95 + rnd.uniform(-0.16, 0.16)))
        r, g, b = mix(t)
        rects.append(f'<rect x="{x}" width="{w + 1}" height="{H}" fill="rgb({r},{g},{b})"/>'
                     f'<rect x="{x}" width="{w + 1}" height="{H}" fill="url(#f)"/>')
        x += w
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" preserveAspectRatio="xMidYMid slice">'
            '<defs><linearGradient id="f"><stop offset="0" stop-color="#fff" stop-opacity=".20"/>'
            '<stop offset=".45" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".30"/>'
            '</linearGradient></defs>%s</svg>') % (W, H, ''.join(rects))


# ---------- Gabarits ----------
def esc_attr(s):
    return s.replace('&', '&amp;').replace('"', '&quot;')


def btn(href, label, cls='', extra=''):
    return f'<a class="btn {cls}" href="{href}"{extra}><span>{label}</span><span class="arr" aria-hidden="true">→</span></a>'


def head(title, desc, extra=''):
    return f'''<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#07251a">
  <meta name="robots" content="noindex, nofollow">
  <title>{title.replace('&', '&amp;')}</title>
  <meta name="description" content="{esc_attr(desc)}">
  <link rel="icon" href="favicon.svg" type="image/svg+xml">
  <link rel="preload" href="assets/fonts/inter-normal-400-700-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="style.css">{extra}
</head>
<body>
<a class="skip" href="#contenu">Aller au contenu</a>
<div class="demo-bar" role="note">Site de démonstration conçu par <strong>Lorano</strong> : cette entreprise est fictive. <a href="/#contact">Je veux un site comme celui-ci →</a></div>
'''


def header(active):
    links = ''
    for h, l in NAV:
        cur = ' aria-current="page"' if active == h else ''
        links += f'<a class="link" href="{h}"{cur}>{l}</a>'
    return f'''<header class="site-header">
  <div class="wrap header-in">
    <a class="brand" href="index.html" aria-label="{FIRM} — Accueil">
      <span class="brand-mark">{BRAND_SVG}</span>
      <span class="brand-text">rampe</span>
    </a>
    <nav class="nav" id="nav" aria-label="Navigation principale">
      {links}
      <a class="tel" href="tel:{PHONE_HREF}">{icon('phone')}<span>{PHONE}</span></a>
      <a class="btn sm light" href="eligibilite.html"><span>Es-tu éligible ?</span><span class="arr" aria-hidden="true">→</span></a>
    </nav>
    <button class="burger" id="burger" aria-expanded="false" aria-controls="nav" aria-label="Ouvrir le menu"><span></span><span></span><span></span></button>
  </div>
</header>
'''


def cta_band(title='Et si ton prochain poste était <em>le bon</em> ?', text='Réponds à six questions : on te dit tout de suite si le programme peut t’aider. Gratuit, sans engagement.'):
    return f'''<section class="cta-band">
  <div class="cta-bg" aria-hidden="true"></div>
  <div class="wrap cta-in rv">
    <h2>{title}</h2>
    <p>{text}</p>
    {btn('eligibilite.html', CTA, 'light big')}
    <ul class="micro"><li>Gratuit</li><li>Sans engagement</li><li>2 minutes</li></ul>
  </div>
</section>
'''


def footer():
    return f'''<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <a class="brand" href="index.html" aria-label="{FIRM} — Accueil">
          <span class="brand-mark">{BRAND_SVG}</span>
          <span class="brand-text">rampe</span>
        </a>
        <p class="foot-about">Coaching carrière pour développeurs, en visio depuis Bordeaux : CV et profil, entretiens, négociation.</p>
      </div>
      <div><h4>Le programme</h4><ul>
        <li><a href="programme.html">Programme en 12 semaines</a></li>
        <li><a href="resultats.html">Résultats</a></li>
        <li><a href="tarifs.html">Tarifs</a></li>
        <li><a href="faq.html">Questions fréquentes</a></li>
        <li><a href="eligibilite.html">Test d’éligibilité</a></li>
      </ul></div>
      <div><h4>Ressources</h4><ul>
        <li><a href="ressources.html">Tous les conseils</a></li>
        <li><a href="cv-developpeur-erreurs.html">CV : 7 erreurs à éviter</a></li>
        <li><a href="entretien-technique-preparation.html">Préparer l’entretien technique</a></li>
        <li><a href="negocier-salaire-developpeur.html">Négocier son salaire</a></li>
        <li><a href="a-propos.html">À propos</a></li>
      </ul></div>
      <div><h4>Nous joindre</h4>
        <p>{ADDRESS}</p>
        <p><a href="tel:{PHONE_HREF}">{PHONE}</a></p>
        <p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
        <p>Du lundi au vendredi, 9 h – 19 h</p>
      </div>
    </div>
    <div class="foot-bottom">
      <span>© 2026 {FIRM} — entreprise fictive · <a href="mentions-legales.html">Mentions légales</a></span>
      <span>Site de démonstration réalisé par <a href="/">Lorano</a> · <a href="/#contact">Créer le vôtre</a></span>
    </div>
  </div>
</footer>
<nav class="mbar" aria-label="Accès rapide">
  <a class="p" href="eligibilite.html"><span>{CTA}</span><span class="arr" aria-hidden="true">→</span></a>
  <a class="call" href="tel:{PHONE_HREF}" aria-label="Appeler le {PHONE}">{icon('phone')}</a>
</nav>
<script src="app.js" defer></script>
</body>
</html>
'''


def fr_typo(html):
    """Espaces insécables avant : ; ? ! € et autour des guillemets, hors balises et scripts."""
    def fix(text):
        text = re.sub(r' ([:;?!»€%])', '&nbsp;\\1', text)
        text = text.replace('« ', '«&nbsp;')
        return text
    parts = re.split(r'(<script.*?</script>|<[^>]+>)', html, flags=re.S)
    return ''.join(p if p.startswith('<') else fix(p) for p in parts)


def page(filename, title, desc, active, body, extra=''):
    html = head(title, desc, extra) + header(active) + '<main id="contenu">\n' + body + '\n</main>\n' + footer()
    html = fr_typo(html)
    with open(os.path.join(OUT, filename), 'w', encoding='utf-8') as f:
        f.write(html)


def page_hero(crumbs, eyebrow, title, lead):
    c = ' <span aria-hidden="true">/</span> '.join(crumbs)
    return f'''<section class="page-hero">
  <div class="hero-bg" aria-hidden="true"></div>
  <div class="wrap stagger">
    <nav class="crumbs" aria-label="Fil d’Ariane">{c}</nav>
    <span class="eyebrow">{eyebrow}</span>
    <h1>{title}</h1>
    <p class="lead">{lead}</p>
  </div>
</section>'''


def faq_html(items):
    return '<div class="faq">' + ''.join(
        f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in items) + '</div>'


def fmt_price(n):
    return f'{n:,}'.replace(',', '&nbsp;') + '&nbsp;€'


def plan_cards():
    out = []
    for i, p in enumerate(PLANS):
        items = ''.join(f'<li>{it}</li>' for it in p['items'])
        feat = ' feat' if p['feat'] else ''
        out.append(f'''<article class="plan{feat} rv" style="--d:{i * .08:.2f}s">
  <span class="plan-tag">{p['tag']}</span>
  <h3>{p['name']}</h3>
  <p class="plan-for">{p['for']}</p>
  <p class="plan-price"><strong>{fmt_price(p['price'])}</strong><span>{p['dur']}</span></p>
  <p class="plan-split">ou 3 × {fmt_price(round(p['price'] / 3))} sans frais</p>
  <ul class="ticks">{items}</ul>
  {btn('eligibilite.html?formule=' + p['id'], 'Choisir ' + p['name'], 'light' if p['feat'] else '')}
</article>''')
    return '<div class="plans">' + ''.join(out) + '</div>'


def case_cards(items):
    out = []
    for i, (name, role, big, small, text, ini) in enumerate(items):
        out.append(f'''<article class="case rv" style="--d:{(i % 3) * .08:.2f}s">
  <p class="case-big">{big}</p>
  <p class="case-small">{small}</p>
  <p class="case-text">{text}</p>
  <div class="who"><span class="avatar">{ini}</span><span><strong>{name}</strong><small>{role}</small></span></div>
</article>''')
    return '<div class="cases">' + ''.join(out) + '</div>'


def review_cards():
    out = []
    for i, (q, n, r, ini) in enumerate(REVIEWS):
        out.append(f'''<figure class="review rv" style="--d:{i * .08:.2f}s">
  {STARS}
  <blockquote>« {q} »</blockquote>
  <figcaption class="who"><span class="avatar">{ini}</span><span><strong>{n}</strong><small>{r}</small></span></figcaption>
</figure>''')
    return '<div class="reviews">' + ''.join(out) + '</div><p class="note">Avis rédigés pour cette démonstration, à titre d’exemple.</p>'


def post_cards(items):
    out = []
    for i, a in enumerate(items):
        out.append(f'''<a class="post rv" href="{a['slug']}.html" style="--d:{i * .08:.2f}s">
  <span class="post-ico">{icon(a['icon'])}</span>
  <span class="post-meta">{a['date']} · {a['mins']} min de lecture</span>
  <h3>{a['title']}</h3>
  <p>{a['excerpt']}</p>
  <span class="textlink">Lire l’article →</span>
</a>''')
    return '<div class="posts">' + ''.join(out) + '</div>'


# ---------- Pages ----------
def hero_widgets():
    bars = ''.join(f'<i style="--h:{h}%;--i:{i}"></i>' for i, h in enumerate([35, 60, 85, 45, 70, 95, 55, 80, 40, 65, 90, 50, 75, 35, 60, 45]))
    return f'''<div class="hero-stage" aria-hidden="false">
    <div class="dash" role="img" aria-label="Aperçu du tableau de bord de recherche : semaine 3 sur 12, 24 candidatures, 7 entretiens, 3 offres">
      <div class="dash-top"><strong>Ton plan de recherche</strong><span class="chip">Semaine 3 sur 12</span></div>
      <div class="dash-bar"><span></span></div>
      <div class="dash-cols">
        <ul class="dash-list">
          <li class="done">Profil LinkedIn réécrit</li>
          <li class="done">3 projets GitHub mis en avant</li>
          <li>Simulation d’entretien jeudi 18 h</li>
          <li>5 candidatures ciblées cette semaine</li>
        </ul>
        <div class="dash-funnel">
          <div><b>24</b><span>candidatures</span></div>
          <div><b>7</b><span>entretiens</span></div>
          <div><b>3</b><span>offres</span></div>
        </div>
      </div>
    </div>
    <div class="float-badge" aria-hidden="true">
      <svg viewBox="0 0 80 80"><circle cx="40" cy="40" r="38" fill="#CDF564"/><circle cx="40" cy="40" r="33" fill="none" stroke="#0A2A1E" stroke-width="1.200" stroke-dasharray="2.500 3"/>
      <text x="40" y="37" text-anchor="middle" font-family="Inter,sans-serif" font-weight="700" font-size="19" fill="#0A2A1E">30 j</text>
      <text x="40" y="49" text-anchor="middle" font-family="Inter,sans-serif" font-weight="600" font-size="6" fill="#0A2A1E" letter-spacing=".3">SATISFAIT OU</text>
      <text x="40" y="57" text-anchor="middle" font-family="Inter,sans-serif" font-weight="600" font-size="6" fill="#0A2A1E" letter-spacing=".3">REMBOURSÉ</text></svg>
    </div>
    <a class="float-voice" href="resultats.html" aria-label="Voir les résultats : témoignage de Nolan K. (exemple)">
      <span class="play">{icon('play')}</span>
      <span class="voice-txt"><strong>Nolan K.</strong><small>Développeur back-end · exemple</small></span>
      <span class="wave" aria-hidden="true">{bars}</span>
    </a>
  </div>'''


def build_index():
    sit = ''.join(f'''<a class="sit rv" href="eligibilite.html?blocage={k}" style="--d:{i * .07:.2f}s">
  <span class="sit-ico">{icon(ic)}</span>
  <h3>{t}</h3>
  <p>{d}</p>
  <span class="sit-go">C’est mon cas <span aria-hidden="true">→</span></span>
</a>''' for i, (k, ic, t, d) in enumerate(SITUATIONS))
    pil = ''.join(f'''<article class="pillar rv" style="--d:{i * .08:.2f}s">
  <span class="pillar-n">{n}</span>
  <h3>{t}</h3>
  <p>{d}</p>
  <ul class="ticks">{''.join(f'<li>{x}</li>' for x in li)}</ul>
</article>''' for i, (n, t, d, li) in enumerate(PILLARS))
    steps = ''.join(f'''<li class="step rv" style="--d:{i * .08:.2f}s"><span class="step-n">{i + 1}</span><h3>{t}</h3><p>{d}</p></li>'''
                    for i, (t, d) in enumerate(STEPS))
    body = f'''<section class="hero">
  <div class="hero-bg" aria-hidden="true"></div>
  <div class="wrap hero-in stagger">
    <p class="rating">{STARS}<span><strong>4,8/5</strong> · 126 avis d’exemple</span></p>
    <h1>Décroche le poste de dev que tu mérites, <em>en 12 semaines.</em></h1>
    <p class="hero-sub">Coaching individuel en visio pour développeurs : CV et profil, entretiens techniques, négociation. Jusqu’à la signature, ou tu es remboursé(e).</p>
    {btn('eligibilite.html', CTA, 'light big')}
    <ul class="micro"><li>Gratuit</li><li>Sans engagement</li><li>2 minutes</li></ul>
  </div>
  {hero_widgets()}
</section>

<section class="trust">
  <div class="wrap">
    <ul>
      <li><strong><span data-count="87" data-suffix=" %">87 %</span></strong>ont signé une offre en moins de 4 mois</li>
      <li><strong><span data-count="14" data-suffix=" %">14 %</span></strong>de hausse de salaire médiane</li>
      <li><strong><span data-count="12">12</span> sem.</strong>pour passer du doute à la signature</li>
      <li><strong><span data-count="30" data-suffix=" j">30 j</span></strong>satisfait ou remboursé</li>
    </ul>
    <p class="trust-note">Chiffres fictifs, donnés à titre d’exemple pour cette démonstration.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="head rv">
      <span class="eyebrow">Ta situation</span>
      <h2>Qu’est-ce qui te <em>bloque</em> aujourd’hui ?</h2>
      <p class="lead">Choisis ce qui te ressemble : on part de là, pas d’un programme standard.</p>
    </div>
    <div class="sits">{sit}</div>
  </div>
</section>

<section class="section dark">
  <div class="wrap">
    <div class="head rv">
      <span class="eyebrow">La méthode</span>
      <h2>Trois leviers, <em>un seul objectif</em> : ta signature.</h2>
    </div>
    <div class="pillars">{pil}</div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="head rv">
      <span class="eyebrow">Le parcours</span>
      <h2>De l’appel découverte à l’offre, <em>en 4 étapes.</em></h2>
    </div>
    <ol class="steps">{steps}</ol>
    <div class="center rv">{btn('programme.html', 'Voir le programme semaine par semaine', 'ghost')}</div>
  </div>
</section>

<section class="section alt">
  <div class="wrap">
    <div class="split rv">
      <div class="head">
        <span class="eyebrow">Résultats</span>
        <h2>Ce que ça donne <em>pour de vrais profils.</em></h2>
      </div>
      <a class="textlink" href="resultats.html">Tous les résultats →</a>
    </div>
    {case_cards(CASES[:3])}
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="head rv">
      <span class="eyebrow">Avis</span>
      <h2>Ils étaient <em>à ta place.</em></h2>
    </div>
    {review_cards()}
  </div>
</section>

<section class="section alt">
  <div class="wrap">
    <div class="split rv">
      <div class="head">
        <span class="eyebrow">Tarifs</span>
        <h2>Un prix annoncé, <em>une garantie de 30 jours.</em></h2>
        <p class="lead">Pas de frais cachés, paiement en 3 fois sans frais. Prochaine session : 12 janvier, 3 places restantes (exemple).</p>
      </div>
    </div>
    {plan_cards()}
    <p class="note">Tarifs fictifs, donnés à titre d’exemple. Le premier paiement n’intervient qu’après l’appel découverte.</p>
  </div>
</section>

<section class="section">
  <div class="wrap faq-wrap">
    <div class="head rv">
      <span class="eyebrow">Tes questions</span>
      <h2>Ce qu’on nous demande <em>avant de se lancer.</em></h2>
      <p class="lead">Prix, temps, garantie : les réponses sans détour.</p>
      <a class="textlink" href="faq.html">Voir toutes les questions →</a>
    </div>
    <div class="rv" style="--d:.1s">{faq_html(HOME_FAQ)}</div>
  </div>
</section>

{cta_band()}'''
    page('index.html', f'Coaching carrière pour développeurs à Bordeaux et en visio — {FIRM}',
         'Rampe, coaching carrière pour développeurs en visio : CV et profil, entretiens techniques et négociation. Démonstration Lorano.', '', body)


def build_programme():
    phases = [
        ('Semaines 1 à 3', 'Diagnostic et positionnement', ['Audit de ton CV, de ton profil LinkedIn et de ton GitHub', 'Choix du poste visé et des entreprises cibles', 'Réécriture de ton CV et de ton profil', 'Plan de candidature sur 12 semaines']),
        ('Semaines 4 à 7', 'Visibilité et candidatures', ['Messages types pour activer ton réseau', 'Candidatures ciblées, avec relances planifiées', 'Contenus courts pour être repéré(e) sur LinkedIn', 'Tableau de bord chiffré, revu chaque semaine']),
        ('Semaines 8 à 10', 'Entretiens', ['Entretien technique : algorithmes, live coding, conception', 'Entretien comportemental : tes histoires, structurées', '3 simulations filmées avec retours détaillés', 'Questions à poser pour choisir la bonne équipe']),
        ('Semaines 11 et 12', 'Offres et négociation', ['Comparaison des offres au-delà du fixe', 'Script de négociation et contre-propositions', 'Démission sereine, sans griller de ponts', 'Préparation des 90 premiers jours']),
    ]
    ph = ''.join(f'''<article class="phase rv" style="--d:{i * .06:.2f}s">
  <span class="phase-when">{w}</span>
  <div><h3>{t}</h3><ul class="ticks">{''.join(f'<li>{x}</li>' for x in li)}</ul></div>
</article>''' for i, (w, t, li) in enumerate(phases))
    body = page_hero(['<a href="index.html">Accueil</a>', 'Programme'], 'Programme en 12 semaines',
                     'Un plan clair, <em>semaine après semaine.</em>',
                     'Tu sais ce que tu fais chaque semaine, et ce que tu obtiens à la fin : un CV, un profil, des entretiens et une offre.')
    body += f'''
<section class="section">
  <div class="wrap">
    <div class="phases">{ph}</div>
  </div>
</section>

<section class="section dark">
  <div class="wrap cols-2">
    <div class="rv">
      <span class="eyebrow">Ce que tu reçois</span>
      <h2>Des livrables, <em>pas des promesses.</em></h2>
      <p class="lead">À la fin du programme, tout est à toi et réutilisable pour la suite de ta carrière.</p>
    </div>
    <ul class="ticks big rv" style="--d:.1s">
      <li>CV et profil LinkedIn réécrits autour d’un poste visé</li>
      <li>GitHub et portfolio mis en valeur</li>
      <li>Tableau de bord de recherche d’emploi</li>
      <li>3 simulations d’entretien filmées, avec retours</li>
      <li>Scripts de négociation et de relance</li>
      <li>Replays des séances et fiches de synthèse</li>
    </ul>
  </div>
</section>

<section class="section">
  <div class="wrap cols-2">
    <div class="rv card-box good">
      <h3>Ce programme est fait pour toi si…</h3>
      <ul class="ticks">
        <li>tu as au moins un an d’expérience en entreprise</li>
        <li>tu peux y consacrer 3 à 5 heures par semaine</li>
        <li>tu es prêt(e) à te faire challenger, avec bienveillance</li>
        <li>tu veux un poste précis, pas « n’importe quoi »</li>
      </ul>
    </div>
    <div class="rv card-box bad" style="--d:.1s">
      <h3>Il ne te conviendra pas si…</h3>
      <ul class="crosses">
        <li>tu cherches une garantie d’embauche à tout prix</li>
        <li>tu veux apprendre à coder (ce n’est pas une formation)</li>
        <li>tu ne peux pas libérer de temps pendant 12 semaines</li>
      </ul>
    </div>
  </div>
</section>

<section class="section alt">
  <div class="wrap faq-wrap">
    <div class="head rv"><span class="eyebrow">Questions</span><h2>Les trois questions <em>qu’on nous pose le plus.</em></h2></div>
    <div class="rv" style="--d:.1s">{faq_html(HOME_FAQ[1:4])}</div>
  </div>
</section>

{cta_band()}'''
    page('programme.html', f'Programme de coaching en 12 semaines — {FIRM}',
         'Le programme Rampe semaine par semaine : diagnostic, visibilité, entretiens, négociation. Site de démonstration.', 'programme.html', body)


def build_resultats():
    body = page_hero(['<a href="index.html">Accueil</a>', 'Résultats'], 'Résultats',
                     'Des <em>histoires concrètes</em>, avec des chiffres.',
                     'Six parcours différents, un point commun : un plan, du travail, et une offre à la fin.')
    body += f'''
<section class="section trust-on-light">
  <div class="wrap">
    <ul class="bigstats rv">
      <li><strong>87 %</strong><span>signent en moins de 4 mois</span></li>
      <li><strong>+14 %</strong><span>de salaire médian</span></li>
      <li><strong>3,4</strong><span>offres en moyenne par personne</span></li>
      <li><strong>4,8/5</strong><span>de satisfaction</span></li>
    </ul>
    <p class="note">Chiffres, parcours et avis fictifs, donnés à titre d’exemple pour cette démonstration.</p>
  </div>
</section>

<section class="section alt">
  <div class="wrap">
    {case_cards(CASES)}
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="head rv"><span class="eyebrow">Avis</span><h2>Ce qu’ils en <em>disent.</em></h2></div>
    {review_cards()}
  </div>
</section>

{cta_band()}'''
    page('resultats.html', f'Résultats et témoignages — {FIRM}', 'Parcours et résultats de développeurs accompagnés par Rampe (exemples fictifs).', 'resultats.html', body)


def build_tarifs():
    rows = [
        ('Séances individuelles en visio', '6 × 45 min', '12 × 60 min', '12 × 60 min + 6 mensuelles'),
        ('Relecture CV et profil', '✓', '✓ + GitHub et portfolio', '✓ + GitHub et portfolio'),
        ('Simulations d’entretien filmées', '2', '3', '3'),
        ('Tableau de bord de recherche', '—', '✓', '✓'),
        ('Négociation de l’offre', '—', '✓', '✓ + relecture du contrat'),
        ('Suivi après la signature', '—', '—', '6 mois'),
        ('Garantie satisfait ou remboursé', '30 jours', '30 jours', '30 jours'),
    ]
    tr = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td><td>{d}</td></tr>' for a, b, c, d in rows)
    body = page_hero(['<a href="index.html">Accueil</a>', 'Tarifs'], 'Tarifs',
                     'Un prix annoncé, <em>sans mauvaise surprise.</em>',
                     'Trois formules, un paiement en 3 fois sans frais, et 30 jours pour changer d’avis.')
    body += f'''
<section class="section">
  <div class="wrap">
    {plan_cards()}
    <p class="note">Tarifs fictifs, donnés à titre d’exemple. Le premier paiement n’intervient qu’après l’appel découverte.</p>
  </div>
</section>

<section class="section alt">
  <div class="wrap">
    <div class="head rv"><span class="eyebrow">Comparer</span><h2>Ce qui est <em>inclus.</em></h2></div>
    <div class="tablewrap rv"><table class="compare">
      <thead><tr><th></th><th>Sprint</th><th class="hi">Cap</th><th>Élite</th></tr></thead>
      <tbody>{tr}</tbody>
    </table></div>
  </div>
</section>

<section class="section">
  <div class="wrap cols-2">
    <div class="rv">
      <span class="eyebrow">Garantie</span>
      <h2>30 jours pour <em>changer d’avis.</em></h2>
      <p class="lead">Si, dans les 30 jours après ta première séance, tu estimes que le programme n’est pas fait pour toi, tu es remboursé(e) intégralement. Un simple e-mail suffit.</p>
    </div>
    <div class="rv" style="--d:.1s">{faq_html(FAQ_GROUPS[2][1])}</div>
  </div>
</section>

{cta_band()}'''
    page('tarifs.html', f'Tarifs du coaching — {FIRM}', 'Tarifs et formules du coaching Rampe : Sprint, Cap, Élite. Prix d’exemple, site de démonstration.', 'tarifs.html', body)


def build_apropos():
    team = ''.join(f'''<article class="member rv" style="--d:{i * .1:.2f}s">
  <span class="avatar big">{ini}</span>
  <h3>{n}</h3><p class="role">{r}</p><p>{d}</p>
</article>''' for i, (n, r, d, ini) in enumerate(TEAM))
    body = page_hero(['<a href="index.html">Accueil</a>', 'À propos'], 'À propos',
                     'Des gens qui ont <em>recruté, codé</em> et négocié.',
                     'Rampe est née d’un constat : de très bons développeurs restent bloqués faute de savoir se présenter.')
    body += f'''
<section class="section">
  <div class="wrap cols-2">
    <div class="rv">
      <span class="eyebrow">Notre histoire</span>
      <h2>On a vu <em>les deux côtés</em> de la table.</h2>
    </div>
    <div class="prose rv" style="--d:.1s">
      <p>Camille a passé onze ans à construire des produits, puis six ans à recruter des équipes. Elle a lu des centaines de CV et mené des centaines d’entretiens. Ce qui la frappait : des candidats excellents, éliminés pour de mauvaises raisons.</p>
      <p>Avec Hugo, ancien recruteur tech, elle a créé Rampe : un accompagnement individuel, concret, centré sur ce qui fait vraiment la différence entre deux candidatures.</p>
    </div>
  </div>
</section>

<section class="section alt">
  <div class="wrap">
    <div class="head rv"><span class="eyebrow">L’équipe</span><h2>Deux coachs, <em>un seul objectif.</em></h2></div>
    <div class="team">{team}</div>
    <p class="note">Personnes fictives, présentées pour cette démonstration.</p>
  </div>
</section>

<section class="section dark">
  <div class="wrap">
    <div class="head rv"><span class="eyebrow">Nos principes</span><h2>Ce qu’on fait, <em>et ce qu’on ne fait pas.</em></h2></div>
    <div class="pillars">
      <article class="pillar rv"><span class="pillar-n">✓</span><h3>On dit la vérité</h3><p>Si le programme ne peut pas t’aider, on te le dit dès l’appel découverte.</p></article>
      <article class="pillar rv" style="--d:.08s"><span class="pillar-n">✓</span><h3>On travaille sur du réel</h3><p>Ton CV, tes projets, tes annonces. Pas de théorie générale.</p></article>
      <article class="pillar rv" style="--d:.16s"><span class="pillar-n">✕</span><h3>On ne promet pas l’impossible</h3><p>Pas de « job en 7 jours », pas de pistonnage. Un plan, du travail et des chiffres.</p></article>
    </div>
  </div>
</section>

{cta_band()}'''
    page('a-propos.html', f'À propos — {FIRM}', 'L’équipe Rampe : une ancienne lead développeuse et un ancien recruteur tech. Personnes fictives, démonstration Lorano.', 'a-propos.html', body)


def build_ressources():
    body = page_hero(['<a href="index.html">Accueil</a>', 'Ressources'], 'Ressources gratuites',
                     'Des conseils <em>à appliquer ce soir.</em>',
                     'CV, entretien technique, salaire : les bases pour prendre de l’avance, sans rien payer.')
    body += f'''
<section class="section">
  <div class="wrap">
    {post_cards(ARTICLES)}
  </div>
</section>
{cta_band()}'''
    page('ressources.html', f'Ressources gratuites pour développeurs — {FIRM}', 'Conseils gratuits pour développeurs : CV, entretien technique, négociation salariale.', 'ressources.html', body)


def build_article(a):
    others = [x for x in ARTICLES if x['slug'] != a['slug']]
    body = page_hero(['<a href="index.html">Accueil</a>', '<a href="ressources.html">Ressources</a>', 'Conseil'], f'{a["date"]} · {a["mins"]} min',
                     a['title'], a['excerpt'])
    body += f'''
<section class="section">
  <div class="wrap">
    <div class="prose article">
      {a['body']}
    </div>
    <aside class="article-cta rv">
      <h3>Tu bloques sur ce point ?</h3>
      <p>Réponds à six questions : on te dit si un accompagnement peut t’aider. Gratuit, sans engagement.</p>
      {btn('eligibilite.html', CTA)}
    </aside>
  </div>
</section>
<section class="section alt">
  <div class="wrap">
    <div class="head rv"><span class="eyebrow">À lire aussi</span><h2>Continue <em>ta préparation.</em></h2></div>
    {post_cards(others)}
  </div>
</section>'''
    page(f'{a["slug"]}.html', f'{a["title"]} — {FIRM}', a['excerpt'], 'ressources.html', body)


def build_faq():
    groups = ''
    for i, (t, items) in enumerate(FAQ_GROUPS):
        groups += f'<section class="section{" alt" if i % 2 else ""}"><div class="wrap faq-wrap"><div class="head rv"><span class="eyebrow">{t}</span><h2>{t}</h2></div><div class="rv" style="--d:.1s">{faq_html(items)}</div></div></section>'
    body = page_hero(['<a href="index.html">Accueil</a>', 'Questions fréquentes'], 'Questions fréquentes',
                     'Toutes les réponses, <em>sans détour.</em>',
                     'Prix, temps, garantie, confidentialité : ce qu’il faut savoir avant de te lancer.')
    body += groups + cta_band('Une autre question ? <em>Pose-la en direct.</em>', 'Fais le test d’éligibilité : à la fin, tu peux réserver un appel découverte gratuit de 20 minutes.')
    page('faq.html', f'Questions fréquentes — {FIRM}', 'Réponses aux questions les plus fréquentes sur le coaching Rampe : prix, durée, garantie, confidentialité.', '', body)


def opt(name, value, label, sub=''):
    s = f'<small>{sub}</small>' if sub else ''
    return f'<label class="opt"><input type="radio" name="{name}" value="{value}"><span><strong>{label}</strong>{s}</span></label>'


def build_eligibilite():
    body = f'''<section class="page-hero compact">
  <div class="hero-bg" aria-hidden="true"></div>
  <div class="wrap stagger">
    <nav class="crumbs" aria-label="Fil d’Ariane"><a href="index.html">Accueil</a> <span aria-hidden="true">/</span> Test d’éligibilité</nav>
    <h1>Es-tu éligible au <em>programme ?</em></h1>
    <p class="lead">Six questions, deux minutes. On te répond tout de suite, honnêtement.</p>
  </div>
</section>

<section class="section">
  <div class="wrap quiz-grid">
    <aside class="quiz-aside rv">
      <h2>Comment ça se passe ?</h2>
      <ol class="mini-steps">
        <li><b>1</b><span><strong>Tu réponds</strong> à six questions.</span></li>
        <li><b>2</b><span><strong>On te dit</strong> si le programme peut t’aider, et lequel.</span></li>
        <li><b>3</b><span><strong>Tu réserves</strong> un appel découverte gratuit de 20 minutes.</span></li>
      </ol>
      <p class="aside-note">{icon('shield')}<span>Confidentiel. Rien ne part vers ton employeur, rien n’est vendu. Ici, c’est un site de démonstration : <strong>aucune donnée n’est envoyée</strong>.</span></p>
    </aside>
    <div class="qcard rv" id="quiz" style="--d:.1s">
      <div class="qbar"><div class="qtrack"><span id="qfill"></span></div><span id="qcount">Question 1 sur 6</span></div>
      <form id="qform" novalidate>
        <div id="qwrap">
          <fieldset class="qstep on"><legend>Où en es-tu aujourd’hui ?</legend>
            <div class="opts">
              {opt('situation', 'poste', 'Je suis en poste', 'Je veux évoluer ou changer')}
              {opt('situation', 'recherche', 'Je suis en recherche', 'Sans emploi ou en fin de contrat')}
              {opt('situation', 'freelance', 'Je suis freelance', 'Je veux plus de missions ou un meilleur tarif')}
              {opt('situation', 'reconversion', 'Je me reconvertis', 'Je viens d’un autre métier')}
            </div></fieldset>
          <fieldset class="qstep"><legend>Combien d’années d’expérience en développement ?</legend>
            <div class="opts">
              {opt('exp', 'moins1', 'Moins d’un an')}
              {opt('exp', '1-3', '1 à 3 ans')}
              {opt('exp', '3-7', '3 à 7 ans')}
              {opt('exp', '7plus', 'Plus de 7 ans')}
            </div></fieldset>
          <fieldset class="qstep"><legend>Qu’est-ce que tu veux obtenir ?</legend>
            <div class="opts">
              {opt('objectif', 'poste', 'Un nouveau poste')}
              {opt('objectif', 'salaire', 'Un meilleur salaire', 'Dans mon entreprise ou ailleurs')}
              {opt('objectif', 'senior', 'Passer senior ou lead')}
              {opt('objectif', 'freelance', 'Me lancer en freelance')}
            </div></fieldset>
          <fieldset class="qstep"><legend>Qu’est-ce qui te bloque le plus ?</legend>
            <div class="opts">
              {opt('blocage', 'cv', 'Je n’ai aucune réponse', 'Mon CV ou mon profil ne passent pas')}
              {opt('blocage', 'entretien', 'Je n’arrive pas à signer', 'Les entretiens n’aboutissent pas')}
              {opt('blocage', 'visibilite', 'Personne ne me voit', 'Pas de réseau, pas de visibilité')}
              {opt('blocage', 'nego', 'Je ne sais pas négocier')}
            </div></fieldset>
          <fieldset class="qstep"><legend>Combien de temps peux-tu y consacrer par semaine ?</legend>
            <div class="opts">
              {opt('dispo', 'moins2', 'Moins de 2 heures')}
              {opt('dispo', '2-4', 'De 2 à 4 heures')}
              {opt('dispo', '5plus', '5 heures ou plus')}
            </div></fieldset>
          <fieldset class="qstep"><legend>Où t’envoie-t-on ton résultat ?</legend>
            <p class="qhint">Pour te le garder et te proposer un créneau. Pas de spam, tu peux te désinscrire à tout moment.</p>
            <div class="fields">
              <label>Prénom<input id="q-prenom" name="prenom" type="text" autocomplete="given-name" required data-label="Prénom"></label>
              <label>E-mail<input id="q-email" name="email" type="email" autocomplete="email" required data-label="E-mail"></label>
              <label>Téléphone <small>(facultatif)</small><input name="tel" type="tel" autocomplete="tel"></label>
              <label class="check"><input type="checkbox" name="rgpd" required data-label="Consentement"><span>J’accepte d’être recontacté(e) par Rampe pour fixer un rendez-vous.</span></label>
            </div></fieldset>
        </div>
        <p class="qerr" id="qerr" role="alert"></p>
        <div class="qnav">
          <button type="button" class="qback" id="qback" hidden>← Retour</button>
          <button type="button" class="btn" id="qnext"><span>Continuer</span><span class="arr" aria-hidden="true">→</span></button>
        </div>
      </form>
      <div class="qresult" id="qresult" aria-live="polite"></div>
      <noscript><p class="warn">Le test nécessite JavaScript. Écris-nous à {EMAIL} ou appelle le {PHONE}.</p></noscript>
    </div>
  </div>
</section>'''
    page('eligibilite.html', f'Test d’éligibilité — {FIRM}', 'Six questions pour savoir si le coaching Rampe peut t’aider. Site de démonstration : aucune donnée envoyée.', '', body)


def build_mentions():
    body = page_hero(['<a href="index.html">Accueil</a>', 'Mentions légales'], 'Informations légales', 'Mentions <em>légales.</em>',
                     'Ce site est une démonstration réalisée par Lorano. L’entreprise présentée est fictive.')
    body += f'''
<section class="section">
  <div class="wrap">
    <div class="prose article">
      <h2>Site de démonstration</h2>
      <p>Ce site est un exemple de réalisation conçu par Lorano pour son portfolio. « {FIRM} », son équipe, son adresse, ses coordonnées, ses tarifs, ses chiffres, ses parcours et ses avis sont fictifs. Toute ressemblance avec une entreprise existante serait fortuite. Aucune demande envoyée via les formulaires n’est transmise ni enregistrée, et aucun résultat annoncé ne correspond à une réalité.</p>
      <h2>Ce que contiendrait un site réel</h2>
      <p>Pour un organisme de coaching ou de formation réel, les mentions légales indiquent notamment :</p>
      <ul>
        <li>la dénomination, la forme juridique, le capital, l’adresse du siège et le numéro SIREN/SIRET ;</li>
        <li>le numéro de TVA intracommunautaire et le nom du directeur de la publication ;</li>
        <li>le numéro de déclaration d’activité et, le cas échéant, les certifications (par exemple Qualiopi) avec leurs références ;</li>
        <li>les conditions générales de vente, le droit de rétractation et le médiateur de la consommation ;</li>
        <li>l’hébergeur du site et la politique de traitement des données personnelles.</li>
      </ul>
      <h2>Hébergement</h2>
      <p>Ce site de démonstration est hébergé par Cloudflare, Inc., 101 Townsend Street, San Francisco, CA 94107, États-Unis.</p>
      <h2>Données personnelles et cookies</h2>
      <p>Ce site n’utilise aucun cookie de suivi et ne collecte aucune donnée : les formulaires sont des simulations.</p>
      <h2>Réalisation</h2>
      <p><a href="/">Lorano</a> — création de sites vitrines sur mesure dans les Landes et en Aquitaine.</p>
    </div>
  </div>
</section>'''
    page('mentions-legales.html', f'Mentions légales — {FIRM}', 'Mentions légales du site de démonstration de l’entreprise fictive Rampe.', '', body)


def main():
    if os.path.isdir(OUT):
        for f in os.listdir(OUT):
            if f.endswith('.html'):
                os.remove(os.path.join(OUT, f))
    os.makedirs(os.path.join(OUT, 'assets', 'fonts'), exist_ok=True)
    fonts = open(os.path.join(HERE, 'fonts.css'), encoding='utf-8').read()
    css = open(os.path.join(HERE, 'style.css'), encoding='utf-8').read()
    open(os.path.join(OUT, 'style.css'), 'w', encoding='utf-8').write(fonts + '\n' + css)
    shutil.copy(os.path.join(HERE, 'app.js'), os.path.join(OUT, 'app.js'))
    fd = os.path.join(OUT, 'assets', 'fonts')
    shutil.rmtree(fd, ignore_errors=True)
    shutil.copytree(os.path.join(HERE, 'fonts'), fd)
    open(os.path.join(OUT, 'assets', 'stripes.svg'), 'w', encoding='utf-8').write(stripes_svg())
    open(os.path.join(OUT, 'favicon.svg'), 'w').write(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="16" fill="#0A2A1E"/>'
        '<path d="M10 52L54 24v28z" fill="#CDF564"/><circle cx="46" cy="13" r="6.400" fill="#CDF564"/></svg>')
    build_index()
    build_programme()
    build_resultats()
    build_tarifs()
    build_apropos()
    build_ressources()
    for a in ARTICLES:
        build_article(a)
    build_faq()
    build_eligibilite()
    build_mentions()
    n = len([f for f in os.listdir(OUT) if f.endswith('.html')])
    print(f'{n} pages générées dans {os.path.relpath(OUT)}')


if __name__ == '__main__':
    main()
