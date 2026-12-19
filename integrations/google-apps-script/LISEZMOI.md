# Installer le back-office Voyaveo (gratuit, 15 minutes)

Le script Google gère : les **articles** du blog, les **demandes clients**, la **newsletter**, la **mesure d'audience**
et l'affichage des **commissions Travelpayouts**. Tout est rangé dans un seul Google Sheets.

## 1. Créer le fichier et le script
1. Créez un Google Sheets vide nommé « Voyaveo – Back-office ».
2. Menu **Extensions → Apps Script**. Effacez le contenu et collez tout le fichier `Code.gs`. Enregistrez.
3. **Paramètres du projet** (roue dentée) → **Propriétés du script** → ajoutez :
   - `ADMIN_KEY` : une longue phrase secrète de **16 caractères au moins** (c'est le mot de passe du tableau de bord ; après 10 essais faux, la connexion est bloquée 15 minutes) ;
   - `DEPLOY_HOOK` : l'adresse *Deploy hook* de Cloudflare Pages (étape 3) ;
   - `TP_TOKEN` : votre jeton API Travelpayouts (facultatif, étape 4) ;
   - `NOTIFY_EMAIL` : votre e-mail pour être prévenu à chaque demande (facultatif).
4. **Déployer → Nouveau déploiement** → type **Application Web** :
   - Exécuter en tant que : **Moi** ;
   - Qui a accès : **Tout le monde** (le site doit pouvoir envoyer les demandes et les mesures ; tout le reste est protégé par `ADMIN_KEY`).
5. Autorisez l'accès quand Google le demande (Google Sheets, Google Drive pour les images des articles, envoi d'e-mails), puis copiez l'**URL de l'application Web** (elle finit par `/exec`).

## 2. Relier le site
1. Collez cette URL dans `src/affiliates.js`, ligne `leadsEndpoint`, puis republiez le site.
2. Ouvrez `/admin/` → onglet **Clients** → entrez votre `ADMIN_KEY`. Le mode démonstration disparaît.

Les onglets **Demandes**, **Articles**, **Mesures** et **Newsletter** se créent tout seuls. Ne renommez pas leurs colonnes.

## 3. Bouton « Publier » et articles programmés
1. Cloudflare → **Workers & Pages → votre projet → Settings → Builds → Deploy hooks → Add deploy hook**
   (nom : « Back-office », branche : `main`). Il faut que le site soit relié à GitHub (option B du `LISEZMOI.md` principal).
2. Copiez l'adresse donnée et collez-la dans la propriété `DEPLOY_HOOK` du script.
3. Dans l'éditeur Apps Script, choisissez la fonction `installerPublicationQuotidienne` et cliquez **Exécuter** (une seule fois) :
   le site sera reconstruit chaque matin vers 6 h, pour publier les articles programmés.

Gardez cette adresse secrète : elle permet de relancer votre site.

## 4. Voir vos commissions Travelpayouts
1. Dans Travelpayouts : **Profile → API token**, copiez le jeton.
2. Collez-le dans la propriété `TP_TOKEN` du script.
3. Ouvrez `/admin/` → **Affiliation** : solde, prochain paiement, clics, réservations et commissions, par partenaire et par page.

Le jeton donne accès à vos statistiques : gardez-le seulement ici, jamais dans `src/` ni dans un message.
Expedia et NordVPN ne passent pas par Travelpayouts : leurs revenus se lisent dans leur propre compte.

## Mettre à jour le script
Après chaque modification de `Code.gs` : remplacez tout le contenu, puis **Déployer → Gérer les déploiements → Modifier → Nouvelle version**
(l'URL ne change pas). Si Google demande une nouvelle autorisation, acceptez-la.

## Données personnelles
Les demandes contiennent des données personnelles (nom, téléphone). Au Maroc, la loi 09-08 encadre ces données :
renseignez-vous auprès de la CNDP sur la déclaration à faire avant d'utiliser le formulaire en production.
Ne gardez que ce qui sert à répondre, et supprimez une demande si le client le demande (suppression de la ligne).
La mesure d'audience est anonyme : ni cookie, ni adresse IP, ni identifiant. L'onglet **Mesures** grossit avec le temps :
vous pouvez effacer les lignes de plus d'un an.
