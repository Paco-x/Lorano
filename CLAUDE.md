# Lorano — consignes permanentes

Agence de sites vitrines (lorano.fr, repo `Paco-x/Lorano`, déployé par Cloudflare Workers + assets statiques depuis la branche `main`).
Le propriétaire parle français : répondre en français, simplement, sans jargon.

## Méthode obligatoire pour CHAQUE site (démo ou client)

Source : vidéo d'analyse de sites web (SEO / design / conversion) fournie par le propriétaire le 15/12/2026. À appliquer systématiquement.

### 0. Avant d'écrire une ligne de code : le brief
1. **Client type de l'entreprise** : qui est la personne qui arrive sur le site, quelle est sa situation, sur quel appareil, que veut-elle (rassurance, prix, appel immédiat…) ? Tout le texte s'adresse à cette personne, pas à « tout le monde ».
2. **Logo / identité** : définir le logo (monogramme ou logotype SVG) avant la palette.
3. **Palette** : 5 couleurs maximum, tirées du logo ET du métier (ex. fond clair, encre, couleur d'action, deux accents). Les rôles sont fixés : fond, texte, bouton principal, accent 1, accent 2. Chercher la palette sur coolors.co ; ne pas inventer un bleu marine générique par défaut.
4. **Polices** : uniquement parmi les 6 familles suivantes, les autres sont oubliées : **Helvetica, Bodoni, Garamond, Century Expanded, Futura, Times New Roman**. Maximum 2 familles par site (titres + texte). Équivalents libres auto-hébergés (CSP : pas de Google Fonts en direct) : Helvetica → Inter ; Bodoni → Bodoni Moda ; Garamond → EB Garamond ou Cormorant Garamond ; Futura → Jost ; Times New Roman → Tinos ; Century Expanded → pas d'équivalent libre exact, l'éviter.
   - **Exception : le site Lorano lui-même** (`/`) garde Plus Jakarta Sans + Space Mono. Le propriétaire a testé Jost + Inter le 15/12/2026 et n'a pas aimé : ne pas y retoucher les polices. La règle des 6 familles vaut pour les démos et les sites clients.

### Identité du site Lorano lui-même (décidée le 20/12/2026 par le propriétaire)
- **Logo** : trois virgules (le « 9 ») dont les ronds se superposent au centre, avec un petit trou rond au milieu, virgules qui dépassent de chaque côté. Dessin original (pas de pupille, pas de rouge : ne pas en faire un Sharingan, ni copier le symbole Otsutsuki). Généré par `python3 tools/identite/logo.py` (favicon, icônes, `assets/logo-mark.svg`, image de partage). Pas de « ® » (l'entreprise n'est pas encore créée).
- **Palette (5 rôles)** : fond `#051236` (bleu nuit) · texte `#EAF1F9` (blanc glacé) · bouton principal `#FFFFFF` (texte `#051236`) · accent 1 `#7FA6D6` (bleu brume) · accent 2 `#12305E` (bleu encre, surfaces). Plus d'orange sur Lorano.
- Polices Lorano : Plus Jakarta Sans + Space Mono (voir exception ci-dessus).
- **Décor du hero** (décidé le 20/12/2026) : des pétales qui sont la virgule du logo seule (le « 9 », jamais les 3 rassemblées), emportés par le vent en rafales, qui fuient la souris et se soulèvent au défilement (canvas `#heroPetals` dans `fx.js`, tracé généré par `python3 tools/identite/virgule.py`). Le propriétaire n'aime PAS : la lune (retirée le 20/12/2026), le grand logo en filigrane derrière le titre, les ronds/anneaux autour du logo, les bulles de verre. Rester dans l'univers Otsutsuki (virgules, chakra), jamais derrière le titre.
- **Verre façon Apple** : bloc « VERRE » en bas de `style.css` (menu, barre de question, cartes de l'offre, FAQ, formulaire, fenêtres).
- **Effets** (aurore, particules, bordures lumineuses, cartes éclairées par la souris) : bloc « EFFETS » en bas de `style.css` + `fx.js`. Toujours coupés avec `prefers-reduced-motion`, mis en pause hors écran, et légers (animer `transform`/`opacity`, pas de `mix-blend-mode`, pas de texte redessiné en continu). Mesurer les images/seconde avant d'en ajouter.

### 1. Les 3 questions (ordre du regard) — à vérifier sur chaque page avant de livrer
1. **Où l'œil tombe-t-il en premier ?** → doit être le titre + le bouton principal.
2. **Qu'est-ce qui est remarqué ensuite ?** → la preuve (prix, garanties, avis, chiffres).
3. **Qu'est-ce qui est complètement raté ?** → ne doit être que du secondaire (mentions, pied de page). Si une information importante est ici, la remonter.
Contrôle pratique : capture d'écran floutée (blur) de l'écran d'accueil, un seul point focal doit ressortir.

### 2. La conversion est la priorité n°1
Un site n'a pas besoin d'être une œuvre d'art, il doit convertir. Sans défiler, l'écran d'accueil doit dire :
1. **Qui est l'entreprise** (métier + lieu) ;
2. **Ce que le visiteur doit faire ensuite** (un seul bouton principal, répété ; numéro de téléphone cliquable ; barre d'appel collée en bas sur mobile) ;
3. **Pourquoi il doit s'en soucier** (bénéfice concret + preuve : prix annoncé, délai, garanties).
Ajouter : formulaire court, réponses aux objections (FAQ : prix, délai, engagement), preuves (avis, qualifications), choix par situation du client plutôt que par jargon métier.

## Technique du repo
- Push direct sur `main` autorisé par le propriétaire (Cloudflare redéploie). Branche de travail : `claude/gallant-shannon-3wv2ct`, fast-forward de `main` puis push des deux.
- CSP stricte (`_headers`) : scripts et polices en `'self'` uniquement, pas de script inline, pas de ressource externe.
- Démos du portfolio : `demos/<nom>/`, toujours `noindex`, bandeau « site de démonstration conçu par Lorano », entreprise fictive signalée comme telle, formulaires simulés (rien n'est envoyé), tarifs/avis marqués d'exemple.
- Les démos « cabinet-lauziere », « plomberie-dufau » et « rampe-coaching » sont générées : `python3 tools/demo-cabinet/build.py`, `python3 tools/demo-artisan/build.py` et `python3 tools/demo-coaching/build.py` (le dossier `tools/` n'est pas déployé, voir `.assetsignore`). Après un changement de CSS, relancer le build (le CSS publié est une copie).
- Test local : serveur statique qui rejoue le CSP de `_headers`, Playwright (Chromium) pour captures et vérification d'erreurs, contrôle à 1366 px et 390 px, aucun débordement horizontal.
