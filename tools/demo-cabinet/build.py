#!/usr/bin/env python3
"""Génère le site de démonstration « Cabinet Lauzière & Barrère » (cabinet FICTIF) dans demos/cabinet-lauziere/.
Usage : python3 tools/demo-cabinet/build.py
"""
import json
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', '..', 'demos', 'cabinet-lauziere')

FIRM = 'Cabinet Lauzière & Barrère'
FIRM_H = 'Cabinet Lauzière &amp; Barrère'
PHONE = '05&nbsp;58&nbsp;00&nbsp;00&nbsp;00'
PHONE_HREF = '+33558000000'
EMAIL = 'contact@cabinet-lauziere.example'
ADDRESS = '12 rue des Arènes<br>40000 Mont-de-Marsan'

NAV = [
    ('le-cabinet.html', 'Le cabinet'),
    ('domaines.html', 'Domaines'),
    ('honoraires.html', 'Honoraires'),
    ('actualites.html', 'Actualités'),
]

# ---------- Icônes ----------
def icon(name, size=48):
    paths = {
        'famille': '<circle cx="15" cy="13" r="5"/><circle cx="33" cy="13" r="5"/><circle cx="24" cy="27" r="3.5"/><path d="M5 38v-6a9 9 0 0 1 18 0"/><path d="M25 32a9 9 0 0 1 18 0v6"/><path d="M18 43v-6a6 6 0 0 1 12 0v6"/>',
        'travail': '<rect x="7" y="16" width="34" height="23" rx="2"/><path d="M17 16v-4a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v4"/><path d="M7 27h34"/><rect x="21" y="25" width="6" height="5" rx="1"/>',
        'penal': '<g transform="rotate(-40 24 24)"><rect x="9" y="7" width="24" height="10" rx="2"/><path d="M21 17v22"/></g><path d="M8 43h22"/>',
        'immobilier': '<path d="M5 24 24 8l19 16"/><path d="M10 21v20h28V21"/><path d="M20 41V29h8v12"/>',
        'affaires': '<rect x="11" y="5" width="26" height="36" rx="2"/><path d="M17 14h14M17 20h14M17 26h8"/><circle cx="31" cy="34" r="4"/>',
        'balance': '<path d="M24 8v32M14 40h20M9 14h30"/><path d="M9 14 4 26h10zM39 14l-5 12h10z"/><path d="M4 26a5 5 0 0 0 10 0M34 26a5 5 0 0 0 10 0"/>',
        'doc': '<path d="M12 5h17l8 8v30H12z"/><path d="M29 5v8h8M18 22h14M18 28h14M18 34h8"/>',
    }
    return ('<svg class="ico" viewBox="0 0 48 48" width="%d" height="%d" fill="none" stroke="currentColor" '
            'stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">%s</svg>'
            % (size, size, paths[name]))




# ---------- Contenu : domaines ----------
DOMAINS = [
    {
        'slug': 'droit-de-la-famille', 'name': 'Droit de la famille', 'icon': 'famille',
        'short': 'Divorce, séparation, enfants, pension alimentaire, partage du patrimoine familial.',
        'intro': 'Une séparation, un divorce ou un désaccord sur l’avenir des enfants touchent à l’intime. Notre rôle : vous éclairer sur vos droits, rechercher d’abord les solutions apaisées, et vous défendre fermement lorsque le dialogue est rompu.',
        'cases': [
            'Divorce (consentement mutuel, accepté, altération définitive du lien conjugal, faute)',
            'Séparation de couples pacsés ou en concubinage',
            'Autorité parentale, résidence des enfants, droit de visite et d’hébergement',
            'Pension alimentaire et contribution à l’entretien des enfants',
            'Liquidation du régime matrimonial et partage des biens',
            'Prestation compensatoire',
        ],
        'steps': [
            ('Écoute et cadrage', 'Nous faisons le point sur votre situation familiale et patrimoniale, vos priorités et le calendrier.'),
            ('Recherche d’un accord', 'Négociation entre avocats, convention écrite : c’est souvent la voie la plus rapide et la moins coûteuse.'),
            ('Procédure si nécessaire', 'À défaut d’accord, nous vous représentons devant le juge aux affaires familiales.'),
        ],
        'faq': [
            ('Faut-il passer devant un juge pour divorcer ?', 'Pas toujours. Depuis 2017, les époux d’accord sur le principe du divorce et sur ses conséquences peuvent le conclure par une convention signée par eux et leurs avocats, déposée ensuite chez un notaire, sans passer devant le juge. Le juge intervient en revanche si un enfant mineur demande à être entendu, ou si les époux ne s’entendent pas.'),
            ('Chaque époux doit-il avoir son propre avocat ?', 'Dans le divorce par consentement mutuel, oui : chaque époux doit être assisté de son propre avocat. Cette règle protège les intérêts de chacun et garantit que la convention est comprise et librement acceptée.'),
            ('Comment est fixée la pension alimentaire ?', 'Elle tient compte des ressources et des charges de chaque parent ainsi que des besoins de l’enfant. Elle peut être fixée d’un commun accord ou par le juge, et révisée si la situation change.'),
        ],
    },
    {
        'slug': 'droit-du-travail', 'name': 'Droit du travail', 'icon': 'travail',
        'short': 'Licenciement, rupture conventionnelle, harcèlement, salaires : salariés et employeurs.',
        'intro': 'Perdre son emploi ou affronter un conflit au travail est éprouvant. Nous conseillons les salariés comme les employeurs, avec la même exigence : analyser le dossier, sécuriser les décisions et défendre vos droits devant le conseil de prud’hommes.',
        'cases': [
            'Licenciement (faute, motif économique, inaptitude) : analyse et contestation',
            'Rupture conventionnelle : négociation et sécurisation',
            'Harcèlement moral ou sexuel, discrimination',
            'Heures supplémentaires, salaires et primes impayés',
            'Contrats à durée déterminée, requalification',
            'Employeurs : procédures disciplinaires, ruptures sécurisées, rédaction de contrats',
        ],
        'steps': [
            ('Analyse du dossier', 'Contrat, courriers, bulletins de paie, échanges : nous évaluons la solidité de votre position.'),
            ('Négociation', 'Lorsque c’est possible, nous recherchons un accord amiable pour éviter un contentieux long.'),
            ('Prud’hommes', 'Nous vous représentons devant le conseil de prud’hommes et, si besoin, devant la cour d’appel.'),
        ],
        'faq': [
            ('Quel délai pour contester un licenciement ?', 'En principe, 12 mois à compter de la notification du licenciement. D’autres délais s’appliquent selon la nature de la demande (par exemple 3 ans pour les salaires impayés). Ne tardez pas : plus vous consultez tôt, plus les preuves sont faciles à rassembler.'),
            ('Un avocat peut-il m’assister à l’entretien préalable ?', 'Non, l’avocat n’assiste pas à l’entretien préalable au licenciement. Vous pouvez vous faire assister par un salarié de l’entreprise ou par un conseiller du salarié. Un avocat peut en revanche vous conseiller avant et après l’entretien.'),
            ('La rupture conventionnelle est-elle négociable ?', 'Oui, notamment le montant de l’indemnité, qui ne peut pas être inférieur à l’indemnité légale de licenciement. Chacune des parties dispose ensuite d’un délai de rétractation de 15 jours calendaires.'),
        ],
    },
    {
        'slug': 'droit-penal', 'name': 'Droit pénal', 'icon': 'penal',
        'short': 'Garde à vue, audience correctionnelle, victimes, application des peines.',
        'intro': 'Face à la justice pénale, le temps compte et chaque mot pèse. Nous assistons les personnes mises en cause comme les victimes, dès les premières heures et à chaque étape de la procédure.',
        'cases': [
            'Garde à vue et audition libre : assistance dès le début',
            'Défense devant le tribunal de police et le tribunal correctionnel',
            'Comparution immédiate, comparution sur reconnaissance préalable de culpabilité',
            'Victimes : plainte, constitution de partie civile, indemnisation',
            'Infractions routières et permis de conduire',
            'Application des peines et aménagements',
        ],
        'steps': [
            ('Intervention rapide', 'En cas de garde à vue, contactez-nous directement : nous nous organisons pour intervenir au plus vite.'),
            ('Construction de la défense', 'Étude du dossier, stratégie, demandes d’actes, préparation des audiences.'),
            ('Audience et suites', 'Plaidoirie, puis conseil sur les voies de recours et l’exécution de la décision.'),
        ],
        'faq': [
            ('Ai-je droit à un avocat en garde à vue ?', 'Oui, dès le début de la garde à vue. L’avocat peut s’entretenir confidentiellement avec vous, puis assister à vos auditions et aux confrontations. Si vous n’avez pas d’avocat, vous pouvez demander qu’un avocat soit désigné d’office.'),
            ('Ai-je le droit de me taire ?', 'Oui. Vous êtes informé de votre droit, après avoir décliné votre identité, de faire des déclarations, de répondre aux questions ou de vous taire. Ce choix se prépare utilement avec un avocat.'),
            ('Je suis victime : que faire ?', 'Vous pouvez déposer plainte, puis vous constituer partie civile pour demander réparation de votre préjudice. Un avocat vous aide à rassembler les preuves, à évaluer votre indemnisation et à vous accompagner devant le tribunal.'),
        ],
    },
    {
        'slug': 'droit-immobilier', 'name': 'Droit immobilier', 'icon': 'immobilier',
        'short': 'Baux, copropriété, voisinage, vente, construction et malfaçons.',
        'intro': 'Votre logement ou votre bien est souvent votre principal patrimoine. Nous intervenons aussi bien en conseil, pour sécuriser une vente ou un bail, qu’en contentieux lorsqu’un différend s’installe.',
        'cases': [
            'Baux d’habitation et baux commerciaux : loyers impayés, congé, révision',
            'Copropriété : charges, contestation d’assemblée générale',
            'Troubles de voisinage, servitudes, bornage',
            'Vente : promesse, vices cachés, défaut d’information',
            'Construction : malfaçons, retards, garanties',
            'Urbanisme : refus de permis, recours',
        ],
        'steps': [
            ('Étude des documents', 'Bail, acte de vente, contrat de construction, procès-verbaux : tout se joue sur les pièces.'),
            ('Mise en demeure et négociation', 'Un courrier d’avocat règle déjà beaucoup de litiges sans aller devant le juge.'),
            ('Action en justice', 'Expertise, référé, procédure au fond : nous choisissons la voie la plus efficace.'),
        ],
        'faq': [
            ('Mon propriétaire peut-il me donner congé à tout moment ?', 'Non. Pour un logement loué vide, le bailleur ne peut donner congé qu’à l’échéance du bail, avec un préavis de 6 mois, et uniquement pour un motif prévu par la loi : reprise pour habiter, vente du logement ou motif légitime et sérieux.'),
            ('Quel délai pour agir en cas de vice caché ?', 'L’action doit être engagée dans un délai de 2 ans à compter de la découverte du vice. Il est donc important de faire constater rapidement le défaut.'),
            ('Que couvre la garantie décennale ?', 'Pendant 10 ans à compter de la réception des travaux, les constructeurs répondent des dommages qui compromettent la solidité de l’ouvrage ou le rendent impropre à sa destination.'),
        ],
    },
    {
        'slug': 'droit-des-affaires', 'name': 'Droit des affaires', 'icon': 'affaires',
        'short': 'Création de société, pactes d’associés, contrats, recouvrement, baux commerciaux.',
        'intro': 'Commerçants, artisans, professions libérales, dirigeants de TPE et de PME : nous vous accompagnons de la création de l’entreprise à ses moments décisifs, avec des conseils concrets et chiffrés.',
        'cases': [
            'Choix de la forme juridique, rédaction des statuts (SAS, SARL, EURL)',
            'Pactes d’associés, cession de parts, litiges entre associés',
            'Contrats commerciaux : conditions générales, distribution, prestations',
            'Baux commerciaux, cession de fonds de commerce',
            'Recouvrement de créances impayées',
            'Difficultés de l’entreprise : prévention et procédures collectives',
        ],
        'steps': [
            ('Comprendre votre activité', 'Un rendez-vous pour saisir vos enjeux : associés, clients, financement, projets.'),
            ('Des documents sur mesure', 'Statuts, pactes et contrats rédigés pour votre situation, pas des modèles génériques.'),
            ('Un suivi dans la durée', 'Nous restons disponibles pour vos questions courantes et vos décisions importantes.'),
        ],
        'faq': [
            ('Quelle forme de société choisir ?', 'Cela dépend du nombre d’associés, de votre besoin de protéger votre patrimoine personnel, du régime fiscal et social souhaité et de vos projets de financement. Un échange préalable permet de comparer les options avant de signer les statuts.'),
            ('Un pacte d’associés est-il utile ?', 'Oui, dès qu’il y a plusieurs associés. Il complète les statuts, reste confidentiel, et organise par exemple la prise de décision, l’entrée ou la sortie d’un associé et les clauses de départ.'),
            ('Un client ne paie pas : que faire ?', 'Commencez par une relance puis une mise en demeure. Entre professionnels, des pénalités de retard sont dues et une indemnité forfaitaire de 40 € pour frais de recouvrement s’y ajoute. À défaut de paiement, une procédure d’injonction de payer est souvent adaptée.'),
        ],
    },
]

# ---------- Contenu : articles ----------
ARTICLES = [
    {
        'slug': 'actu-contester-un-licenciement', 'cat': 'Droit du travail', 'icon': 'travail', 'date': '12 novembre 2026',
        'title': 'Contester un licenciement : les délais à connaître',
        'excerpt': 'Douze mois pour agir, trois ans pour les salaires : les délais à retenir et les bons réflexes.',
        'body': '''
<p>Un licenciement bouleverse un quotidien. Dans l’urgence, on pense rarement aux délais : ils sont pourtant déterminants.</p>
<h2>Les délais en principe</h2>
<ul>
  <li><strong>12 mois</strong> à compter de la notification du licenciement pour en contester la validité ou les conséquences.</li>
  <li><strong>3 ans</strong> pour réclamer des salaires, heures supplémentaires ou primes impayés.</li>
</ul>
<p>D’autres délais peuvent s’appliquer selon votre situation. Un avocat vérifie ceux qui concernent votre dossier.</p>
<h2>Les bons réflexes</h2>
<ul>
  <li>Demandez par écrit les motifs de la rupture s’ils ne figurent pas dans la lettre.</li>
  <li>Conservez vos bulletins de paie, votre contrat, vos échanges de courriels et courriers.</li>
  <li>Notez les faits datés : convocations, changements de poste, remarques.</li>
  <li>Ne signez pas un document dont vous ne mesurez pas la portée, en particulier une transaction.</li>
</ul>
<h2>La suite devant le conseil de prud’hommes</h2>
<p>Le salarié saisit le conseil de prud’hommes. L’affaire passe d’abord par une phase de conciliation, qui peut aboutir à un accord, puis, à défaut, par un jugement. Les indemnités susceptibles d’être accordées sont encadrées par le Code du travail et dépendent de l’ancienneté et de la situation.</p>
''',
    },
    {
        'slug': 'actu-divorce-consentement-mutuel', 'cat': 'Droit de la famille', 'icon': 'famille', 'date': '28 octobre 2026',
        'title': 'Divorce par consentement mutuel : le déroulement pas à pas',
        'excerpt': 'Sans passer devant le juge : comment fonctionne la convention signée par les époux et leurs avocats.',
        'body': '''
<p>Lorsque les époux sont d’accord sur le divorce et sur toutes ses conséquences, ils peuvent divorcer sans juge. Chaque époux doit toutefois être assisté de son propre avocat.</p>
<h2>Les étapes</h2>
<ul>
  <li><strong>Rendez-vous individuels</strong> : chaque avocat conseille son client sur ses droits (logement, enfants, partage, éventuelle prestation compensatoire).</li>
  <li><strong>Projet de convention</strong> : rédigé par les avocats, il règle l’ensemble des conséquences du divorce.</li>
  <li><strong>Délai de réflexion de 15 jours</strong> : le projet est adressé à chaque époux, qui ne peut le signer qu’à l’issue de ce délai.</li>
  <li><strong>Signature</strong> de la convention par les époux et leurs avocats.</li>
  <li><strong>Dépôt chez un notaire</strong>, qui lui donne date certaine et force exécutoire.</li>
</ul>
<h2>Quand le juge reste nécessaire</h2>
<p>Si un enfant mineur demande à être entendu par un juge, ou si l’un des époux est placé sous un régime de protection, le divorce passe par le juge. Il en va de même en cas de désaccord sur le principe ou sur les conséquences.</p>
<h2>Pourquoi se faire accompagner</h2>
<p>Une convention bien rédigée évite les contentieux ultérieurs : répartition des biens, dettes communes, résidence des enfants, pension alimentaire. Elle se prépare avec méthode.</p>
''',
    },
    {
        'slug': 'actu-garde-a-vue-vos-droits', 'cat': 'Droit pénal', 'icon': 'penal', 'date': '9 octobre 2026',
        'title': 'Garde à vue : connaître vos droits',
        'excerpt': 'Durée, avocat, silence, proches, médecin : l’essentiel à savoir avant de répondre aux questions.',
        'body': '''
<p>La garde à vue est une mesure de contrainte qui permet de retenir une personne soupçonnée d’avoir commis une infraction. Elle s’accompagne de droits que l’on doit vous notifier.</p>
<h2>Vos droits principaux</h2>
<ul>
  <li><strong>Être informé</strong> de la nature de l’infraction reprochée et de la durée de la mesure.</li>
  <li><strong>Prévenir un proche</strong> et, le cas échéant, votre employeur.</li>
  <li><strong>Être examiné par un médecin.</strong></li>
  <li><strong>Être assisté par un avocat</strong>, dès le début : entretien confidentiel de 30 minutes, puis présence aux auditions et aux confrontations.</li>
  <li><strong>Vous taire</strong> : vous pouvez faire des déclarations, répondre aux questions ou garder le silence.</li>
  <li><strong>Être assisté d’un interprète</strong> si vous ne comprenez pas le français.</li>
</ul>
<h2>Combien de temps ?</h2>
<p>La garde à vue dure en principe 24 heures. Elle peut être prolongée de 24 heures supplémentaires sur autorisation du procureur de la République, pour certaines infractions. Des durées plus longues existent pour des infractions particulièrement graves.</p>
<h2>Le réflexe à avoir</h2>
<p>Demandez l’assistance d’un avocat avant toute déclaration. Si vous connaissez un avocat, vous pouvez le faire prévenir ; sinon, un avocat peut être commis d’office.</p>
''',
    },
]

# ---------- Gabarits ----------
def esc_attr(s):
    return s.replace('&', '&amp;').replace('"', '&quot;')


def head(title, desc, extra=''):
    return f'''<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#f4ede0">
  <meta name="robots" content="noindex, nofollow">
  <title>{title.replace('&', '&amp;')}</title>
  <meta name="description" content="{esc_attr(desc)}">
  <link rel="icon" href="favicon.svg" type="image/svg+xml">
  <link rel="preload" href="assets/fonts/bodoni-moda-normal-500-800-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="style.css">{extra}
</head>
<body>
<a class="skip" href="#contenu">Aller au contenu</a>
<div class="demo-bar" role="note">Site de démonstration conçu par <strong>Lorano</strong> : ce cabinet est fictif. <a href="/#contact">Je veux un site comme celui-ci →</a></div>
'''


def header(active):
    links = []
    for href, label in NAV:
        cur = ' aria-current="page"' if active == href else ''
        links.append(f'<a class="link" href="{href}"{cur}>{label}</a>')
    return f'''<header class="site-header">
  <div class="wrap header-in">
    <a class="brand" href="index.html" aria-label="{FIRM_H} — Accueil">
      <strong>Lauzière <i>&amp;</i> Barrère</strong><span>Avocats · Barreau des Landes</span>
    </a>
    <nav class="nav" id="nav" aria-label="Navigation principale">
      {''.join(links)}
      <a class="tel" href="tel:{PHONE_HREF}">{PHONE}</a>
      <a class="btn btn-sm" href="contact.html"><span>Rendez-vous</span><span class="arr" aria-hidden="true">→</span></a>
    </nav>
    <button class="burger" id="burger" aria-expanded="false" aria-controls="nav" aria-label="Ouvrir le menu"><span></span><span></span><span></span></button>
  </div>
</header>
'''


def cta_band(title='Un avocat à vos côtés, dès le premier rendez-vous.', text='Exposez-nous votre situation : nous vous disons en toute franchise ce qui est possible, dans quel délai et à quel coût.'):
    return f'''<section class="cta-band">
  <div class="wrap cta-in">
    <div class="rv">
      <h2>{title}</h2>
      <p>{text}</p>
    </div>
    <div class="cta-actions rv" style="--d:.1s">
      <a class="btn" href="contact.html"><span>Prendre rendez-vous</span><span class="arr" aria-hidden="true">→</span></a>
      <a class="btn light" href="tel:{PHONE_HREF}">{PHONE}</a>
    </div>
  </div>
</section>
'''


def footer():
    dom = ''.join(f'<li><a href="{d["slug"]}.html">{d["name"]}</a></li>' for d in DOMAINS)
    return f'''<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <a class="brand" href="index.html" aria-label="{FIRM_H} — Accueil"><strong>Lauzière <i>&amp;</i> Barrère</strong><span>Avocats · Barreau des Landes</span></a>
        <p style="margin-top:1.2rem;max-width:34ch">Cabinet indépendant au barreau des Landes. Droit de la famille, du travail, pénal, immobilier et des affaires.</p>
      </div>
      <div><h4>Domaines</h4><ul>{dom}</ul></div>
      <div><h4>Le cabinet</h4><ul>
        <li><a href="le-cabinet.html">Qui sommes-nous</a></li>
        <li><a href="honoraires.html">Honoraires</a></li>
        <li><a href="actualites.html">Actualités</a></li>
        <li><a href="contact.html">Contact</a></li>
        <li><a href="mentions-legales.html">Mentions légales</a></li>
      </ul></div>
      <div><h4>Nous trouver</h4>
        <p>{ADDRESS}</p>
        <p><a href="tel:{PHONE_HREF}">{PHONE}</a></p>
        <p>Lundi – vendredi<br>9 h – 12 h 30 · 14 h – 18 h</p>
      </div>
    </div>
    <div class="foot-bottom">
      <span>© 2026 {FIRM_H} — cabinet fictif.</span>
      <span>Site de démonstration réalisé par <a href="/">Lorano</a> · <a href="/#contact">Créer le vôtre</a></span>
    </div>
  </div>
</footer>
<nav class="mbar" aria-label="Contact rapide">
  <a href="tel:{PHONE_HREF}">Appeler</a>
  <a class="p" href="contact.html">Rendez-vous</a>
</nav>
<script src="app.js" defer></script>
</body>
</html>
'''


def fr_typo(html):
    """Espaces insécables avant : ; ? ! € et autour des guillemets, hors balises et scripts."""
    import re
    def fix(text):
        text = re.sub(r' ([:;?!»€])', '&nbsp;\\1', text)
        text = text.replace('« ', '«&nbsp;')
        return text
    parts = re.split(r'(<script.*?</script>|<[^>]+>)', html, flags=re.S)
    return ''.join(p if (p.startswith('<')) else fix(p) for p in parts)


def page(filename, title, desc, active, body, extra=''):
    html = head(title, desc, extra) + header(active) + '<main id="contenu">\n' + body + '\n</main>\n' + footer()
    html = fr_typo(html)
    with open(os.path.join(OUT, filename), 'w', encoding='utf-8') as f:
        f.write(html)


def page_hero(crumbs, eyebrow, title, lead):
    c = ' <span aria-hidden="true">/</span> '.join(crumbs)
    return f'''<section class="page-hero">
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


def dcards(delay_step=0.07):
    out = []
    for i, d in enumerate(DOMAINS):
        out.append(f'''<a class="dcard rv" style="--d:{i * delay_step:.2f}s" href="{d['slug']}.html">
  {icon(d['icon'])}
  <h3>{d['name']}</h3>
  <p>{d['short']}</p>
  <span class="go">En savoir plus →</span>
</a>''')
    return '<div class="domains">' + ''.join(out) + '</div>'


TEAM = [
    ('C', 'Me Claire Lauzière', 'Avocate associée · fondatrice',
     'Avocate au barreau des Landes depuis 2009, elle a fondé le cabinet avec la conviction qu’un client bien informé est un client mieux défendu. Elle intervient en droit de la famille et en droit pénal.',
     ['Famille', 'Pénal', 'Médiation']),
    ('T', 'Me Thomas Barrère', 'Avocat associé',
     'Après plusieurs années comme juriste en entreprise, il a rejoint le barreau en 2013. Il conseille salariés, dirigeants et employeurs en droit du travail et en droit des affaires.',
     ['Travail', 'Affaires', 'Contrats']),
    ('I', 'Me Inès Castaing', 'Avocate collaboratrice',
     'Elle a prêté serment en 2020 et prend en charge les dossiers de droit immobilier et participe aux dossiers de droit de la famille, avec une attention particulière au suivi des clients.',
     ['Immobilier', 'Famille', 'Voisinage']),
]


def team_cards(short=False):
    out = []
    for i, (ini, name, role, bio, tags) in enumerate(TEAM):
        tg = ''.join(f'<li>{t}</li>' for t in tags)
        p = '' if short else f'<p>{bio}</p>'
        out.append(f'''<article class="member rv" style="--d:{i * .1:.1f}s">
  <div class="portrait" aria-hidden="true"><span>{ini}</span></div>
  <div class="body"><h3>{name}</h3><div class="role">{role}</div>{p}<ul class="tags">{tg}</ul></div>
</article>''')
    return '<div class="team">' + ''.join(out) + '</div>'


def post_cards(items):
    out = []
    for i, a in enumerate(items):
        out.append(f'''<a class="post rv" style="--d:{i * .1:.1f}s" href="{a['slug']}.html">
  <div class="thumb has-photo">{photo(ARTICLE_PHOTO[a['slug']])}</div>
  <div class="body"><span class="meta">{a['cat']} · {a['date']}</span><h3>{a['title']}</h3><p>{a['excerpt']}</p><span class="textlink">Lire l’article →</span></div>
</a>''')
    return '<div class="posts">' + ''.join(out) + '</div>'


# ---------- Photos (Unsplash, licence libre) ----------
# Fichiers dans tools/demo-cabinet/img/, copiés vers demos/cabinet-lauziere/assets/img/.
PHOTOS = {
    'couple': ('Couple de seniors lisant ensemble un document', 1100, 733),
    'signature': ('Main qui signe un document sur un bureau', 1100, 733),
    'tribunal': ('Salle d’audience en boiseries avec rideau rouge', 1100, 733),
    'maison': ('Maison individuelle entourée d’un jardin', 1100, 733),
    'poignee': ('Poignée de main entre deux personnes lors d’un rendez-vous', 1100, 733),
    'bibliotheque': ('Bibliothèque ancienne et bustes de penseurs', 1100, 733),
    'justice': ('Statue de la Justice tenant une balance', 1400, 787),
}
DOMAIN_PHOTO = {'droit-de-la-famille': 'couple', 'droit-du-travail': 'signature', 'droit-penal': 'tribunal',
                'droit-immobilier': 'maison', 'droit-des-affaires': 'poignee'}
ARTICLE_PHOTO = {'actu-contester-un-licenciement': 'signature', 'actu-divorce-consentement-mutuel': 'couple',
                 'actu-garde-a-vue-vos-droits': 'tribunal'}


def photo(name, lazy=True):
    alt, w, h = PHOTOS[name]
    return (f'<img src="assets/img/{name}.jpg" alt="{alt}" width="{w}" height="{h}" decoding="async"'
            + (' loading="lazy"' if lazy else '') + '>')


# ---------- Pages ----------
SITUATIONS = [
    ('droit-de-la-famille', 'Je divorce ou je me sépare', 'Enfants, pension, logement, partage : savoir ce qui vous attend et décider sereinement.'),
    ('droit-du-travail', 'Je suis licencié(e) ou en conflit au travail', 'Licenciement, rupture conventionnelle, harcèlement, salaires impayés : vos droits et les délais à respecter.'),
    ('droit-penal', 'Je suis en garde à vue, ou un proche l’est', 'Un avocat dès les premières heures. Victimes aussi : plainte, indemnisation, audience.'),
    ('droit-immobilier', 'J’ai un litige de logement, de bail ou de travaux', 'Loyers impayés, congé, voisinage, vice caché, malfaçons : on règle, à l’amiable d’abord.'),
    ('droit-des-affaires', 'Je dirige une entreprise ou je m’installe', 'Société, associés, contrats, impayés : des conseils concrets pour les TPE et les artisans.'),
]

HOME_FAQ = [
    ('Combien coûte le premier rendez-vous ?', '90 € TTC pour 45 minutes, au cabinet ou en visioconférence. Le prix vous est annoncé avant de réserver. Si vous avez une assurance protection juridique, elle peut en prendre une partie en charge : nous vous aidons à le vérifier.'),
    ('Ce premier rendez-vous m’engage-t-il ?', 'Non. Vous exposez votre situation, nous vous expliquons vos options, les délais, les risques et le coût. Vous repartez avec une orientation claire et vous décidez ensuite, librement, de nous confier ou non votre dossier.'),
    ('Et si je n’ai pas les moyens ?', 'Selon vos ressources, l’aide juridictionnelle peut prendre en charge tout ou partie des frais. Un paiement échelonné peut aussi être convenu. Parlons-en dès l’appel : mieux vaut le savoir avant que renoncer.'),
    ('Puis-je consulter en visioconférence ?', 'Oui. Utile si vous travaillez, si vous êtes loin de Mont-de-Marsan ou si vous préférez ne pas vous déplacer. Le rendez-vous est aussi confidentiel qu’au cabinet.'),
]


def build_index():
    ld = {
        '@context': 'https://schema.org', '@type': 'LegalService', 'name': FIRM,
        'description': 'Cabinet d’avocats fictif (site de démonstration Lorano) : droit de la famille, du travail, pénal, immobilier et des affaires.',
        'address': {'@type': 'PostalAddress', 'streetAddress': '12 rue des Arènes', 'postalCode': '40000', 'addressLocality': 'Mont-de-Marsan', 'addressCountry': 'FR'},
        'telephone': PHONE_HREF, 'areaServed': 'Landes',
    }
    extra = '\n  <script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>'
    sit_links = ''.join(f'<li><a href="{slug}.html"><span>{label}</span><b aria-hidden="true">→</b></a></li>' for slug, label, _ in SITUATIONS)
    sit_rows = ''.join(
        f'''<a class="rv" style="--d:{i * .05:.2f}s" href="{slug}.html"><span class="num">{i + 1:02d}</span><div><h3>{label}</h3><p>{txt}</p></div><span class="go">Voir comment on vous aide</span></a>'''
        for i, (slug, label, txt) in enumerate(SITUATIONS))
    body = f'''<section class="hero">
  <div class="wrap hero-grid">
    <div class="stagger">
      <span class="eyebrow">Avocats à Mont-de-Marsan</span>
      <h1>Un problème juridique ? <em>Un avocat vous reçoit sous&nbsp;48&nbsp;h.</em></h1>
      <p class="lead">Divorce, licenciement, garde à vue, litige de logement ou d’entreprise : nous vous écoutons, vous expliquons vos options et vous annonçons nos honoraires avant d’agir.</p>
      <div class="hero-cta">
        <a class="btn" href="contact.html"><span>Prendre rendez-vous</span><span class="arr" aria-hidden="true">→</span></a>
        <a class="btn light" href="tel:{PHONE_HREF}">{PHONE}</a>
      </div>
      <ul class="proof"><li>1<sup>er</sup> rendez-vous : 90&nbsp;€, 45 min</li><li>Honoraires écrits avant d’agir</li><li>Secret professionnel</li></ul>
    </div>
    <aside class="situations" aria-labelledby="sit-title">
      <h2 id="sit-title">Quelle est votre situation&nbsp;?</h2>
      <ul>{sit_links}</ul>
      <p class="urgent-line">En garde à vue ? <a href="tel:{PHONE_HREF}">Appelez maintenant : {PHONE}</a></p>
    </aside>
  </div>
</section>
<section class="trust" aria-label="Nos engagements">
  <div class="wrap"><ul>
    <li><strong>48 h</strong>pour obtenir un rendez-vous</li>
    <li><strong>90 €</strong>le premier rendez-vous de 45 minutes, prix annoncé</li>
    <li><strong>100 %</strong>des honoraires fixés par écrit avant de commencer</li>
    <li><strong>2009</strong>cabinet indépendant, inscrit au barreau des Landes</li>
  </ul></div>
</section>

<section class="section">
  <div class="wrap">
    <div class="head rv"><span class="eyebrow">Votre situation</span><h2>Dites-nous ce qui vous arrive. <em>Nous vous disons quoi faire.</em></h2></div>
    <div class="sit-list">{sit_rows}</div>
  </div>
</section>

<section class="section dark">
  <div class="wrap">
    <div class="head rv"><span class="eyebrow">Comment ça se passe</span><h2>Trois étapes, <em>sans jargon.</em></h2></div>
    <ol class="steps">
      <li class="rv"><span class="n">1</span><h3>Vous appelez ou réservez</h3><p>Un rendez-vous sous 48 h ouvrées, au cabinet ou en visioconférence. Le prix est annoncé avant de réserver.</p></li>
      <li class="rv" style="--d:.12s"><span class="n">2</span><h3>Nous faisons le point</h3><p>Vous exposez votre situation. Nous vous expliquons vos options, leurs délais, leurs risques et leur coût. Rien n’est jugé.</p></li>
      <li class="rv" style="--d:.24s"><span class="n">3</span><h3>Vous décidez</h3><p>Si vous nous confiez votre dossier, une convention d’honoraires écrite fixe la mission et le prix. Vous êtes informé à chaque étape.</p></li>
    </ol>
  </div>
</section>

<section class="section">
  <div class="wrap cols-2">
    <div class="rv">
      <span class="eyebrow">Honoraires</span>
      <h2>Le prix, <em>avant d’agir.</em></h2>
      <p class="lead" style="margin:1.1rem 0 1.4rem">Pas de mauvaise surprise : chaque dossier fait l’objet d’une convention écrite qui précise la mission et le mode de calcul des honoraires.</p>
      <ul class="checks" style="margin-bottom:2rem">
        <li>Convention d’honoraires remise avant le début de la mission</li>
        <li>Forfait, taux horaire ou formule mixte selon le dossier</li>
        <li>Aide juridictionnelle et protection juridique étudiées avec vous</li>
      </ul>
      <a class="btn" href="honoraires.html"><span>Comprendre nos honoraires</span><span class="arr" aria-hidden="true">→</span></a>
    </div>
    <div class="rv" style="--d:.12s">
      <div class="price">
        <div class="price-row"><div><strong>Premier rendez-vous</strong><br><span>45 minutes, cabinet ou visioconférence</span></div><span></span><b>90 €</b></div>
        <div class="price-row"><div><strong>Consultation de suivi</strong><br><span>30 minutes</span></div><span></span><b>60 €</b></div>
        <div class="price-row"><div><strong>Dossier contentieux</strong><br><span>Devis après étude du dossier</span></div><span></span><b>Devis</b></div>
      </div>
      <p class="note">Montants indicatifs, TTC — cabinet fictif, site de démonstration.</p>
    </div>
  </div>
</section>

<section class="section alt">
  <div class="wrap cols-2">
    <div class="rv">
      <span class="eyebrow">Vos questions</span>
      <h2>Ce que l’on nous demande <em>avant d’appeler.</em></h2>
      <p class="lead" style="margin-top:1.1rem">Prix, engagement, visioconférence : les réponses aux hésitations les plus fréquentes.</p>
      <figure class="phot" style="margin-top:2rem">{photo('couple')}</figure>
    </div>
    <div class="rv" style="--d:.12s">{faq_html(HOME_FAQ)}</div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="split">
      <div class="head rv"><span class="eyebrow">L’équipe</span><h2>Qui s’occupera <em>de votre dossier.</em></h2></div>
      <a class="textlink rv" href="le-cabinet.html">Rencontrer l’équipe →</a>
    </div>
    {team_cards(short=True)}
  </div>
</section>

<section class="section alt">
  <div class="wrap">
    <div class="split">
      <div class="head rv"><span class="eyebrow">Actualités</span><h2>Comprendre <em>vos droits.</em></h2></div>
      <a class="textlink rv" href="actualites.html">Toutes les actualités →</a>
    </div>
    {post_cards(ARTICLES)}
  </div>
</section>

{cta_band('Parlons de votre situation.', 'Un premier rendez-vous sous 48 h, au cabinet ou en visioconférence. En garde à vue, appelez directement.')}'''
    page('index.html', f'{FIRM} — Avocats à Mont-de-Marsan (site de démonstration)',
         'Site de démonstration : cabinet d’avocats fictif à Mont-de-Marsan. Premier rendez-vous sous 48 h, honoraires annoncés avant d’agir.', '', body, extra)


def build_cabinet():
    body = page_hero([f'<a href="index.html">Accueil</a>', 'Le cabinet'], 'Le cabinet',
                     'Un cabinet à taille humaine, indépendant.',
                     'Depuis 2009, nous accompagnons particuliers, familles et entreprises des Landes avec une conviction : le droit est plus efficace quand il est expliqué.')
    body += f'''
<section class="section">
  <div class="wrap cols-2">
    <div class="prose rv">
      <figure class="phot">{photo('bibliotheque', lazy=False)}</figure>
      <h2>Notre histoire</h2>
      <p>Le cabinet a été fondé en 2009 par Me Claire Lauzière, rejointe en 2013 par Me Thomas Barrère. Il a grandi sans jamais perdre ce qui fait sa différence : chaque dossier est suivi par un avocat identifié, que vous pouvez joindre directement.</p>
      <p>Nous avons choisi de ne pas être généralistes à tout prix. Nos cinq domaines d’intervention se répondent : une séparation a des conséquences patrimoniales, un litige de travail peut s’accompagner d’une procédure pénale, un chef d’entreprise a aussi une vie de famille.</p>
      <p>Cette vision d’ensemble nous permet de vous donner des conseils cohérents, et de vous orienter vers un confrère ou un autre professionnel lorsque votre dossier l’exige.</p>
    </div>
    <div class="values rv" style="--d:.1s">
      <div><h3>Indépendance</h3><p>Nous ne conseillons que vous. Aucun intérêt autre que le vôtre ne guide nos recommandations.</p></div>
      <div><h3>Secret professionnel</h3><p>Ce que vous nous confiez est protégé. C’est la base de la relation de confiance.</p></div>
      <div><h3>Transparence</h3><p>Honoraires annoncés, étapes expliquées, délais réalistes. Pas de promesse de résultat.</p></div>
      <div><h3>Disponibilité</h3><p>Un rendez-vous sous 48 h ouvrées, et un point régulier sur l’avancement de votre dossier.</p></div>
    </div>
  </div>
</section>

<section class="section alt">
  <div class="wrap">
    <div class="head rv"><span class="eyebrow">L’équipe</span><h2>Les avocats du cabinet.</h2></div>
    {team_cards()}
  </div>
</section>

<section class="section">
  <div class="wrap cols-2">
    <div class="rv">
      <span class="eyebrow">Notre déontologie</span>
      <h2 style="font-size:clamp(2rem,4vw,3rem);font-weight:500">Une profession encadrée, pour votre protection.</h2>
      <figure class="phot" style="margin-top:2rem">{photo('justice')}</figure>
    </div>
    <div class="prose rv" style="--d:.1s">
      <p>Les avocats sont soumis à des règles professionnelles strictes : secret professionnel, indépendance, prévention des conflits d’intérêts, loyauté envers le client et respect de la partie adverse.</p>
      <ul class="checks">
        <li>Inscription au barreau des Landes</li>
        <li>Assurance de responsabilité civile professionnelle</li>
        <li>Possibilité de recourir au médiateur de la consommation de la profession d’avocat</li>
        <li>Formation continue obligatoire</li>
      </ul>
    </div>
  </div>
</section>

{cta_band()}'''
    page('le-cabinet.html', f'Le cabinet — {FIRM}', 'Présentation du cabinet fictif Lauzière & Barrère : histoire, valeurs et équipe d’avocats.', 'le-cabinet.html', body)


def build_domaines():
    body = page_hero(['<a href="index.html">Accueil</a>', 'Domaines'], 'Domaines d’intervention',
                     'Cinq domaines, une même exigence.',
                     'Choisissez le domaine qui correspond à votre situation. Si vous hésitez, un premier rendez-vous permet de clarifier votre besoin.')
    body += f'''
<section class="section">
  <div class="wrap">
    {dcards()}
  </div>
</section>
<section class="section alt">
  <div class="wrap cols-2">
    <div class="rv"><span class="eyebrow">Pas sûr du domaine ?</span><h2 style="font-size:clamp(2rem,4vw,3rem);font-weight:500">Une situation, souvent plusieurs questions juridiques.</h2></div>
    <div class="prose rv" style="--d:.1s"><p>Un licenciement peut s’accompagner d’un conflit de logement, un divorce d’une cession de parts de société. Lors du premier rendez-vous, nous identifions toutes les questions en jeu et les traitons dans le bon ordre.</p><a class="textlink" href="contact.html">Prendre rendez-vous →</a></div>
  </div>
</section>
{cta_band()}'''
    page('domaines.html', f'Domaines d’intervention — {FIRM}', 'Droit de la famille, du travail, pénal, immobilier et des affaires : les domaines d’intervention du cabinet.', 'domaines.html', body)


def build_domain(d):
    cases = ''.join(f'<li>{c}</li>' for c in d['cases'])
    steps = ''.join(f'<li><span class="n">{i + 1}</span><h3>{t}</h3><p>{p}</p></li>' for i, (t, p) in enumerate(d['steps']))
    others = ''.join(
        f'<a href="{o["slug"]}.html"{" aria-current=\"page\"" if o["slug"] == d["slug"] else ""}>{o["name"]}</a>' for o in DOMAINS)
    body = page_hero(['<a href="index.html">Accueil</a>', '<a href="domaines.html">Domaines</a>', d['name']],
                     'Domaine d’intervention', d['name'], d['intro'])
    body += f'''
<section class="section">
  <div class="wrap layout">
    <div class="prose">
      <figure class="phot rv">{photo(DOMAIN_PHOTO[d['slug']], lazy=False)}</figure>
      <div class="rv">
        <h2>Dans quels cas nous consulter</h2>
        <ul class="checks">{cases}</ul>
      </div>
      <div class="rv">
        <h2>Comment nous intervenons</h2>
        <ol class="steps">{steps}</ol>
      </div>
      <div class="rv">
        <h2>Questions fréquentes</h2>
        {faq_html(d['faq'])}
        <p class="disclaimer">Ces informations sont générales et ne remplacent pas une consultation : chaque situation est particulière. Le droit évolue ; seul un avocat peut apprécier votre dossier au regard des textes en vigueur.</p>
      </div>
    </div>
    <aside class="aside">
      <div class="card-cta rv"><h3>Parlons de votre situation</h3><p>Premier rendez-vous sous 48 h ouvrées, au cabinet ou en visioconférence.</p><a class="btn" href="contact.html"><span>Prendre rendez-vous</span><span class="arr" aria-hidden="true">→</span></a><a class="tel" href="tel:{PHONE_HREF}">{PHONE}</a></div>
      <div class="card-list rv" style="--d:.1s"><h3>Tous nos domaines</h3>{others}</div>
    </aside>
  </div>
</section>
{cta_band()}'''
    page(d['slug'] + '.html', f'{d["name"]} — {FIRM}', d['short'], 'domaines.html', body)


def build_honoraires():
    body = page_hero(['<a href="index.html">Accueil</a>', 'Honoraires'], 'Honoraires',
                     'Des honoraires clairs, annoncés dès le départ.',
                     'Nous croyons qu’un client qui sait ce que coûte son dossier peut décider sereinement. Voici comment nous travaillons.')
    body += f'''
<section class="section">
  <div class="wrap cols-2">
    <div class="prose rv">
      <h2>Nos principes</h2>
      <p>Avant toute mission, nous vous remettons une <strong>convention d’honoraires</strong> écrite. Elle précise ce que nous ferons pour vous, le mode de calcul de nos honoraires et les frais éventuels (huissier, expert, greffe, déplacements).</p>
      <p>Les honoraires sont librement fixés avec vous, en fonction notamment de la difficulté de l’affaire, du temps à y consacrer et de votre situation.</p>
      <p>Nous vous informons en cours de dossier de l’évolution prévisible des coûts.</p>
    </div>
    <div class="price rv" style="--d:.1s">
      <div class="price-row"><div><strong>Premier rendez-vous</strong><br><span>45 minutes, cabinet ou visioconférence</span></div><span></span><b>90 €</b></div>
      <div class="price-row"><div><strong>Consultation de suivi</strong><br><span>30 minutes</span></div><span></span><b>60 €</b></div>
      <div class="price-row"><div><strong>Rédaction d’un acte simple</strong><br><span>Statuts, contrat, courrier de mise en demeure</span></div><span></span><b>Devis</b></div>
      <div class="price-row"><div><strong>Dossier contentieux</strong><br><span>Après étude du dossier</span></div><span></span><b>Devis</b></div>
    </div>
  </div>
  <div class="wrap"><p class="note">Montants indicatifs, TTC — cabinet fictif, site de démonstration. Ils ne constituent pas un engagement.</p></div>
</section>

<section class="section alt">
  <div class="wrap">
    <div class="head rv"><span class="eyebrow">Les modes de rémunération</span><h2>Chaque dossier a sa formule.</h2></div>
    <div class="values rv">
      <div><h3>Honoraire forfaitaire</h3><p>Un montant fixe pour une mission définie : rédaction d’un acte, divorce par consentement mutuel, assistance à une audience.</p></div>
      <div><h3>Temps passé</h3><p>Un taux horaire convenu à l’avance, adapté aux dossiers dont la durée est difficile à prévoir.</p></div>
      <div><h3>Honoraire de résultat</h3><p>Il peut s’ajouter à un honoraire fixe ou au temps passé, en fonction du résultat obtenu. Il ne peut pas être la seule rémunération de l’avocat.</p></div>
      <div><h3>Aide juridictionnelle et protection juridique</h3><p>Selon vos ressources, l’État peut prendre en charge tout ou partie des frais. Votre assurance peut aussi couvrir une partie des honoraires : nous vous aidons à vérifier vos contrats.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap layout">
    <div class="prose rv">
      <h2>Questions sur les honoraires</h2>
      {faq_html([
        ('Le premier rendez-vous engage-t-il ?', 'Non. Il sert à comprendre votre situation et à vous dire si, et comment, nous pouvons vous aider. Vous décidez ensuite librement de nous confier ou non votre dossier.'),
        ('Les frais de justice sont-ils compris dans les honoraires ?', 'Non. Les honoraires rémunèrent l’avocat. Les frais de procédure (huissier, expert, greffe) sont distincts et vous sont détaillés dans la convention.'),
        ('Puis-je payer en plusieurs fois ?', 'Un échelonnement peut être convenu selon votre situation. Parlons-en dès le premier rendez-vous.'),
      ])}
    </div>
    <aside class="aside"><div class="card-cta rv"><h3>Un devis personnalisé</h3><p>Décrivez-nous votre dossier : nous vous répondons avec une estimation claire.</p><a class="btn" href="contact.html"><span>Demander un devis</span><span class="arr" aria-hidden="true">→</span></a></div></aside>
  </div>
</section>
{cta_band()}'''
    page('honoraires.html', f'Honoraires — {FIRM}', 'Convention d’honoraires, forfait, temps passé, aide juridictionnelle : comment sont calculés les honoraires du cabinet.', 'honoraires.html', body)


def build_actualites():
    body = page_hero(['<a href="index.html">Accueil</a>', 'Actualités'], 'Actualités',
                     'Comprendre vos droits, sans jargon.',
                     'Des articles pratiques rédigés par les avocats du cabinet sur les questions que l’on nous pose le plus souvent.')
    body += f'''
<section class="section">
  <div class="wrap">
    {post_cards(ARTICLES)}
    <p class="note">Ces articles présentent des informations générales et ne constituent pas un conseil juridique personnalisé.</p>
  </div>
</section>
{cta_band()}'''
    page('actualites.html', f'Actualités — {FIRM}', 'Articles pratiques sur le droit du travail, de la famille et le droit pénal.', 'actualites.html', body)


def build_article(a):
    others = ''.join(
        f'<a href="{o["slug"]}.html"{" aria-current=\"page\"" if o["slug"] == a["slug"] else ""}>{o["title"]}</a>' for o in ARTICLES)
    body = page_hero(['<a href="index.html">Accueil</a>', '<a href="actualites.html">Actualités</a>', a['cat']],
                     f'{a["cat"]} · {a["date"]}', a['title'], a['excerpt'])
    body += f'''
<section class="section">
  <div class="wrap layout">
    <article class="prose article rv">
      <figure class="phot">{photo(ARTICLE_PHOTO[a['slug']], lazy=False)}</figure>
      {a['body']}
      <p class="disclaimer">Article d’information générale, daté de {a['date']}. Il ne remplace pas une consultation : le droit évolue et chaque situation est différente.</p>
    </article>
    <aside class="aside">
      <div class="card-cta rv"><h3>Une question sur votre dossier ?</h3><p>Un avocat vous répond lors d’un premier rendez-vous.</p><a class="btn" href="contact.html"><span>Prendre rendez-vous</span><span class="arr" aria-hidden="true">→</span></a><a class="tel" href="tel:{PHONE_HREF}">{PHONE}</a></div>
      <div class="card-list rv" style="--d:.1s"><h3>À lire aussi</h3>{others}</div>
    </aside>
  </div>
</section>
{cta_band()}'''
    page(a['slug'] + '.html', f'{a["title"]} — {FIRM}', a['excerpt'], 'actualites.html', body)


def build_contact():
    opts = ''.join(f'<option>{d["name"]}</option>' for d in DOMAINS) + '<option>Je ne sais pas</option>'
    body = page_hero(['<a href="index.html">Accueil</a>', 'Contact'], 'Contact',
                     'Prenons rendez-vous.',
                     'Décrivez-nous brièvement votre situation : nous vous répondons sous 48 h ouvrées pour fixer un rendez-vous, au cabinet ou en visioconférence.')
    body += f'''
<section class="section">
  <div class="wrap contact-grid">
    <form class="form rv" id="rdv" novalidate>
      <div class="warn">N’indiquez pas ici d’informations très sensibles. Nous les recueillerons lors du rendez-vous, dans le cadre du secret professionnel.</div>
      <div class="row">
        <div class="field"><label for="prenom">Prénom</label><input id="prenom" name="prenom" autocomplete="given-name" required></div>
        <div class="field"><label for="nom">Nom</label><input id="nom" name="nom" autocomplete="family-name" required></div>
      </div>
      <div class="row">
        <div class="field"><label for="email">E-mail</label><input id="email" name="email" type="email" autocomplete="email" required></div>
        <div class="field"><label for="tel">Téléphone <em>(facultatif)</em></label><input id="tel" name="tel" type="tel" autocomplete="tel"></div>
      </div>
      <div class="field"><label for="domaine">Domaine concerné</label><select id="domaine" name="domaine">{opts}</select></div>
      <div class="field"><label for="message">Votre situation en quelques lignes</label><textarea id="message" name="message" required></textarea></div>
      <label class="consent"><input type="checkbox" required> <span>J’accepte que mes données soient utilisées pour traiter ma demande de rendez-vous.</span></label>
      <button class="btn" type="submit"><span>Envoyer ma demande</span><span class="arr" aria-hidden="true">→</span></button>
      <p class="form-msg" id="form-msg" role="status"></p>
    </form>
    <div class="info rv" style="--d:.1s">
      <div><h3>Le cabinet</h3><p class="big">{ADDRESS}</p><p style="margin-top:.4rem">Accessible aux personnes à mobilité réduite. Stationnement public à proximité.</p></div>
      <div><h3>Nous joindre</h3><p class="big"><a href="tel:{PHONE_HREF}">{PHONE}</a></p><p>{EMAIL}</p></div>
      <div><h3>Horaires</h3>
        <table class="hours"><tbody>
          <tr><td>Lundi – jeudi</td><td>9 h – 12 h 30 · 14 h – 18 h</td></tr>
          <tr><td>Vendredi</td><td>9 h – 12 h 30 · 14 h – 17 h</td></tr>
          <tr><td>Samedi – dimanche</td><td>Fermé</td></tr>
        </tbody></table>
      </div>
      <div class="urgent"><h3>Urgence pénale</h3><p>Vous ou un proche êtes en garde à vue ? Appelez directement le cabinet : nous intervenons dans les meilleurs délais.</p></div>
    </div>
  </div>
</section>'''
    page('contact.html', f'Contact et rendez-vous — {FIRM}', 'Prendre rendez-vous avec le cabinet : formulaire, adresse, téléphone et horaires.', 'contact.html', body)


def build_mentions():
    body = page_hero(['<a href="index.html">Accueil</a>', 'Mentions légales'], 'Informations légales', 'Mentions légales.',
                     'Ce site est une démonstration réalisée par Lorano. Le cabinet présenté est fictif.')
    body += f'''
<section class="section">
  <div class="wrap">
    <div class="prose article">
      <h2>Site de démonstration</h2>
      <p>Ce site est un exemple de réalisation conçu par Lorano pour son portfolio. Le « {FIRM_H} », ses avocats, son adresse, ses coordonnées, ses tarifs et ses articles sont fictifs. Toute ressemblance avec un cabinet existant serait fortuite. Aucun message envoyé via le formulaire n’est transmis.</p>
      <p>Les contenus juridiques sont donnés à titre d’illustration et d’information générale ; ils ne constituent pas un conseil juridique.</p>
      <h2>Crédits photos</h2>
      <p>Les photographies de ce site de démonstration proviennent d’Unsplash (licence libre). Elles illustrent l’ambiance du métier et ne représentent ni de vrais clients ni les avocats du cabinet fictif.</p>
      <h2>Ce que contiendrait un site réel</h2>
      <p>Pour un cabinet d’avocats réel, les mentions légales indiquent notamment :</p>
      <ul>
        <li>la dénomination du cabinet, sa forme juridique, son capital, son numéro d’immatriculation et son adresse ;</li>
        <li>le nom du directeur de la publication et les coordonnées de contact ;</li>
        <li>le barreau d’inscription, le titre professionnel et l’État où il a été octroyé ;</li>
        <li>la référence aux règles professionnelles applicables (règlement intérieur national de la profession d’avocat) ;</li>
        <li>l’assurance de responsabilité civile professionnelle et sa couverture géographique ;</li>
        <li>les coordonnées du médiateur de la consommation de la profession d’avocat ;</li>
        <li>l’hébergeur du site ;</li>
        <li>la politique de traitement des données personnelles et des cookies.</li>
      </ul>
      <h2>Hébergement</h2>
      <p>Ce site de démonstration est hébergé par Cloudflare, Inc., 101 Townsend Street, San Francisco, CA 94107, États-Unis.</p>
      <h2>Données personnelles et cookies</h2>
      <p>Ce site n’utilise aucun cookie de suivi et ne collecte aucune donnée : le formulaire de contact est une simulation.</p>
      <h2>Réalisation</h2>
      <p><a href="/">Lorano</a> — création de sites vitrines sur mesure dans les Landes et en Aquitaine.</p>
    </div>
  </div>
</section>'''
    page('mentions-legales.html', f'Mentions légales — {FIRM}', 'Mentions légales du site de démonstration du cabinet fictif Lauzière & Barrère.', '', body)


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
    idir = os.path.join(OUT, 'assets', 'img')
    shutil.rmtree(idir, ignore_errors=True)
    shutil.copytree(os.path.join(HERE, 'img'), idir)
    open(os.path.join(OUT, 'favicon.svg'), 'w').write(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="#6b1526"/>'
        '<text x="32" y="50" text-anchor="middle" font-family="Georgia,serif" font-style="italic" font-weight="700" font-size="52" fill="#e3b23c">&amp;</text></svg>')
    build_index()
    build_cabinet()
    build_domaines()
    for d in DOMAINS:
        build_domain(d)
    build_honoraires()
    build_actualites()
    for a in ARTICLES:
        build_article(a)
    build_contact()
    build_mentions()
    n = len([f for f in os.listdir(OUT) if f.endswith('.html')])
    print(f'{n} pages générées dans {os.path.relpath(OUT)}')


if __name__ == '__main__':
    main()
