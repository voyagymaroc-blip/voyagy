# Site Voyaveo : mode d'emploi

## 1. Gagner des commissions : l'ordre à suivre

1. **Mettez le site en ligne d'abord** (partie 2). Les partenaires regardent le site avant d'accepter.
2. **Créez votre compte Travelpayouts**, ajoutez l'adresse du site comme « Projet ».
3. **Vérification** : collez le script donné par Travelpayouts dans `src/travelpayouts.html`. Il s'ajoute à toutes les pages.
4. **Demandez les partenaires** : Aviasales, Booking.com, GetYourGuide, Airalo, Klook, Discover Cars (voitures), Kiwitaxi (transferts), EKTA (assurance). Si l'un n'est pas proposé, laissez-le vide.
5. **Collez un lien par partenaire** dans `src/affiliates.js` (`partners`). Prenez le lien **long**, qui contient `u=`, pas le lien raccourci.
   Le site l'adapte seul à chaque ville, vol, hôtel et activité.
6. **Croisières** : rejoignez Expedia Travel Creator et collez votre lien dans `expedia`.
   **VPN** : absent de Travelpayouts. Inscrivez-vous sur nordvpn.com/fr/affiliate et collez le lien dans `nordvpn` : le VPN apparaît alors sur le site.
   **White Label des vols** : Travelpayouts > **White Label > WL Web > Create new > Widget**. Projet : votre site ; langues :
   français, arabe, anglais, espagnol ; devise : MAD si proposée, sinon EUR. Couleurs Voyaveo : bleu `#013885`, bouton `#FDC112`.
   Dans l'onglet du code, repérez `wl_id=12345` et collez seulement le nombre dans `whiteLabelId` : la page **Vols** l'affiche.
7. **Contrôlez** : `/admin/` > onglet **Affiliation**. Cliquez sur « Tester » pour chaque partenaire, puis vérifiez que le clic
   apparaît dans votre compte. C'est la seule vraie preuve que la commission sera comptée.
8. Dans votre compte, vérifiez dès le début les **moyens de paiement proposés au Maroc** et le montant minimum de retrait.

**Suivre les liens** : chaque lien Travelpayouts porte un SubID ajouté tout seul, sous la forme `langue__page__bouton`
(ex. `fr__voyage_istanbul__voiture_istanbul`). Dans Travelpayouts : **Reports > Performance**, puis groupez par SubID pour voir
quelle page et quel bouton rapportent. Ces chiffres s'affichent aussi dans `/admin/` > **Affiliation** une fois le jeton
ajouté (voir `integrations/google-apps-script/LISEZMOI.md`).

**Être payé** : Travelpayouts > **Finance > Payout methods** > pays de résidence : Maroc. Minimum : 400 € ou 400 $ par virement
bancaire, 50 $ par PayPal (page officielle lue le 14/12/2026). Le paiement est automatique une fois le minimum atteint.

Tant qu'un lien est vide, le bouton renvoie vers le site public du partenaire : ça marche, mais **sans commission**.

Travelpayouts propose aussi **Drive**, un script qui transforme les liens du site en liens affiliés. Il se colle au même endroit (étape 3).

Contact : l'e-mail `contactEmail` (voyagymaroc@gmail.com) dans `src/affiliates.js`. La chaîne WhatsApp (`whatsappChannel`) reste vide : ses liens sont masqués.
La page « Planifier mon voyage » ne stocke rien : elle ouvre la messagerie du visiteur avec un e-mail prêt pour voyagymaroc@gmail.com.

## Nouveaux outils (ce qui distingue Voyaveo)

- **Où partir ?** (`destinations.html`) : 17 destinations filtrées par visa, mois et envie, avec une fiche par destination.
- **Visa** (`visa.html`) : règles d'entrée pour un passeport marocain, et ce qu'un visa Schengen valide change.
- **Budget** (`budget.html`) : coût total en dirhams, épargne mensuelle, bouton « Nous écrire par e-mail » vers « Planifier mon voyage ».
- **Voitures et transferts** (`transport.html`) : Discover Cars et Kiwitaxi. Villes et pays : `src/transport.py`.
- **Croisières** (`croisieres.html`) : choix par visa et par saison (itinéraires types, sans prix ni dates).

Données : `src/travel_data.py`. Textes des 4 langues : `src/content_tools.py`. Pages : `src/tools_pages.py`. Styles et scripts : `src/tools.css`, `src/tools.js`.

**À faire chaque mois : relire les visas.** Corrigez `VISAS` dans `src/travel_data.py`, puis changez `VISA_DATE`
(la date s'affiche sur le site). Ne changez jamais la date sans avoir vérifié les règles.

Pour ajouter une photo à une destination : placez `nom.jpg` dans `src/img/`, puis écrivez `"nom"` à la place de `None` dans sa fiche.

Les cartes de croisière (côtes, escales, flèches, durée) sont dessinées par `src/seamap.py`. Pour changer une escale, modifiez
`CRUISE_MAP` dans `src/travel_data.py`. Ce sont des itinéraires types : les dates et escales exactes sont chez le partenaire.

## Organisation du dossier

```
voyagy-site/
├── public/            ← le site prêt à mettre en ligne (généré, ne pas modifier à la main)
├── src/               ← le « moteur » : textes des 4 langues, styles, scripts, images, tableau de bord
├── content/blog/      ← les articles écrits avec l'éditeur (fr, ar, en, es)
├── integrations/      ← le script Google Sheets pour les demandes clients
├── functions/         ← l'assistant IA (fonction Cloudflare Pages, bloqué pour l'instant)
├── lib/assistant/     ← ce que l'assistant connaît (recréé à chaque construction)
└── .python-version   ← version de Python utilisée par Cloudflare Pages (3.12)
```

Pour reconstruire le site sur votre ordinateur : `python3 src/build.py` (Python 3, aucune installation en plus).

## 2. Mettre le site en ligne gratuitement

Le site est hébergé gratuitement sur **Cloudflare Pages** (https inclus, pas de limite de visites).

**Option B, recommandée (avec publication d'articles depuis le back-office)** :
1. Créez un compte GitHub gratuit et un dépôt **privé** ; envoyez-y tout le dossier du site.
2. Créez un compte gratuit sur **dash.cloudflare.com**.
3. Cloudflare → **Workers & Pages → Create → Pages → Connect to Git** → autorisez GitHub → choisissez le dépôt.
4. Réglages de construction :
   - *Framework preset* : **None**
   - *Build command* : `python src/build.py public`
   - *Build output directory* : `public`
   - *Environment variables* : ajoutez `PYTHON_VERSION` = `3.12`
5. Cliquez **Save and Deploy**. Le site est en ligne en 1 à 2 minutes sur une adresse `….pages.dev`.
6. Chaque modification envoyée sur GitHub (et chaque article publié depuis `/admin/`) reconstruit le site tout seul.

**Relier votre domaine voyaveo.com** :
1. Cloudflare → **Add a domain** → tapez `voyaveo.com` → offre **Free**.
2. Cloudflare vous donne 2 adresses de serveurs DNS (« nameservers »). Chez le vendeur de votre domaine, remplacez
   les serveurs DNS actuels par ces 2 adresses. Cela prend de quelques minutes à 24 h.
3. Ensuite : **Workers & Pages → votre projet → Custom domains → Set up a custom domain** → `voyaveo.com`,
   puis recommencez avec `www.voyaveo.com`. Cloudflare crée les réglages DNS et le https tout seul.

**Option A, rapide (sans éditeur d'articles)** : **Workers & Pages → Create → Pages → Upload assets**, puis glissez le dossier `public`.
Attention : un projet créé ainsi ne peut pas être relié à GitHub plus tard, et le bouton « Publier » du back-office ne marche pas.

**Articles programmés** : un article daté dans le futur reste caché, puis apparaît au premier déploiement fait à partir de sa date.
- Option B : le script Google relance le site chaque matin (fonction `installerPublicationQuotidienne`, voir
  `integrations/google-apps-script/LISEZMOI.md`).
- Option A : lancez `python src/build.py` puis envoyez de nouveau le dossier `public`, chaque jour de publication.

Après la mise en ligne :
- le domaine est https://voyaveo.com (variable `VOYAGY_DOMAIN` pour en changer) ;
- ajoutez le site dans Google Search Console et envoyez `sitemap.xml` (il contient les 4 langues).

## 3. Langues

Le site existe en français (racine), arabe (`/ar/`), anglais (`/en/`) et espagnol (`/es/`).
Les textes de chaque langue sont dans `src/content_fr.py`, `content_ar.py`, `content_en.py`, `content_es.py`.

## 4. Back-office : `votre-site/admin/`

Le back-office est gratuit : **Google Sheets** sert de base de données, un **script Google** (`integrations/google-apps-script/Code.gs`)
sert d'API, et **Cloudflare Pages** reconstruit le site quand vous publiez. Installation : `integrations/google-apps-script/LISEZMOI.md` (15 minutes).
Tant que rien n'est branché, `/admin/` s'affiche en **mode démonstration** (données fictives, rien n'est mis en ligne).

| Onglet | Ce que vous faites | Où sont les données |
|---|---|---|
| Vue d'ensemble | Résumé : demandes, audience, articles, réglages à faire | — |
| Clients | Suivre chaque demande « Planifier mon voyage » : statut, notes, WhatsApp | onglet **Demandes** |
| Affiliation | Commissions Travelpayouts par partenaire et par page | API Travelpayouts (jeton gardé chez Google) |
| Articles | Écrire, traduire (FR, AR, EN, ES), programmer et publier | onglet **Articles** |
| Statistiques | Pages vues, clics partenaires, taux de clic, sources, langues, appareils, conseils automatiques | onglet **Mesures** |

**Publier un article** : *Articles → Nouvel article*. Il n'y a que 4 choses à remplir : le **titre**, la **date**,
l'**image** (PNG ou JPEG, réduite automatiquement à 1 600 px) et le **texte**. Cliquez **Publier** : le site est reconstruit tout seul
et la page `blog-<adresse>.html` est en ligne en 1 à 2 minutes. L'adresse de la page et le résumé affiché sur Google sont créés
à partir du titre et du début du texte. Une date future programme la publication. Les images sont rangées dans un dossier privé
de votre Google Drive (« Voyaveo – images des articles »), puis copiées dans le site à chaque mise à jour.

**Mesure d'audience** : le site compte les pages vues, les clics vers les partenaires, les recherches, les demandes et les inscriptions,
sans cookie et sans donnée personnelle (pas de bandeau d'accord nécessaire). Google Analytics 4 reste possible en plus (`ga4Id`).

**Conditions pour « Publier »** : le site doit être relié à Cloudflare Pages par GitHub (option B ci-dessus), et l'adresse *Deploy hook*
de Cloudflare doit être enregistrée dans le script Google (`DEPLOY_HOOK`). Sans cela, les articles sont enregistrés mais pas mis en ligne.

## Protéger le tableau de bord (gratuit, conseillé)

Ce qui protège déjà le tableau de bord (rien à faire) :
- La page `/admin/` ne contient aucune donnée : clients, articles et commissions ne s'affichent qu'avec votre `ADMIN_KEY`.
- `ADMIN_KEY` doit faire **16 caractères au moins** (une phrase, ex. `Voyaveo-Riad-Bleu-2027-Atlas!`), sinon le script refuse la connexion.
- Après **10 clés fausses**, toute connexion est bloquée 15 minutes (contre les essais en série).
- Bouton **« Se déconnecter »**, et déconnexion automatique après **30 minutes** sans activité. La clé disparaît aussi quand vous fermez l'onglet.
- Google n'indexe pas `/admin/`, aucun autre site ne peut l'afficher, et la page ne charge que ses propres scripts (fichier `_headers`).

Pour qu'en plus personne d'autre ne puisse même ouvrir la page `/admin/` (conseillé, gratuit) :
1. Cloudflare → **Zero Trust** (offre gratuite, jusqu'à 50 personnes) → **Access → Applications → Add an application → Self-hosted**.
2. Adresse : `voyaveo.com` + chemin `admin` (ajoutez aussi `www.voyaveo.com` + `admin`). Règle : **Allow**, **Emails** = votre adresse e-mail.
3. À chaque visite de `/admin/`, Cloudflare vous envoie un code par e-mail ; vous seul pouvez entrer.

Ne donnez jamais votre `ADMIN_KEY` par message, et changez-la (Propriétés du script) si vous pensez qu'elle a été vue.

## Adresses des pages

Cloudflare Pages affiche les pages sans « .html » (ex. `voyaveo.com/vols`). Le site est réglé pour cela : les adresses envoyées
à Google (sitemap, adresse officielle de chaque page) et les statistiques du tableau de bord utilisent déjà cette forme.
Les anciens liens en « .html » marchent toujours (Cloudflare redirige tout seul).

## Rappel légal

Voyaveo reste un site de contenu : ne prenez jamais l'argent d'une réservation et ne confirmez aucune réservation
vous-même (loi 11.16). Les réservations se font chez les partenaires.

Les données des clients (nom, téléphone) sont des données personnelles : au Maroc, la loi 09-08 s'applique.
Renseignez-vous auprès de la CNDP sur la déclaration à faire avant d'utiliser le formulaire en production.

## Assistant voyage (IA)

Une bulle « Assistant voyage » (en bas à gauche, à droite en arabe) répond aux visiteurs dans leur langue et propose jusqu'à
3 offres : vols, hôtels, activités, voitures, transferts, croisières, assurance, eSIM ou une page Voyaveo. Les offres passent
par vos liens affiliés (suivi `langue__page__assistant_vol`, etc.).

- Le serveur de l'assistant : `functions/api/assistant.js` (fonction Cloudflare Pages, adresse `/api/assistant`).
- Ce que l'assistant connaît : `lib/assistant/catalog.mjs`, recréé par `src/build.py` (destinations, croisières, transport, pages).
- La fenêtre : `src/assistant.js` et les styles « Assistant voyage » de `src/tools.css`.

**État actuel : bloqué** (`AI_ON = False` dans `src/build.py`). Rien ne s'affiche et rien n'est payé.

**Pour l'activer plus tard** : mettez `AI_ON = True` dans `src/build.py`, puis :
1. Créez un compte sur https://console.anthropic.com, ajoutez un moyen de paiement et une **limite de dépenses mensuelle**, puis créez une clé API.
2. Cloudflare → **Workers & Pages → votre projet → Settings → Variables and Secrets → Add** :
   type **Secret**, nom `ANTHROPIC_API_KEY`, valeur = la clé. Ne la mettez jamais dans les fichiers du site ni dans un message.
3. Relancez la construction du site (**Deployments → Retry deployment**, ou publiez un article). La bulle apparaît toute seule ;
   tant que la clé manque, elle reste cachée.

Protections déjà en place : seules les pages de votre site peuvent l'appeler, 20 questions au plus par visiteur et par 10 minutes,
réponses courtes (coût maîtrisé). Seule l'adresse `/api/assistant` passe par la fonction (`_routes.json`) : le reste du site
ne consomme pas le quota gratuit de Cloudflare (100 000 appels par jour).

### Prix des vols mis à jour automatiquement

- Le serveur : `functions/api/prices.js` (adresse `/api/prices`). Il demande à Aviasales (Travelpayouts) le prix
  aller-retour le plus bas trouvé récemment pour chaque route affichée sur le site, et le garde 6 heures en cache.
- Le navigateur affiche « dès … » sur les boutons de vols, converti dans la devise choisie par le visiteur (`src/site.js`).
- **Pour l'activer** : Cloudflare → **Workers & Pages → votre projet → Settings → Variables and Secrets → Add** :
  type **Secret**, nom `TP_TOKEN`, valeur = votre jeton API Travelpayouts (compte Travelpayouts → Profil → Jeton API).
  Ne le mettez jamais dans les fichiers du site ni dans un message. Puis relancez un déploiement.
- Tant que le jeton manque, aucun prix ne s'affiche et le site marche normalement.


Modèle : Claude Opus 5.5 par défaut. Pour réduire le coût, ajoutez dans Cloudflare la variable `VOYAGY_AI_MODEL` = `claude-haiku-5-5`.
Protections : 20 questions par visiteur toutes les 10 minutes, messages de 1 000 caractères au plus, réponses courtes.
Les messages sont envoyés à Anthropic pour générer la réponse ; la page Confidentialité l'indique.

## Lettre Voyaveo (newsletter)

Un bloc « La lettre Voyaveo » est en haut du pied de page, sur toutes les pages et dans les 4 langues. La case d'accord n'est jamais pré-cochée.
- Avec `leadsEndpoint` réglé dans `src/affiliates.js`, les inscrits arrivent dans l'onglet **Newsletter** de votre Google Sheets
  (une ligne par adresse, sans doublon). Après avoir collé le nouveau `Code.gs`, faites **Déployer > Gérer les déploiements > Nouvelle version**.
- Sans `leadsEndpoint`, le formulaire prépare un e-mail d'inscription vers `contactEmail`.
- Pour envoyer la lettre : importez la liste de l'onglet Newsletter dans un outil d'e-mailing (par exemple Brevo ou MailerLite,
  qui ont une offre gratuite) ; il ajoute le lien de désinscription obligatoire.
