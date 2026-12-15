#!/usr/bin/env python3
"""Génère le site de démonstration « Dufau Plomberie & Chauffage » (entreprise FICTIVE) dans demos/plomberie-dufau/.
Usage : python3 tools/demo-artisan/build.py
"""
import json
import os
import re
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', '..', 'demos', 'plomberie-dufau')

FIRM = 'Dufau Plomberie & Chauffage'
FIRM_H = 'Dufau Plomberie &amp; Chauffage'
PHONE = '05&nbsp;58&nbsp;00&nbsp;00&nbsp;01'
PHONE_HREF = '+33558000001'
EMAIL = 'contact@dufau-plomberie.example'
ADDRESS = '14 rue des Forgerons<br>40100 Dax'

NAV = [
    ('services.html', 'Services'),
    ('realisations.html', 'Réalisations'),
    ('aides-financement.html', 'Aides'),
    ('conseils.html', 'Conseils'),
    ('entreprise.html', 'L’entreprise'),
]

# ---------- Icônes ----------
ICONS = {
    'goutte': '<path d="M24 5C17 15 11 22 11 30a13 13 0 0 0 26 0C37 22 31 15 24 5z"/><path d="M18 31a6 6 0 0 0 6 6"/>',
    'flamme': '<path d="M24 4c3 8 11 12 11 22a11 11 0 0 1-22 0c0-5 2-8 5-11 0 4 2 6 4 7 1-6 0-12 2-18z"/><path d="M24 40a5 5 0 0 1-5-5c0-3 3-5 5-8 2 3 5 5 5 8a5 5 0 0 1-5 5z"/>',
    'pac': '<rect x="5" y="8" width="38" height="32" rx="4"/><circle cx="24" cy="24" r="9"/><path d="M24 24l5-6M24 24l-6-5M24 24l1 8"/><path d="M10 13h4M34 13h4"/>',
    'bain': '<path d="M5 25h38v4a11 11 0 0 1-11 11H16A11 11 0 0 1 5 29z"/><path d="M11 25V12a5 5 0 0 1 10 0"/><path d="M12 40l-2 4M36 40l2 4"/>',
    'cle': '<path d="M31 6a10 10 0 0 0-9 14L7 35a4.5 4.5 0 0 0 6.400 6.400L28 26.500A10 10 0 0 0 42 17l-7 7-6-1-1-6 7-7z"/>',
    'doc': '<path d="M12 5h17l8 8v30H12z"/><path d="M29 5v8h8M18 22h14M18 28h14M18 34h8"/>',
    'euro': '<circle cx="24" cy="24" r="18"/><path d="M30 17a9 9 0 1 0 0 14M14 22h12M14 27h12"/>',
    'maison': '<path d="M5 24 24 8l19 16"/><path d="M10 21v20h28V21"/><path d="M20 41V29h8v12"/>',
    'horloge': '<circle cx="24" cy="24" r="18"/><path d="M24 12v12l8 5"/>',
}


def icon(name, size=46, cls='ico'):
    return ('<svg class="%s" viewBox="0 0 48 48" width="%d" height="%d" fill="none" stroke="currentColor" '
            'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">%s</svg>'
            % (cls, size, size, ICONS[name]))


BRAND_SVG = ('<svg viewBox="0 0 32 32" fill="none" aria-hidden="true"><path d="M16 3C11.500 9 7 13.500 7 19a9 9 0 0 0 18 0C25 13.500 20.500 9 16 3z" fill="#14110f"/>'
             '<path d="M16 28a5 5 0 0 1-5-5c0-3 3-4.500 5-8 2 3.500 5 5 5 8a5 5 0 0 1-5 5z" fill="#e5432b"/></svg>')



MAP_ART = '''<svg class="mapart" viewBox="0 0 420 420" fill="none" role="img" aria-label="Zone d’intervention autour de Dax : 15 km et 30 km">
  <circle cx="210" cy="210" r="190" fill="rgba(27,95,209,.08)" stroke="#1b5fd1" stroke-width="3" stroke-dasharray="8 9"/>
  <circle cx="210" cy="210" r="105" fill="rgba(255,194,26,.55)" stroke="#14110f" stroke-width="3"/>
  <g stroke="rgba(20,17,15,.14)" stroke-width="1.500"><path d="M20 210h380M210 20v380M76 76l268 268M344 76 76 344"/></g>
  <circle cx="210" cy="210" r="13" fill="#e5432b" stroke="#14110f" stroke-width="3"/>
  <g fill="#14110f"><circle cx="262" cy="176" r="5"/><circle cx="168" cy="250" r="5"/><circle cx="300" cy="258" r="5"/><circle cx="130" cy="150" r="5"/><circle cx="236" cy="286" r="5"/><circle cx="96" cy="262" r="5"/><circle cx="322" cy="128" r="5"/><circle cx="190" cy="108" r="5"/></g>
  <g font-family="'Jost',sans-serif" font-weight="800" font-size="24" fill="#14110f" text-anchor="middle">
    <text x="210" y="256">DAX</text><text x="252" y="340" fill="#1b5fd1" font-size="19">15 KM</text><text x="322" y="358" fill="#1b5fd1" font-size="19">30 KM</text>
  </g>
</svg>'''

# ---------- Contenu : services ----------
SERVICES = [
    {
        'slug': 'depannage-plomberie', 'name': 'Dépannage plomberie', 'icon': 'goutte', 'tag': 'Urgence 7j/7',
        'short': 'Fuite, canalisation bouchée, chauffe-eau en panne : nous intervenons vite, tous les jours.',
        'intro': 'Une fuite n’attend pas. Nous intervenons en urgence, y compris le week-end, pour arrêter les dégâts, sécuriser l’installation puis réparer proprement. Le prix est annoncé avant toute intervention.',
        'cases': [
            'Recherche et réparation de fuites (eau froide, eau chaude, chauffage)',
            'Débouchage de canalisations, éviers, douches et WC',
            'Remplacement de chauffe-eau et de ballons d’eau chaude',
            'Robinetterie, mitigeurs, chasses d’eau, siphons',
            'Dégât des eaux : mise en sécurité et compte rendu pour votre assurance',
            'Groupe de sécurité, réducteur de pression, adoucisseur',
        ],
        'steps': [
            ('Un appel, des conseils', 'Au téléphone, nous vous indiquons comment couper l’eau et limiter les dégâts en attendant notre arrivée.'),
            ('Diagnostic et prix annoncé', 'Sur place, nous identifions la panne puis vous annonçons le prix avant de commencer.'),
            ('Réparation et facture détaillée', 'Réparation soignée, nettoyage du poste de travail et facture détaillée utilisable pour votre assurance.'),
        ],
        'faq': [
            ('Que faire en attendant l’arrivée du plombier ?', 'Fermez le robinet d’arrêt général (souvent près du compteur), coupez l’électricité si l’eau approche du tableau ou de prises, épongez et protégez vos meubles. Prenez quelques photos des dégâts pour votre assurance.'),
            ('Intervenez-vous la nuit et le week-end ?', 'Oui, pour les urgences. Les interventions de nuit, de week-end et de jours fériés sont majorées : le montant exact vous est annoncé au téléphone, avant le déplacement.'),
            ('Pouvez-vous m’aider avec mon assurance ?', 'Nous remettons une facture détaillée et un compte rendu d’intervention décrivant la cause et les réparations. Pensez à déclarer le sinistre à votre assureur dans les délais prévus par votre contrat.'),
        ],
        'prices': [('Déplacement + première demi-heure', 'Zone de 15 km autour de Dax, en semaine', 'dès 89 €'),
                   ('Débouchage de canalisation', 'Hors curage haute pression', 'dès 119 €'),
                   ('Remplacement chauffe-eau 200 L', 'Pose et mise en service comprises', 'dès 890 €')],
    },
    {
        'slug': 'chauffage-chaudiere', 'name': 'Chaudière & chauffage', 'icon': 'flamme', 'tag': '',
        'short': 'Installation, remplacement et dépannage de chaudières gaz, radiateurs et planchers chauffants.',
        'intro': 'Remplacer une vieille chaudière, c’est souvent gagner en confort et alléger sa facture. Nous vous conseillons la solution adaptée à votre logement et nous nous occupons de tout : dépose, pose, mise en service et démarches.',
        'cases': [
            'Remplacement de chaudière gaz à condensation',
            'Dépannage chaudière toutes marques',
            'Radiateurs, robinets thermostatiques, sèche-serviettes',
            'Plancher chauffant : création et réparation',
            'Désembouage et équilibrage de l’installation',
            'Thermostat connecté et régulation',
        ],
        'steps': [
            ('Visite et dimensionnement', 'Nous mesurons, vérifions l’installation existante et dimensionnons la nouvelle chaudière selon vos besoins réels.'),
            ('Devis détaillé', 'Matériel, pose, évacuation de l’ancienne chaudière, mise en service : tout est écrit, sans surprise.'),
            ('Installation et mise en service', 'Pose en une à deux journées, essais, réglages et explication de l’utilisation. Attestation remise en fin de chantier.'),
        ],
        'faq': [
            ('Quand faut-il remplacer sa chaudière ?', 'Une chaudière dure en moyenne 15 à 20 ans. Pannes répétées, consommation en hausse, bruits, pièces introuvables : ce sont les signes qu’il faut y penser. Nous réalisons un diagnostic honnête avant de proposer un remplacement.'),
            ('L’entretien est-il obligatoire ?', 'Oui. Les chaudières de 4 à 400 kW (gaz, fioul, bois) doivent être entretenues chaque année par un professionnel, qui remet une attestation d’entretien.'),
            ('Peut-on installer une chaudière au fioul neuve ?', 'L’installation de chaudières au fioul neuves est en principe interdite depuis juillet 2022. Pour remplacer une chaudière fioul, on se tourne vers une chaudière gaz à condensation, une pompe à chaleur ou une solution hybride : nous comparons les options avec vous.'),
        ],
        'prices': [('Remplacement chaudière gaz à condensation', 'Dépose, fourniture, pose, mise en service', 'dès 3 900 €'),
                   ('Désembouage d’une installation', 'Maison jusqu’à 120 m²', 'dès 490 €'),
                   ('Thermostat connecté', 'Fourniture, pose et paramétrage', 'dès 220 €')],
    },
    {
        'slug': 'pompe-a-chaleur', 'name': 'Pompe à chaleur', 'icon': 'pac', 'tag': 'Éligible aux aides',
        'short': 'Étude, installation et mise en service de pompes à chaleur air/eau et air/air.',
        'intro': 'Une pompe à chaleur capte la chaleur de l’air extérieur pour chauffer votre logement : elle consomme nettement moins d’énergie qu’un chauffage classique. Encore faut-il bien la dimensionner. C’est notre point de départ.',
        'cases': [
            'Pompe à chaleur air/eau en remplacement d’une chaudière',
            'Pompe à chaleur air/air (réversible, chauffage et climatisation)',
            'Étude thermique et dimensionnement',
            'Ballon thermodynamique pour l’eau chaude',
            'Raccordement aux radiateurs ou au plancher chauffant existants',
            'Aide au dossier de financement',
        ],
        'steps': [
            ('Étude de votre logement', 'Surface, isolation, émetteurs existants, consommation actuelle : nous vérifions que la pompe à chaleur est une bonne solution pour vous.'),
            ('Devis et dossier d’aides', 'Un devis clair, avec l’estimation des aides auxquelles vous pouvez prétendre et l’aide au montage du dossier.'),
            ('Installation et suivi', 'Pose de l’unité extérieure et intérieure, mise en service, explication des réglages et visite de contrôle après la première saison.'),
        ],
        'faq': [
            ('Une pompe à chaleur convient-elle à une maison ancienne ?', 'Souvent oui, à condition que l’isolation et les radiateurs soient adaptés. Nous commençons par une étude : si une pompe à chaleur n’est pas pertinente, nous vous le disons.'),
            ('La pompe à chaleur est-elle bruyante ?', 'L’unité extérieure émet un léger bruit de fonctionnement. Son emplacement est choisi pour limiter la gêne, pour vous comme pour vos voisins.'),
            ('Quelles aides existent ?', 'Selon vos revenus et vos travaux, vous pouvez prétendre à des aides comme MaPrimeRénov’ ou aux certificats d’économies d’énergie. Les travaux doivent en général être réalisés par une entreprise qualifiée RGE. Les conditions évoluent : nous vérifions votre éligibilité au moment du devis.'),
        ],
        'prices': [('Pompe à chaleur air/eau', 'Avant déduction des aides, étude comprise', 'dès 11 000 €'),
                   ('Pompe à chaleur air/air bi-split', 'Pose et mise en service comprises', 'dès 4 200 €'),
                   ('Ballon thermodynamique 200 L', 'Fourniture et pose', 'dès 2 600 €')],
    },
    {
        'slug': 'salle-de-bain', 'name': 'Salle de bain', 'icon': 'bain', 'tag': '',
        'short': 'Rénovation clé en main : douche à l’italienne, plomberie, pose des équipements, coordination des corps de métier.',
        'intro': 'Une salle de bain réussie, c’est d’abord de la bonne plomberie. Nous prenons en charge votre projet de A à Z, avec un interlocuteur unique et un planning tenu.',
        'cases': [
            'Douche à l’italienne et receveurs extra-plats',
            'Remplacement d’une baignoire par une douche',
            'Meubles vasque, WC suspendus, robinetterie',
            'Reprise des arrivées et évacuations d’eau',
            'Carrelage et faïence avec nos partenaires',
            'Adaptation pour les seniors et les personnes à mobilité réduite',
        ],
        'steps': [
            ('Visite et projet', 'Nous prenons les mesures, discutons de vos envies et vous proposons un plan adapté à votre budget.'),
            ('Devis et planning', 'Un devis détaillé poste par poste et un calendrier de chantier précis, remis avant de commencer.'),
            ('Travaux et réception', 'Chantier propre et protégé, un seul interlocuteur, puis visite de réception pour valider chaque détail.'),
        ],
        'faq': [
            ('Combien de temps durent les travaux ?', 'À titre indicatif, 5 à 10 jours ouvrés pour remplacer une baignoire par une douche, 2 à 3 semaines pour une rénovation complète. Le planning exact est donné dans le devis.'),
            ('Pouvez-vous gérer le carrelage et l’électricité ?', 'Oui, avec des artisans partenaires que nous coordonnons. Vous n’avez qu’un seul devis et un seul interlocuteur.'),
            ('Existe-t-il des aides pour adapter une salle de bain ?', 'Des aides existent pour adapter un logement à la perte d’autonomie, sous conditions de ressources et selon le projet. Nous vous orientons vers les démarches à faire. Un taux de TVA réduit peut aussi s’appliquer aux travaux dans un logement de plus de deux ans.'),
        ],
        'prices': [('Baignoire remplacée par une douche', 'Dépose, plomberie, pose, finitions', 'dès 3 900 €'),
                   ('Rénovation complète d’une salle d’eau', 'Selon surface et équipements choisis', 'dès 6 500 €'),
                   ('Adaptation senior / PMR', 'Douche extra-plate, barres, siège', 'dès 4 800 €')],
    },
    {
        'slug': 'entretien-contrat', 'name': 'Entretien & contrats', 'icon': 'cle', 'tag': '',
        'short': 'Entretien annuel de chaudière et de pompe à chaleur, attestation remise, contrat avec dépannage prioritaire.',
        'intro': 'Un équipement entretenu consomme moins, tombe moins en panne et dure plus longtemps. Nous prenons en charge l’entretien annuel et vous rappelons chaque année, pour que vous n’y pensiez plus.',
        'cases': [
            'Entretien annuel de chaudière gaz ou fioul, avec attestation',
            'Contrôle et entretien de pompe à chaleur',
            'Détartrage de chauffe-eau et d’adoucisseur',
            'Purge et vérification des radiateurs',
            'Contrat d’entretien avec dépannage prioritaire',
            'Copropriétés et locaux professionnels : contrats sur devis',
        ],
        'steps': [
            ('Choix de la formule', 'Visite ponctuelle ou contrat annuel : nous vous aidons à choisir selon vos équipements.'),
            ('Rappel automatique', 'Chaque année, vous recevez un message pour fixer la date de la visite, à votre convenance.'),
            ('Visite et attestation', 'Contrôle, nettoyage, réglages, essais de fonctionnement et remise de l’attestation d’entretien.'),
        ],
        'faq': [
            ('Quelle est la différence entre une visite et un contrat ?', 'La visite est ponctuelle. Le contrat couvre l’entretien chaque année et vous donne une priorité de dépannage. Il est souvent plus économique si vous avez plusieurs équipements.'),
            ('À quoi sert l’attestation d’entretien ?', 'Elle prouve que votre chaudière a été entretenue dans l’année, ce que votre assureur peut vous demander en cas de sinistre.'),
            ('Que contrôlez-vous pendant la visite ?', 'Combustion et rendement, étanchéité, évacuation des fumées, sécurité, pression de l’installation et état général. Vous recevez un compte rendu écrit.'),
        ],
        'prices': [('Entretien chaudière gaz', 'Visite avec attestation', '120 €'),
                   ('Entretien pompe à chaleur', 'Contrôle d’étanchéité inclus', '160 €'),
                   ('Contrat annuel chaudière', 'Entretien + dépannage prioritaire', '14 €/mois')],
    },
]

# ---------- Réalisations ----------
PROJECTS = [
    ('t2', 'flamme', 'Saint-Paul-lès-Dax', 'Chaudière gaz à condensation, maison de 120 m²', 'Remplacement d’une chaudière de 22 ans, ajout d’un thermostat connecté et désembouage des radiateurs.', '1 jour', 'env. 5 400 €'),
    ('t1', 'bain', 'Dax', 'Salle de bain adaptée pour un couple de seniors', 'Baignoire remplacée par une douche extra-plate de plain-pied, barres d’appui, siège et robinetterie thermostatique.', '8 jours', 'env. 7 200 €'),
    ('t3', 'pac', 'Narrosse', 'Pompe à chaleur air/eau remplaçant une chaudière fioul', 'Étude thermique, pose d’une pompe à chaleur de 10 kW, ballon tampon et conservation des radiateurs existants.', '3 jours', 'env. 14 800 € avant aides'),
    ('t4', 'goutte', 'Mées', 'Fuite encastrée détectée et réparée', 'Recherche de fuite sans casse inutile, réparation de la canalisation et remise en état de la zone ouverte.', '½ journée', 'env. 260 €'),
    ('t5', 'bain', 'Seyresse', 'Rénovation complète d’une salle d’eau de 6 m²', 'Dépose, reprise des évacuations, douche à l’italienne, meuble vasque et WC suspendu, carrelage par notre partenaire.', '12 jours', 'env. 11 500 €'),
    ('t6', 'cle', 'Dax', 'Contrat d’entretien pour une copropriété de 18 logements', 'Entretien annuel de la chaufferie collective, relevés et compte rendu écrit transmis au syndic.', 'Annuel', 'sur devis'),
]

# ---------- Aides ----------
AIDES = [
    ('MaPrimeRénov’', 'Aide de l’État', 'Une aide pour les travaux de rénovation énergétique (pompe à chaleur, isolation, etc.). Son montant dépend de vos revenus et du type de travaux. La demande se fait avant le début du chantier.'),
    ('Certificats d’économies d’énergie (CEE)', 'Primes énergie', 'Des primes versées par des fournisseurs d’énergie pour des travaux qui réduisent votre consommation. Elles peuvent se cumuler avec d’autres aides, selon les conditions en vigueur.'),
    ('Éco-prêt à taux zéro', 'Financement', 'Un prêt sans intérêts pour financer des travaux de rénovation énergétique, sans avance de trésorerie, auprès des banques partenaires.'),
    ('TVA à taux réduit', 'Dès la facture', 'Un taux de 5,5 % peut s’appliquer à certains travaux d’amélioration énergétique, 10 % à d’autres travaux dans un logement de plus de deux ans. Nous appliquons le bon taux sur le devis.'),
]

# ---------- Articles ----------
ARTICLES = [
    {
        'slug': 'conseil-fuite-d-eau-bons-reflexes', 'cat': 'Dépannage', 'icon': 'goutte', 'thumb': 't1', 'date': '20 novembre 2026',
        'title': 'Fuite d’eau : les bons réflexes avant l’arrivée du plombier',
        'excerpt': 'Couper l’eau, protéger, documenter : cinq gestes simples pour limiter les dégâts.',
        'body': '''
<p>Une fuite se déclare rarement au bon moment. Quelques gestes simples permettent de limiter les dégâts en attendant l’arrivée d’un professionnel.</p>
<h2>Les cinq gestes à faire tout de suite</h2>
<ul>
  <li><strong>Fermez le robinet d’arrêt général</strong>, souvent situé près du compteur d’eau ou à l’entrée du logement. Repérez-le dès aujourd’hui, avant d’en avoir besoin.</li>
  <li><strong>Coupez l’électricité</strong> sur la zone concernée si l’eau approche du tableau, de prises ou d’appareils.</li>
  <li><strong>Épongez et protégez</strong> : sortez les objets fragiles, posez des serviettes, un seau sous l’écoulement.</li>
  <li><strong>Prenez des photos</strong> des dégâts et de la source de l’eau pour votre assurance.</li>
  <li><strong>Appelez un plombier</strong> en précisant l’origine de la fuite, sa position et ce que vous avez déjà fait.</li>
</ul>
<h2>Comment savoir si l’on a une fuite cachée ?</h2>
<p>Fermez tous les robinets, puis relevez l’index du compteur. Si, une heure plus tard (ou au matin, après une nuit sans consommation), l’index a bougé, une fuite est probable. Des traces d’humidité, une odeur de moisi ou une facture d’eau anormalement élevée sont d’autres signes.</p>
<h2>Et l’assurance ?</h2>
<p>En cas de dégât des eaux, déclarez le sinistre à votre assureur dans les délais prévus par votre contrat, en général quelques jours ouvrés. Conservez la facture de l’intervention : elle décrit la cause et la réparation.</p>
''',
    },
    {
        'slug': 'conseil-quand-remplacer-sa-chaudiere', 'cat': 'Chauffage', 'icon': 'flamme', 'thumb': 't2', 'date': '4 novembre 2026',
        'title': 'Chaudière : quand faut-il la remplacer ?',
        'excerpt': 'Âge, pannes, consommation : les signes qui doivent vous alerter, et les solutions pour la remplacer.',
        'body': '''
<p>Une chaudière bien entretenue fonctionne longtemps, mais pas éternellement. Comment savoir s’il est temps de changer ?</p>
<h2>Les signaux d’alerte</h2>
<ul>
  <li><strong>L’âge</strong> : une chaudière dure en moyenne 15 à 20 ans. Au-delà, les pièces deviennent plus difficiles à trouver.</li>
  <li><strong>Les pannes à répétition</strong>, des bruits inhabituels, des démarrages difficiles.</li>
  <li><strong>Une consommation qui augmente</strong> sans changement d’habitudes.</li>
  <li><strong>Des radiateurs qui chauffent mal</strong> ou de façon inégale.</li>
</ul>
<h2>Quelles solutions pour la remplacer ?</h2>
<ul>
  <li><strong>Chaudière gaz à condensation</strong> : récupère la chaleur des fumées, consomme moins qu’une ancienne chaudière.</li>
  <li><strong>Pompe à chaleur air/eau</strong> : plus coûteuse à l’installation, mais très économe à l’usage, éligible à certaines aides.</li>
  <li><strong>Solution hybride</strong> : une pompe à chaleur associée à une chaudière d’appoint, pour les logements les plus énergivores.</li>
</ul>
<p>Pour une chaudière au fioul, l’installation d’un équipement neuf est en principe interdite depuis juillet 2022 : le remplacement passe par l’une des solutions ci-dessus.</p>
<h2>Entretien : une obligation annuelle</h2>
<p>Les chaudières de 4 à 400 kW doivent être entretenues chaque année par un professionnel. L’entretien prolonge la vie de l’appareil et fait baisser la consommation.</p>
''',
    },
    {
        'slug': 'conseil-pompe-a-chaleur-ce-quil-faut-savoir', 'cat': 'Pompe à chaleur', 'icon': 'pac', 'thumb': 't3', 'date': '18 octobre 2026',
        'title': 'Pompe à chaleur : ce qu’il faut savoir avant de se lancer',
        'excerpt': 'Fonctionnement, dimensionnement, bruit, aides : les questions à se poser avant de signer.',
        'body': '''
<p>La pompe à chaleur séduit par sa sobriété. Mais toutes les maisons ne s’y prêtent pas de la même façon : voici les questions à se poser.</p>
<h2>Comment ça fonctionne ?</h2>
<p>Une pompe à chaleur air/eau prélève la chaleur de l’air extérieur, même par temps froid, et la transfère au circuit de chauffage. Pour 1 kWh d’électricité consommé, elle restitue plusieurs kWh de chaleur : c’est ce qu’on appelle le coefficient de performance.</p>
<h2>Les points à vérifier</h2>
<ul>
  <li><strong>L’isolation</strong> : plus le logement conserve la chaleur, plus la pompe à chaleur est efficace.</li>
  <li><strong>Les radiateurs</strong> : certains modèles existants conviennent, d’autres demandent des adaptations.</li>
  <li><strong>L’emplacement</strong> de l’unité extérieure : dégagement, distance au voisinage, bruit.</li>
  <li><strong>Le dimensionnement</strong> : une pompe à chaleur trop petite manque de puissance, trop grande, elle s’use plus vite.</li>
</ul>
<h2>Les aides</h2>
<p>Des aides existent pour installer une pompe à chaleur, sous conditions de revenus et de travaux. Elles exigent en général de faire appel à une entreprise qualifiée RGE. Les montants et les règles évoluent : vérifiez-les au moment de votre projet.</p>
<h2>Notre conseil</h2>
<p>Faites réaliser une étude avant de choisir un matériel. C’est elle qui détermine la bonne puissance et vous évite de mauvaises surprises.</p>
''',
    },
]

AVIS = [
    ('Remplacement de chaudière · Saint-Paul-lès-Dax', 'Ponctuels, propres, et le devis final était identique à l’estimation. La chaudière a été posée en une journée.', 'M. D.'),
    ('Dépannage urgent · Dax', 'Appelée un dimanche matin pour une fuite sous l’évier, la personne m’a donné les bons gestes au téléphone puis est arrivée dans la matinée.', 'Mme L.'),
    ('Salle de bain · Seyresse', 'Un seul interlocuteur pour la plomberie, le carrelage et les finitions. Le planning annoncé a été tenu.', 'Famille C.'),
]

COMMUNES = ['Dax', 'Saint-Paul-lès-Dax', 'Narrosse', 'Seyresse', 'Mées', 'Oeyreluy', 'Heugas', 'Tercis-les-Bains', 'Saint-Vincent-de-Paul',
            'Rivière-Saas-et-Gourby', 'Candresse', 'Saint-Pandelon', 'Angoumé', 'Bénesse-lès-Dax', 'Téthieu', 'Gamarde-les-Bains',
            'Pouillon', 'Peyrehorade', 'Saint-Geours-de-Maremne', 'Castets']

TEAM = [
    ('J', 'Julien Dufau', 'Gérant · plombier-chauffagiste', 'A fondé l’entreprise en 2004 après dix ans de métier. Il suit lui-même les chantiers importants et les études de pompes à chaleur.', ['Chauffage', 'Pompes à chaleur', 'Devis']),
    ('S', 'Sophie Dufau', 'Administration et relation clients', 'Elle répond à vos appels, planifie les interventions et s’occupe de vos dossiers d’aides et de vos contrats d’entretien.', ['Planning', 'Aides', 'Contrats']),
    ('K', 'Karim Benali', 'Technicien chauffagiste', 'Spécialiste des chaudières et des pompes à chaleur, il assure aussi les dépannages d’urgence.', ['Chaudières', 'Dépannage', 'Entretien']),
]

# ---------- Gabarits ----------
# ---------- Photos (Unsplash, licence libre) ----------
# Fichiers dans tools/demo-artisan/img/, copiés vers demos/plomberie-dufau/assets/img/.
PHOTOS = {
    'tuyauterie': 'Tuyauterie de chauffage et vannes sur un mur de briques',
    'vanne': 'Canalisation d’eau avec vannes bleues dans une tranchée',
    'chauffe-eau': 'Plombier serrant un raccord sur un chauffe-eau avec une pince multiprise',
    'salle-de-bain': 'Salle de bain lumineuse avec douche vitrée et meuble vasque',
    'baignoire': 'Salle de bain claire avec baignoire îlot et vasque',
    'maison': 'Maison individuelle avec jardin',
    'radiateur': 'Radiateur blanc sous une fenêtre',
    'flamme': 'Flammes bleues du brûleur d’une chaudière gaz',
    'thermostat': 'Thermostat connecté fixé au mur',
    'robinet': 'Main ouvrant un robinet, eau qui jaillit dans l’évier',
}
PROJECT_PHOTO = {'t2': 'flamme', 't1': 'baignoire', 't3': 'maison', 't4': 'vanne', 't5': 'salle-de-bain', 't6': 'tuyauterie'}
SERVICE_PHOTO = {'depannage-plomberie': 'chauffe-eau', 'chauffage-chaudiere': 'radiateur', 'pompe-a-chaleur': 'maison',
                 'salle-de-bain': 'salle-de-bain', 'entretien-contrat': 'thermostat'}
ARTICLE_PHOTO = {'conseil-fuite-d-eau-bons-reflexes': 'robinet', 'conseil-quand-remplacer-sa-chaudiere': 'flamme',
                 'conseil-pompe-a-chaleur-ce-quil-faut-savoir': 'thermostat'}


def photo(name, lazy=True):
    return (f'<img src="assets/img/{name}.jpg" alt="{PHOTOS[name]}" width="1100" height="733" decoding="async"'
            + (' loading="lazy"' if lazy else '') + '>')


def esc_attr(s):
    return s.replace('&', '&amp;').replace('"', '&quot;')


def head(title, desc, extra=''):
    return f'''<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#ffc21a">
  <meta name="robots" content="noindex, nofollow">
  <title>{title.replace('&', '&amp;')}</title>
  <meta name="description" content="{esc_attr(desc)}">
  <link rel="icon" href="favicon.svg" type="image/svg+xml">
  <link rel="preload" href="assets/fonts/jost-normal-400-800-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="style.css">{extra}
</head>
<body>
<a class="skip" href="#contenu">Aller au contenu</a>
<div class="demo-bar" role="note">Site de démonstration conçu par <strong>Lorano</strong> : cette entreprise est fictive. <a href="/#contact">Je veux un site comme celui-ci →</a></div>
'''


def header(active):
    links = []
    for href, label in NAV:
        cur = ' aria-current="page"' if active == href else ''
        links.append(f'<a class="link" href="{href}"{cur}>{label}</a>')
    tel_ico = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4l2 5-2.500 1.500a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/></svg>'
    return f'''<header class="site-header">
  <div class="wrap header-in">
    <a class="brand" href="index.html" aria-label="{FIRM_H} — Accueil">
      <span class="brand-mark">{BRAND_SVG}</span>
      <span class="brand-text"><strong>Dufau</strong><span>Plomberie · Chauffage</span></span>
    </a>
    <nav class="nav" id="nav" aria-label="Navigation principale">
      {''.join(links)}
      <a class="tel" href="tel:{PHONE_HREF}">{tel_ico}<span>{PHONE}</span></a>
      <a class="btn sm" href="devis.html"><span>Devis gratuit</span><span class="arr" aria-hidden="true">→</span></a>
    </nav>
    <button class="burger" id="burger" aria-expanded="false" aria-controls="nav" aria-label="Ouvrir le menu"><span></span><span></span><span></span></button>
  </div>
</header>
'''


def cta_band(title='Un devis gratuit, sans engagement.', text='Décrivez votre besoin en deux minutes : nous vous répondons sous 24 h, et tout de suite si c’est urgent.'):
    return f'''<section class="cta-band">
  <div class="wrap cta-in">
    <div class="rv">
      <h2>{title}</h2>
      <p>{text}</p>
    </div>
    <div class="cta-actions rv" style="--d:.1s">
      <a class="btn" href="devis.html"><span>Demander mon devis</span><span class="arr" aria-hidden="true">→</span></a>
      <a class="btn light" href="tel:{PHONE_HREF}">{PHONE}</a>
    </div>
  </div>
</section>
'''


def footer():
    svc = ''.join(f'<li><a href="{s["slug"]}.html">{s["name"]}</a></li>' for s in SERVICES)
    return f'''<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <a class="brand" href="index.html" aria-label="{FIRM_H} — Accueil">
          <span class="brand-mark">{BRAND_SVG}</span>
          <span class="brand-text"><strong style="color:#fff">Dufau</strong><span>Plomberie · Chauffage</span></span>
        </a>
        <p style="margin-top:1.2rem;max-width:34ch">Plombier-chauffagiste à Dax et dans le sud des Landes : dépannage, chauffage, pompes à chaleur et salles de bain.</p>
      </div>
      <div><h4>Services</h4><ul>{svc}</ul></div>
      <div><h4>L’entreprise</h4><ul>
        <li><a href="entreprise.html">Qui sommes-nous</a></li>
        <li><a href="realisations.html">Réalisations</a></li>
        <li><a href="aides-financement.html">Aides et financement</a></li>
        <li><a href="zone-intervention.html">Zone d’intervention</a></li>
        <li><a href="conseils.html">Conseils</a></li>
        <li><a href="contact.html">Contact</a></li>
        <li><a href="mentions-legales.html">Mentions légales</a></li>
      </ul></div>
      <div><h4>Nous joindre</h4>
        <p>{ADDRESS}</p>
        <p><a href="tel:{PHONE_HREF}">{PHONE}</a></p>
        <p>Lundi – vendredi : 8 h – 18 h<br>Urgences : 7 j/7</p>
      </div>
    </div>
    <div class="foot-bottom">
      <span>© 2026 {FIRM_H} — entreprise fictive.</span>
      <span>Site de démonstration réalisé par <a href="/">Lorano</a> · <a href="/#contact">Créer le vôtre</a></span>
    </div>
  </div>
</footer>
<nav class="mbar" aria-label="Contact rapide">
  <a class="p" href="tel:{PHONE_HREF}">Appeler</a>
  <a href="devis.html">Devis gratuit</a>
</nav>
<script src="app.js" defer></script>
</body>
</html>
'''


def fr_typo(html):
    """Espaces insécables avant : ; ? ! € et autour des guillemets, hors balises et scripts."""
    def fix(text):
        text = re.sub(r' ([:;?!»€])', '&nbsp;\\1', text)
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


def scards(delay_step=0.07, extra_card=True):
    out = []
    for i, s in enumerate(SERVICES):
        tag = f'<span class="tag">{s["tag"]}</span>' if s['tag'] else ''
        fire = ' fire' if s['icon'] in ('flamme', 'pac') else ''
        out.append(f'''<a class="scard rv{fire}" style="--d:{i * delay_step:.2f}s" href="{s['slug']}.html">
  {tag}{icon(s['icon'])}
  <h3>{s['name']}</h3>
  <p>{s['short']}</p>
  <span class="go">Voir le détail →</span>
</a>''')
    if extra_card:
        out.append(f'''<a class="scard cta rv" style="--d:{len(SERVICES) * delay_step:.2f}s" href="devis.html">
  <span class="tag">2 minutes</span>{icon('doc')}
  <h3>Devis en ligne</h3>
  <p>Répondez à quatre questions et recevez une première estimation, puis un rappel sous 24 h.</p>
  <span class="go">Demander mon devis →</span>
</a>''')
    return '<div class="services">' + ''.join(out) + '</div>'


def project_cards(items):
    out = []
    for i, (cls, ic, lieu, title, desc, duree, budget) in enumerate(items):
        out.append(f'''<article class="proj rv" style="--d:{(i % 3) * .08:.2f}s">
  <div class="pthumb {cls} has-photo">{photo(PROJECT_PHOTO[cls])}</div>
  <div class="pbody"><span class="meta">{lieu}</span><h3>{title}</h3><p>{desc}</p>
  <dl><div><dt>Durée</dt><dd>{duree}</dd></div><div><dt>Budget</dt><dd>{budget}</dd></div></dl></div>
</article>''')
    return '<div class="projects">' + ''.join(out) + '</div>'


def post_cards(items):
    out = []
    for i, a in enumerate(items):
        out.append(f'''<a class="post rv" style="--d:{i * .1:.1f}s" href="{a['slug']}.html">
  <div class="thumb {a['thumb']} has-photo">{photo(ARTICLE_PHOTO[a['slug']])}</div>
  <div class="body"><span class="meta">{a['cat']} · {a['date']}</span><h3>{a['title']}</h3><p>{a['excerpt']}</p><span class="go">Lire l’article →</span></div>
</a>''')
    return '<div class="posts">' + ''.join(out) + '</div>'


def reviews_html():
    out = []
    for i, (what, txt, who) in enumerate(AVIS):
        out.append(f'''<figure class="review rv" style="margin:0;--d:{i * .1:.1f}s"><div class="stars" aria-label="5 étoiles sur 5">★★★★★</div>
  <q>{txt}</q><footer><strong>{who}</strong>{what}</footer></figure>''')
    return '<div class="reviews">' + ''.join(out) + '</div>'


def price_html(rows):
    return '<div class="price">' + ''.join(
        f'<div class="price-row"><div><strong>{a}</strong><br><span>{b}</span></div><b>{c}</b></div>' for a, b, c in rows) + '</div>'


# ---------- Pages ----------
HOME_FAQ = [
    ('Le prix est-il annoncé avant l’intervention ?', 'Oui. Pour un dépannage, le prix vous est annoncé au téléphone avant que nous nous déplacions. Pour des travaux, vous recevez un devis écrit et gratuit. Rien n’est facturé sans votre accord.'),
    ('En combien de temps intervenez-vous ?', 'Pour une urgence, en général dans la journée dans un rayon de 15 km autour de Dax. Pour un projet (chaudière, pompe à chaleur, salle de bain), nous venons faire la visite sous quelques jours et vous recevez votre devis sous 24 h.'),
    ('Le déplacement est-il payant ?', 'Pour un dépannage, le déplacement et la première demi-heure sont facturés à partir de 89 €, annoncés avant de venir. Pour un devis de travaux, la visite est gratuite.'),
    ('Êtes-vous assurés et qualifiés ?', 'Oui : garantie décennale, assurance responsabilité civile professionnelle et qualification RGE, indispensable pour la plupart des aides. (Exemples pour cette démonstration.)'),
    ('Pouvez-vous m’aider pour les aides financières ?', 'Oui. Nous vérifions votre éligibilité au moment du devis et nous vous aidons à monter le dossier. Attention : la demande doit en général être faite avant le début des travaux.'),
]

SOS = [
    ('depannage', 'goutte', 'Fuite d’eau', 'Dépannage urgent', ''),
    ('depannage', 'flamme', 'Plus de chauffage', 'Chaudière en panne', ' fire'),
    ('depannage', 'goutte', 'Plus d’eau chaude', 'Chauffe-eau, ballon', ''),
    ('pac', 'maison', 'J’ai un projet', 'Chaudière, PAC, salle de bain', ''),
]


def build_index():
    ld = {
        '@context': 'https://schema.org', '@type': 'Plumber', 'name': FIRM,
        'description': 'Entreprise fictive (site de démonstration Lorano) : plomberie, chauffage, pompes à chaleur et salles de bain à Dax.',
        'address': {'@type': 'PostalAddress', 'streetAddress': '14 rue des Forgerons', 'postalCode': '40100', 'addressLocality': 'Dax', 'addressCountry': 'FR'},
        'telephone': PHONE_HREF, 'areaServed': 'Dax et sud des Landes',
    }
    extra = '\n  <script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>'
    sos = ''.join(f'<a class="{c.strip()}" href="devis.html?type={t}">{icon(i, 34)}<span>{lab}<small>{sub}</small></span></a>' for t, i, lab, sub, c in SOS)
    body = f'''<section class="hero">
  <div class="wrap hero-grid">
    <div class="stagger">
      <span class="eyebrow">Plombier-chauffagiste · Dax &amp; Landes</span>
      <h1>Fuite ? Plus de chauffage ? <span class="hl">On vient vite.</span></h1>
      <p class="lead">Dufau dépanne et rénove depuis 2004 autour de Dax : plomberie, chaudières, pompes à chaleur, salles de bain. Le prix vous est annoncé avant que l’on touche à quoi que ce soit.</p>
      <div class="hero-cta">
        <a class="btn dark" href="tel:{PHONE_HREF}"><span>Appeler le {PHONE}</span></a>
        <a class="btn light" href="devis.html"><span>Devis en 2 min</span><span class="arr" aria-hidden="true">→</span></a>
      </div>
      <ul class="assure"><li>Prix annoncé avant d’intervenir</li><li>Urgences 7 j/7</li><li>Devis gratuit sous 24 h</li><li>Entreprise qualifiée RGE</li></ul>
    </div>
    <aside class="sos" aria-labelledby="sos-title">
      <h2 id="sos-title">Que se passe-t-il chez vous&nbsp;?</h2>
      <div class="sos-grid">{sos}</div>
      <a class="sos-call" href="tel:{PHONE_HREF}"><span>Urgence ?<br>Appelez-nous</span><b>{PHONE}</b></a>
    </aside>
  </div>
</section>
<section class="trust" aria-label="L’entreprise en chiffres">
  <div class="wrap"><ul>
    <li><strong><span data-count="22">22</span></strong>ans d’expérience à Dax</li>
    <li><strong><span data-count="1800" data-suffix="+">1&nbsp;800+</span></strong>interventions par an</li>
    <li><strong>7 j/7</strong>dépannage d’urgence</li>
    <li><strong><span data-count="24" data-suffix=" h">24 h</span></strong>pour recevoir votre devis</li>
  </ul></div>
</section>

<section class="section">
  <div class="wrap">
    <div class="split">
      <div class="head rv"><span class="eyebrow">Nos services</span><h2>Tout pour l’eau et le chauffage de votre logement.</h2></div>
      <a class="textlink rv" href="services.html">Tous nos services →</a>
    </div>
    {scards()}
  </div>
</section>

<section class="urgence">
  <div class="wrap urgence-in">
    <div class="rv">
      <h2>Fuite, panne de chauffage, plus d’eau chaude ?</h2>
      <p>Appelez-nous directement. Nous vous guidons au téléphone pour limiter les dégâts, vous annonçons le prix, puis nous venons, y compris le week-end.</p>
    </div>
    <div class="rv" style="--d:.12s">
      <a class="bigtel" href="tel:{PHONE_HREF}"><small>Appel direct 7 j/7</small>{PHONE}</a>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="head rv"><span class="eyebrow">Comment ça se passe</span><h2>Simple, du premier appel à la facture.</h2></div>
    <ol class="steps">
      <li class="rv"><span class="n">1</span><h3>Vous nous contactez</h3><p>Par téléphone ou avec le devis en ligne, en deux minutes.</p></li>
      <li class="rv" style="--d:.1s"><span class="n">2</span><h3>Prix annoncé</h3><p>Au téléphone pour un dépannage, par devis écrit gratuit pour des travaux.</p></li>
      <li class="rv" style="--d:.2s"><span class="n">3</span><h3>Intervention soignée</h3><p>Un technicien qualifié, un chantier propre et protégé.</p></li>
      <li class="rv" style="--d:.3s"><span class="n">4</span><h3>Facture et garantie</h3><p>Facture détaillée, attestation, garanties et rappel d’entretien.</p></li>
    </ol>
  </div>
</section>

<section class="section alt">
  <div class="wrap cols-2">
    <div class="rv">
      <span class="eyebrow">Combien ça coûte</span>
      <h2>Des prix <span class="hl">affichés.</span></h2>
      <p class="lead" style="margin:1.1rem 0 1.6rem">Voici nos tarifs de départ. Le prix exact est confirmé avant de commencer : par téléphone ou par devis écrit gratuit.</p>
      <a class="btn" href="devis.html"><span>Calculer mon estimation</span><span class="arr" aria-hidden="true">→</span></a>
    </div>
    <div class="rv" style="--d:.12s">{price_html([SERVICES[0]['prices'][0], SERVICES[0]['prices'][2], SERVICES[1]['prices'][0], SERVICES[3]['prices'][0], SERVICES[2]['prices'][0], SERVICES[4]['prices'][0]])}<p class="note">Prix indicatifs TTC, fictifs (démonstration), avant déduction d’éventuelles aides.</p></div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="split">
      <div class="head rv"><span class="eyebrow">Réalisations</span><h2>Des chantiers soignés, près de chez vous.</h2></div>
      <a class="textlink rv" href="realisations.html">Toutes les réalisations →</a>
    </div>
    {project_cards(PROJECTS[:3])}
    <p class="note">Exemples de chantiers fictifs, présentés à titre d’illustration.</p>
  </div>
</section>

<section class="section alt">
  <div class="wrap">
    <div class="head rv"><span class="eyebrow">Avis clients</span><h2>Ce que disent nos clients.</h2></div>
    {reviews_html()}
    <p class="note">Avis d’exemple rédigés pour cette démonstration, sans valeur de témoignage réel.</p>
  </div>
</section>

<section class="section blue">
  <div class="wrap cols-2">
    <div class="rv">
      <span class="eyebrow">Zone d’intervention</span>
      <h2 style="margin:.9rem 0 1rem">Autour de Dax, dans un rayon de 30&nbsp;km.</h2>
      <p style="margin-bottom:1.4rem;max-width:52ch;color:#e6eeff">Nous intervenons à Dax et dans toutes les communes alentour. Les urgences sont traitées en priorité dans les 15 premiers kilomètres.</p>
      <ul class="chips" style="margin-bottom:1.8rem">{''.join(f'<li>{c}</li>' for c in COMMUNES[:9])}<li>et d’autres…</li></ul>
      <a class="btn" href="zone-intervention.html"><span>Voir toutes les communes</span><span class="arr" aria-hidden="true">→</span></a>
    </div>
    <div class="rv" style="--d:.12s;background:var(--cream);border:var(--bd);border-radius:22px;padding:1.2rem;box-shadow:0 8px 0 var(--ink)">{MAP_ART}</div>
  </div>
</section>

<section class="section">
  <div class="wrap cols-2">
    <div class="rv">
      <span class="eyebrow">Vos questions</span>
      <h2>Ce que l’on nous demande avant d’appeler.</h2>
      <p class="lead" style="margin-top:1.1rem">Prix, délais, déplacement, garanties : les réponses aux hésitations les plus fréquentes.</p>
      <p style="margin-top:1.6rem"><a class="textlink" href="aides-financement.html">Voir aussi les aides financières →</a></p>
    </div>
    <div class="rv" style="--d:.12s">{faq_html(HOME_FAQ)}</div>
  </div>
</section>

<section class="section alt">
  <div class="wrap">
    <div class="split">
      <div class="head rv"><span class="eyebrow">Conseils</span><h2>Nos conseils pour bien chauffer et bien dépanner.</h2></div>
      <a class="textlink rv" href="conseils.html">Tous les conseils →</a>
    </div>
    {post_cards(ARTICLES)}
  </div>
</section>

{cta_band('Un devis gratuit, sans engagement.', 'Décrivez votre besoin en deux minutes : nous vous répondons sous 24 h, et tout de suite si c’est urgent.')}'''
    page('index.html', f'{FIRM} — Plombier-chauffagiste à Dax (site de démonstration)',
         'Site de démonstration : entreprise fictive de plomberie, chauffage, pompes à chaleur et salles de bain à Dax et dans les Landes.', '', body, extra)


def build_services():
    body = page_hero(['<a href="index.html">Accueil</a>', 'Services'], 'Nos services',
                     'Cinq métiers, une seule équipe.',
                     'Dépannage, chauffage, pompes à chaleur, salle de bain, entretien : choisissez votre besoin ou demandez un devis, nous vous orientons.')
    body += f'''
<section class="section">
  <div class="wrap">
    {scards()}
  </div>
</section>
<section class="section alt">
  <div class="wrap">
    <div class="head rv"><span class="eyebrow">Pourquoi nous choisir</span><h2>Ce qui ne change pas d’un chantier à l’autre.</h2></div>
    <div class="values rv">
      <div><h3>Un prix annoncé avant d’agir</h3><p>Devis écrit et gratuit pour les travaux, prix annoncé au téléphone pour les dépannages. Pas de supplément caché.</p></div>
      <div><h3>Un seul interlocuteur</h3><p>Le même technicien suit votre dossier du devis à la réception du chantier.</p></div>
      <div><h3>Un chantier propre</h3><p>Protection des sols et des meubles, évacuation des déchets, nettoyage en fin d’intervention.</p></div>
      <div><h3>Des garanties</h3><p>Garantie décennale, assurance professionnelle et garantie sur le matériel posé.</p></div>
    </div>
  </div>
</section>
{cta_band()}'''
    page('services.html', f'Nos services — {FIRM}', 'Dépannage plomberie, chaudières, pompes à chaleur, salles de bain et entretien : les services de l’entreprise.', 'services.html', body)


def build_service(s):
    cases = ''.join(f'<li>{c}</li>' for c in s['cases'])
    steps = ''.join(f'<li><span class="n">{i + 1}</span><h3>{t}</h3><p>{p}</p></li>' for i, (t, p) in enumerate(s['steps']))
    others = ''.join(
        f'<a href="{o["slug"]}.html"{" aria-current=\"page\"" if o["slug"] == s["slug"] else ""}>{o["name"]}</a>' for o in SERVICES)
    body = page_hero(['<a href="index.html">Accueil</a>', '<a href="services.html">Services</a>', s['name']],
                     'Service', s['name'], s['intro'])
    body += f'''
<section class="section">
  <div class="wrap layout">
    <div class="prose">
      <figure class="phot rv">{photo(SERVICE_PHOTO[s['slug']], lazy=False)}</figure>
      <div class="rv">
        <h2>Ce que nous faisons</h2>
        <ul class="checks">{cases}</ul>
      </div>
      <div class="rv">
        <h2>Comment nous intervenons</h2>
        <ol class="steps">{steps}</ol>
      </div>
      <div class="rv">
        <h2>Tarifs indicatifs</h2>
        {price_html(s['prices'])}
        <p class="note">Prix TTC fictifs, donnés à titre d’exemple. Un devis gratuit confirme le prix exact après étude de votre situation.</p>
      </div>
      <div class="rv">
        <h2>Questions fréquentes</h2>
        {faq_html(s['faq'])}
      </div>
    </div>
    <aside class="aside">
      <div class="card-cta rv"><h3>Parlons de votre besoin</h3><p>Devis gratuit sous 24 h, et rappel immédiat si c’est urgent.</p><a class="btn" href="devis.html"><span>Demander un devis</span><span class="arr" aria-hidden="true">→</span></a><a class="tel" href="tel:{PHONE_HREF}">{PHONE}</a></div>
      <div class="card-list rv" style="--d:.1s"><h3>Tous nos services</h3>{others}</div>
    </aside>
  </div>
</section>
{cta_band()}'''
    page(s['slug'] + '.html', f'{s["name"]} à Dax — {FIRM}', s['short'], 'services.html', body)


def build_realisations():
    body = page_hero(['<a href="index.html">Accueil</a>', 'Réalisations'], 'Réalisations',
                     'Quelques chantiers récents.',
                     'Du dépannage à la rénovation complète : des exemples de ce que nous réalisons, avec la durée et le budget approximatifs.')
    body += f'''
<section class="section">
  <div class="wrap">
    {project_cards(PROJECTS)}
    <p class="note">Les chantiers présentés sont fictifs et servent d’illustration pour ce site de démonstration. Budgets TTC indicatifs.</p>
  </div>
</section>
{cta_band('Un projet similaire ?', 'Décrivez-le-nous : nous vous répondons avec une estimation claire et un calendrier réaliste.')}'''
    page('realisations.html', f'Réalisations — {FIRM}', 'Exemples de chantiers : chaudière, pompe à chaleur, salle de bain, dépannage et entretien.', 'realisations.html', body)


def build_aides():
    cards = ''.join(f'<div class="aide rv" style="--d:{i * .07:.2f}s"><span class="tagline">{tag}</span><h3>{t}</h3><p>{d}</p></div>' for i, (t, tag, d) in enumerate(AIDES))
    body = page_hero(['<a href="index.html">Accueil</a>', 'Aides et financement'], 'Aides et financement',
                     'Des aides existent : profitez-en.',
                     'Selon vos revenus et vos travaux, une partie du coût peut être prise en charge. Nous vous aidons à y voir clair, sans jargon.')
    body += f'''
<section class="section">
  <div class="wrap">
    <div class="aides">{cards}</div>
    <p class="note">Informations générales : les montants, conditions et dispositifs évoluent régulièrement. Nous vérifions votre éligibilité au moment du devis.</p>
  </div>
</section>
<section class="section alt">
  <div class="wrap cols-2">
    <div class="rv">
      <span class="eyebrow">Comment on vous aide</span>
      <h2 style="margin:.9rem 0 1rem">Nous faisons les démarches avec vous.</h2>
      <p class="lead">Les aides ont leurs règles, souvent compliquées. Notre rôle : vous éviter les erreurs qui font perdre un financement.</p>
    </div>
    <div class="prose rv" style="--d:.1s">
      <ul class="checks">
        <li>Vérification de votre éligibilité avant de vous engager</li>
        <li>Devis conforme aux exigences des dispositifs</li>
        <li>Entreprise qualifiée RGE, exigée pour la plupart des aides</li>
        <li>Aide au montage du dossier et pièces justificatives</li>
        <li>Taux de TVA adapté sur la facture</li>
      </ul>
      <p class="disclaimer">Important : en général, la demande d’aide doit être déposée avant la signature du devis ou le début du chantier. Ne commencez pas les travaux sans nous en parler.</p>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap layout">
    <div class="prose rv"><h2>Questions sur les aides</h2>
      {faq_html([
        ('Suis-je éligible ?', 'Cela dépend de vos revenus, de votre logement (ancienneté, résidence principale) et du type de travaux. Le plus simple : décrire votre projet dans le devis en ligne, nous vérifions ensuite avec vous.'),
        ('Dois-je avancer l’argent ?', 'Selon le dispositif, certaines aides sont versées après les travaux. Nous vous indiquons dès le devis ce qui est à avancer et ce qui peut être financé autrement, par exemple avec un éco-prêt.'),
        ('Pourquoi faut-il une entreprise RGE ?', 'La plupart des aides à la rénovation énergétique ne sont accordées que si les travaux sont réalisés par une entreprise qualifiée « Reconnu Garant de l’Environnement ».'),
      ])}
    </div>
    <aside class="aside"><div class="card-cta rv"><h3>Vérifier mes aides</h3><p>Décrivez votre projet, nous vous disons ce qui est possible.</p><a class="btn" href="devis.html?type=pac"><span>Demander un devis</span><span class="arr" aria-hidden="true">→</span></a></div></aside>
  </div>
</section>
{cta_band()}'''
    page('aides-financement.html', f'Aides et financement — {FIRM}', 'MaPrimeRénov’, primes énergie, éco-prêt, TVA réduite : les aides pour financer vos travaux de plomberie et de chauffage.', 'aides-financement.html', body)


def build_zone():
    chips = ''.join(f'<li>{c}</li>' for c in COMMUNES)
    body = page_hero(['<a href="index.html">Accueil</a>', 'Zone d’intervention'], 'Zone d’intervention',
                     'Dax et sud des Landes.',
                     'Nous intervenons à Dax et dans les communes alentour. Les urgences sont prioritaires dans un rayon de 15 km.')
    body += f'''
<section class="section">
  <div class="wrap cols-2">
    <div class="rv">
      <h2 style="font-size:clamp(1.8rem,3.4vw,2.4rem);margin-bottom:1.2rem">Les communes desservies</h2>
      <ul class="chips">{chips}</ul>
      <p class="note">Votre commune n’est pas dans la liste ? Appelez-nous : selon la nature de l’intervention, nous pouvons nous déplacer au-delà de 30 km.</p>
    </div>
    <div class="rv" style="--d:.1s;background:var(--paper);border:1px solid var(--line);border-radius:20px;padding:1.2rem">{MAP_ART}</div>
  </div>
</section>
<section class="section alt">
  <div class="wrap">
    <div class="head rv"><span class="eyebrow">Nos délais</span><h2>Plus on est proche, plus on intervient vite.</h2></div>
    <div class="values rv">
      <div><h3>Dans les 15 km</h3><p>Dépannage d’urgence prioritaire, en général dans la journée. Déplacement au tarif de base.</p></div>
      <div><h3>De 15 à 30 km</h3><p>Intervention planifiée sous 48 h en général, urgences traitées après appel. Frais de déplacement indiqués au devis.</p></div>
    </div>
  </div>
</section>
{cta_band()}'''
    page('zone-intervention.html', f'Zone d’intervention — {FIRM}', 'Communes desservies autour de Dax : plomberie, chauffage et dépannage dans un rayon de 30 km.', '', body)


def build_conseils():
    body = page_hero(['<a href="index.html">Accueil</a>', 'Conseils'], 'Conseils',
                     'Bien chauffer, bien dépanner.',
                     'Des articles pratiques rédigés par nos techniciens sur les questions qu’on nous pose le plus souvent.')
    body += f'''
<section class="section">
  <div class="wrap">
    {post_cards(ARTICLES)}
    <p class="note">Ces articles présentent des informations générales ; ils ne remplacent pas le diagnostic d’un professionnel.</p>
  </div>
</section>
{cta_band()}'''
    page('conseils.html', f'Conseils — {FIRM}', 'Fuite d’eau, chaudière, pompe à chaleur : nos conseils pratiques.', 'conseils.html', body)


def build_article(a):
    others = ''.join(
        f'<a href="{o["slug"]}.html"{" aria-current=\"page\"" if o["slug"] == a["slug"] else ""}>{o["title"]}</a>' for o in ARTICLES)
    body = page_hero(['<a href="index.html">Accueil</a>', '<a href="conseils.html">Conseils</a>', a['cat']],
                     f'{a["cat"]} · {a["date"]}', a['title'], a['excerpt'])
    body += f'''
<section class="section">
  <div class="wrap layout">
    <article class="prose article rv">
      {a['body']}
      <p class="disclaimer">Article d’information générale daté de {a['date']}. Les règles et les aides évoluent : demandez conseil pour votre situation.</p>
    </article>
    <aside class="aside">
      <div class="card-cta rv"><h3>Une question ?</h3><p>Un technicien vous répond au téléphone.</p><a class="btn" href="devis.html"><span>Demander un devis</span><span class="arr" aria-hidden="true">→</span></a><a class="tel" href="tel:{PHONE_HREF}">{PHONE}</a></div>
      <div class="card-list rv" style="--d:.1s"><h3>À lire aussi</h3>{others}</div>
    </aside>
  </div>
</section>
{cta_band()}'''
    page(a['slug'] + '.html', f'{a["title"]} — {FIRM}', a['excerpt'], 'conseils.html', body)


def build_entreprise():
    team = '<div class="team">' + ''.join(
        f'''<article class="member rv" style="--d:{i * .1:.1f}s"><div class="portrait" aria-hidden="true"><span>{ini}</span></div>
  <div class="body"><h3>{name}</h3><div class="role">{role}</div><p>{bio}</p><ul class="tags">{''.join(f'<li>{t}</li>' for t in tags)}</ul></div></article>'''
        for i, (ini, name, role, bio, tags) in enumerate(TEAM)) + '</div>'
    body = page_hero(['<a href="index.html">Accueil</a>', 'L’entreprise'], 'L’entreprise',
                     'Une entreprise familiale, depuis 2004.',
                     'Nous sommes une équipe de passionnés du confort de l’habitat. Notre ligne de conduite : dire ce que l’on fait, faire ce que l’on dit.')
    body += f'''
<section class="section">
  <div class="wrap cols-2">
    <div class="prose rv">
      <figure class="phot">{photo('tuyauterie')}</figure>
      <h2>Notre histoire</h2>
      <p>Julien Dufau a créé l’entreprise en 2004, après dix ans passés chez d’autres artisans. Parti d’un seul camion, il a construit une équipe qui répond aujourd’hui à plus de 1&nbsp;800 demandes par an autour de Dax.</p>
      <p>La clé, c’est la confiance : un devis écrit, un prix annoncé avant d’intervenir, des délais tenus et des conseils honnêtes, même quand cela veut dire proposer une réparation plutôt qu’un remplacement.</p>
      <p>Nous restons une entreprise à taille humaine : quand vous appelez, vous parlez à quelqu’un qui connaît votre dossier.</p>
    </div>
    <div class="values rv" style="--d:.1s">
      <div><h3>Honnêteté</h3><p>Nous réparons quand c’est possible et remplaçons quand c’est nécessaire.</p></div>
      <div><h3>Réactivité</h3><p>Un rappel rapide, une intervention dans les meilleurs délais, un planning respecté.</p></div>
      <div><h3>Propreté</h3><p>Chantier protégé, déchets évacués, nettoyage final.</p></div>
      <div><h3>Transparence</h3><p>Prix détaillés, facture claire, aucune mauvaise surprise.</p></div>
    </div>
  </div>
</section>
<section class="section alt">
  <div class="wrap">
    <div class="head rv"><span class="eyebrow">L’équipe</span><h2>Ceux qui interviennent chez vous.</h2></div>
    {team}
  </div>
</section>
<section class="section">
  <div class="wrap cols-2">
    <div class="rv">
      <span class="eyebrow">Qualifications et assurances</span>
      <h2 style="margin:.9rem 0 1rem;font-size:clamp(2rem,4vw,3rem)">Des professionnels qualifiés et assurés.</h2>
      <p class="lead">Les garanties et qualifications ci-dessous sont données à titre d’exemple pour cette démonstration.</p>
    </div>
    <ul class="badges rv" style="--d:.1s">
      <li>Qualification RGE</li><li>Professionnel du gaz</li><li>Attestation fluides frigorigènes</li><li>Garantie décennale</li><li>Responsabilité civile professionnelle</li>
    </ul>
  </div>
</section>
{cta_band()}'''
    page('entreprise.html', f'L’entreprise — {FIRM}', 'Présentation de l’entreprise fictive Dufau Plomberie & Chauffage : histoire, valeurs, équipe et qualifications.', 'entreprise.html', body)


def build_devis():
    def opt(name, value, label, sub='', ic=None):
        i = icon(ic, 34) if ic else ''
        s = f'<small>{sub}</small>' if sub else ''
        return f'<label class="opt">{i}<input type="radio" name="{name}" value="{value}" required><span>{label}{s}</span></label>'
    types = ''.join([
        opt('type', 'depannage', 'Dépannage / fuite', 'Urgence, panne, bouchon', 'goutte'),
        opt('type', 'chaudiere', 'Chaudière / chauffage', 'Remplacement, radiateurs', 'flamme'),
        opt('type', 'pac', 'Pompe à chaleur', 'Étude et installation', 'pac'),
        opt('type', 'sdb', 'Salle de bain', 'Rénovation, douche', 'bain'),
        opt('type', 'entretien', 'Entretien annuel', 'Chaudière, pompe à chaleur', 'cle'),
        opt('type', 'autre', 'Autre besoin', 'Nous vous rappelons', 'doc'),
    ])
    body = page_hero(['<a href="index.html">Accueil</a>', 'Devis gratuit'], 'Devis gratuit',
                     'Votre estimation en deux minutes.',
                     'Quatre questions rapides pour cerner votre besoin. Vous obtenez une première estimation tout de suite, puis un rappel sous 24 h.')
    body += f'''
<section class="section">
  <div class="wrap">
    <div class="quiz" id="quiz">
      <noscript><p class="warn">Le formulaire de devis nécessite JavaScript. Appelez-nous au {PHONE} ou écrivez-nous via la page <a href="contact.html">Contact</a>.</p></noscript>
      <div class="qbar"><div class="qtrack"><div class="qfill" id="qfill"></div></div><div class="qcount" id="qcount" aria-live="polite">Étape 1 sur 4</div></div>
      <div id="qwrap">
        <form novalidate autocomplete="on">
          <fieldset class="qstep on">
            <legend>De quoi avez-vous besoin ?</legend>
            <p class="qhint">Choisissez la situation qui vous ressemble le plus.</p>
            <div class="opts">{types}</div>
          </fieldset>
          <fieldset class="qstep">
            <legend>Votre logement</legend>
            <p class="qhint">Ces informations affinent l’estimation.</p>
            <div class="opts three" style="margin-bottom:1rem">
              {opt('logement', 'maison', 'Maison', '', 'maison')}
              {opt('logement', 'appartement', 'Appartement', '', 'maison')}
              {opt('logement', 'local', 'Local pro', '', 'maison')}
            </div>
            <div class="opts">
              {opt('age', 'recent', 'Construit après 2005')}
              {opt('age', 'ancien', 'Construit avant 2005')}
            </div>
          </fieldset>
          <fieldset class="qstep">
            <legend>Dans quel délai ?</legend>
            <p class="qhint">Une demande urgente est traitée en priorité.</p>
            <div class="opts">
              {opt('delai', 'urgent', 'Urgent', 'Sous 24 h', 'horloge')}
              {opt('delai', 'semaine', 'Cette semaine', '', 'horloge')}
              {opt('delai', 'mois', 'Dans le mois', '', 'horloge')}
              {opt('delai', 'projet', 'Projet à planifier', 'Pas de date précise', 'horloge')}
            </div>
          </fieldset>
          <fieldset class="qstep">
            <legend>Vos coordonnées</legend>
            <p class="qhint">Pour vous rappeler et vous envoyer votre devis. Aucune donnée n’est envoyée sur ce site de démonstration.</p>
            <div style="display:grid;gap:1rem">
              <div class="row">
                <div class="field"><label for="q-prenom">Prénom</label><input id="q-prenom" name="prenom" autocomplete="given-name" data-label="Prénom" required></div>
                <div class="field"><label for="q-nom">Nom</label><input id="q-nom" name="nom" autocomplete="family-name" data-label="Nom" required></div>
              </div>
              <div class="row">
                <div class="field"><label for="q-tel">Téléphone</label><input id="q-tel" name="tel" type="tel" autocomplete="tel" data-label="Téléphone" required></div>
                <div class="field"><label for="q-email">E-mail</label><input id="q-email" name="email" type="email" autocomplete="email" data-label="E-mail" required></div>
              </div>
              <div class="field"><label for="q-commune">Commune</label><input id="q-commune" name="commune" autocomplete="address-level2" data-label="Commune" required></div>
              <div class="field"><label for="q-msg">Précisions <em>(facultatif)</em></label><textarea id="q-msg" name="message" style="min-height:90px"></textarea></div>
              <label class="consent"><input type="checkbox" required data-label="consentement"> <span>J’accepte d’être recontacté(e) au sujet de ma demande. (Démonstration : rien n’est enregistré.)</span></label>
            </div>
          </fieldset>
          <div class="qnav">
            <button type="button" class="qback" id="qback" hidden>← Retour</button>
            <button type="button" class="btn" id="qnext"><span>Continuer</span><span class="arr" aria-hidden="true">→</span></button>
          </div>
          <p class="qerr" id="qerr" role="alert"></p>
        </form>
      </div>
      <div class="qresult" id="qresult" aria-live="polite"></div>
    </div>
    <div class="autos">
      <div class="rv"><b>Tri automatique</b><span>Les demandes urgentes remontent en tête, les projets sont planifiés.</span></div>
      <div class="rv" style="--d:.08s"><b>Tableau de suivi</b><span>Chaque demande est classée dans un tableau : qui, quoi, où, quand.</span></div>
      <div class="rv" style="--d:.16s"><b>E-mail immédiat</b><span>Le client reçoit une confirmation et l’artisan une alerte, sans rien ressaisir.</span></div>
    </div>
  </div>
</section>'''
    page('devis.html', f'Devis gratuit en ligne — {FIRM}', 'Demandez votre devis en deux minutes : estimation indicative immédiate et rappel sous 24 h (site de démonstration).', '', body)


def build_contact():
    opts = ''.join(f'<option>{s["name"]}</option>' for s in SERVICES) + '<option>Autre</option>'
    body = page_hero(['<a href="index.html">Accueil</a>', 'Contact'], 'Contact',
                     'Parlons de votre besoin.',
                     'Un appel, un message : nous vous répondons rapidement. Pour une urgence, appelez directement.')
    body += f'''
<section class="section">
  <div class="wrap contact-grid">
    <form class="form rv" id="contact-form" novalidate>
      <div class="warn">Pour un devis chiffré en deux minutes, utilisez plutôt le <a href="devis.html">devis en ligne</a>.</div>
      <div class="row">
        <div class="field"><label for="nom">Nom</label><input id="nom" name="nom" autocomplete="name" required></div>
        <div class="field"><label for="tel">Téléphone</label><input id="tel" name="tel" type="tel" autocomplete="tel" required></div>
      </div>
      <div class="row">
        <div class="field"><label for="email">E-mail</label><input id="email" name="email" type="email" autocomplete="email" required></div>
        <div class="field"><label for="commune">Commune</label><input id="commune" name="commune" autocomplete="address-level2"></div>
      </div>
      <div class="field"><label for="besoin">Votre besoin</label><select id="besoin" name="besoin">{opts}</select></div>
      <div class="field"><label for="message">Message</label><textarea id="message" name="message" required></textarea></div>
      <label class="consent"><input type="checkbox" required> <span>J’accepte d’être recontacté(e) au sujet de ma demande.</span></label>
      <button class="btn" type="submit"><span>Envoyer mon message</span><span class="arr" aria-hidden="true">→</span></button>
      <p class="form-msg" id="form-msg" role="status"></p>
    </form>
    <div class="info rv" style="--d:.1s">
      <div class="urgent"><h3>Urgence 7 j/7</h3><p>Fuite, plus de chauffage, plus d’eau chaude : appelez-nous directement.</p><p style="margin-top:.8rem"><a class="bigtel" style="font-size:2rem" href="tel:{PHONE_HREF}">{PHONE}</a></p></div>
      <div><h3>Adresse</h3><p class="big">{ADDRESS}</p></div>
      <div><h3>E-mail</h3><p class="big" style="font-size:1.25rem;text-transform:none;font-family:var(--body);font-weight:600">{EMAIL}</p></div>
      <div><h3>Horaires</h3>
        <table class="hours"><tbody>
          <tr><td>Lundi – vendredi</td><td>8 h – 12 h · 13 h 30 – 18 h</td></tr>
          <tr><td>Samedi</td><td>9 h – 12 h</td></tr>
          <tr><td>Dimanche</td><td>Urgences uniquement</td></tr>
        </tbody></table>
      </div>
    </div>
  </div>
</section>'''
    page('contact.html', f'Contact — {FIRM}', 'Contacter l’entreprise : formulaire, téléphone d’urgence, adresse et horaires.', '', body)


def build_mentions():
    body = page_hero(['<a href="index.html">Accueil</a>', 'Mentions légales'], 'Informations légales', 'Mentions légales.',
                     'Ce site est une démonstration réalisée par Lorano. L’entreprise présentée est fictive.')
    body += f'''
<section class="section">
  <div class="wrap">
    <div class="prose article">
      <h2>Site de démonstration</h2>
      <p>Ce site est un exemple de réalisation conçu par Lorano pour son portfolio. « {FIRM_H} », son équipe, son adresse, ses coordonnées, ses tarifs, ses chantiers et ses avis sont fictifs. Toute ressemblance avec une entreprise existante serait fortuite. Aucune demande envoyée via les formulaires n’est transmise ni enregistrée.</p>
      <h2>Ce que contiendrait un site réel</h2>
      <p>Pour une entreprise artisanale réelle, les mentions légales indiquent notamment :</p>
      <ul>
        <li>la dénomination, la forme juridique, le capital, l’adresse du siège et le numéro SIREN/SIRET ;</li>
        <li>le numéro de TVA intracommunautaire et le nom du directeur de la publication ;</li>
        <li>l’inscription au répertoire des métiers, le cas échéant ;</li>
        <li>les qualifications et certifications (RGE, aptitude gaz, fluides frigorigènes) avec leurs numéros ;</li>
        <li>l’assurance de responsabilité civile et décennale, avec ses coordonnées et sa couverture géographique ;</li>
        <li>le médiateur de la consommation auquel le client peut recourir ;</li>
        <li>l’hébergeur du site et la politique de traitement des données personnelles.</li>
      </ul>
      <h2>Hébergement</h2>
      <p>Ce site de démonstration est hébergé par Cloudflare, Inc., 101 Townsend Street, San Francisco, CA 94107, États-Unis.</p>
      <h2>Données personnelles et cookies</h2>
      <p>Ce site n’utilise aucun cookie de suivi et ne collecte aucune donnée : les formulaires sont des simulations.</p>
      <h2>Crédits photos</h2>
      <p>Les photographies de ce site de démonstration proviennent d’Unsplash (licence libre). Elles illustrent l’ambiance du métier et ne représentent pas de vrais chantiers de l’entreprise fictive.</p>
      <h2>Réalisation</h2>
      <p><a href="/">Lorano</a> — création de sites vitrines sur mesure dans les Landes et en Aquitaine.</p>
    </div>
  </div>
</section>'''
    page('mentions-legales.html', f'Mentions légales — {FIRM}', 'Mentions légales du site de démonstration de l’entreprise fictive Dufau Plomberie & Chauffage.', '', body)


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
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#ffc21a"/>'
        '<path d="M32 8C23 19 14 27 14 38a18 18 0 0 0 36 0C50 27 41 19 32 8z" fill="#14110f"/>'
        '<path d="M32 56a10 10 0 0 1-10-10c0-6 6-9 10-16 4 7 10 10 10 16a10 10 0 0 1-10 10z" fill="#e5432b"/></svg>')
    build_index()
    build_services()
    for s in SERVICES:
        build_service(s)
    build_realisations()
    build_aides()
    build_zone()
    build_conseils()
    for a in ARTICLES:
        build_article(a)
    build_entreprise()
    build_devis()
    build_contact()
    build_mentions()
    n = len([f for f in os.listdir(OUT) if f.endswith('.html')])
    print(f'{n} pages générées dans {os.path.relpath(OUT)}')


if __name__ == '__main__':
    main()
