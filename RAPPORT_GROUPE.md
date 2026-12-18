# Projet VinciTasks – Compte rendu du TP4

**Membres :** Lara, Yann, Emna

**Dépôt GitHub :** [github.com/lara139/vincitasks](https://github.com/lara139/vincitasks)

---

## TP4 – Étape 1 : DAST avec OWASP ZAP

### 1. Configuration des règles ZAP

Le fichier [`zap-rules.tsv`](zap-rules.tsv), placé à la racine du dépôt, permet de définir la classification des alertes détectées par OWASP ZAP.

Chaque ligne contient un identifiant de règle, une décision (`FAIL`, `WARN` ou `IGNORE`) et un commentaire explicatif. Les champs sont séparés par de véritables tabulations.

Les décisions permettent de définir le comportement attendu du scan :

- **FAIL** : alerte considérée comme bloquante.
- **WARN** : alerte à surveiller ou à corriger.
- **IGNORE** : alerte volontairement ignorée, avec justification.

Une attention particulière a été portée à l'encodage du fichier. Un caractère BOM UTF-8 provoquait initialement une erreur de lecture dans ZAP. Le fichier a été réenregistré en UTF-8 sans BOM afin de permettre son interprétation correcte.

### 2. Création du workflow DAST

Un nouveau workflow GitHub Actions a été créé dans [`.github/workflows/dast.yml`](.github/workflows/dast.yml).

Il dispose de deux modes de déclenchement :

- `workflow_run` : lancement après la fin du workflow CD.
- `workflow_dispatch` : lancement manuel depuis GitHub Actions.

Le job ne s'exécute automatiquement que lorsque le workflow CD se termine avec succès.

Les différentes étapes du workflow sont les suivantes :

1. Récupération du code source.
2. Construction de l'image Docker de l'application avec la version `dast`.
3. Démarrage du conteneur VinciTasks sur le runner GitHub Actions.
4. Vérification de la disponibilité de l'application à l'aide de l'endpoint `/health`.
5. Création d'une tâche de test via une requête HTTP POST.
6. Lancement du scan baseline OWASP ZAP sur l'endpoint `/tasks`.
7. Archivage des rapports HTML et JSON.
8. Arrêt du conteneur de l'application.

Les rapports sont archivés avec `actions/upload-artifact@v4`. La condition `if: always()` permet de conserver les rapports même lorsque le scan échoue.

**Téléchargement des rapports DAST :**

Les rapports complets générés par OWASP ZAP sont disponibles dans les artefacts du workflow GitHub Actions :

1. Ouvrir l'onglet [Actions du dépôt GitHub](https://github.com/lara139/vincitasks/actions).
2. Sélectionner une exécution du workflow **DAST**.
3. Descendre jusqu'à la section **Artifacts**.
4. Télécharger l'archive `rapports-dast`.

Cette archive contient les rapports détaillés au format HTML et JSON.

### 3. Exécution du scan DAST

Le workflow a été lancé manuellement depuis GitHub Actions sur la branche `fix/securite`.

Le scan a d'abord rencontré un problème lié à l'encodage du fichier `zap-rules.tsv`. Après correction de l'encodage UTF-8 sans BOM, l'outil OWASP ZAP a pu exécuter correctement son analyse.

![Exécution du scan DAST](preuves/TP04/scan_DAST.png)

### 4. Analyse du rapport OWASP ZAP

Le rapport HTML généré par ZAP permet de consulter les alertes détectées, les URL concernées et les recommandations associées.

Le premier scan a notamment détecté l'absence de plusieurs en-têtes HTTP de sécurité. L'alerte concernant `X-Content-Type-Options` a été classée comme bloquante (`FAIL`).

À la suite de cette analyse, plusieurs en-têtes ont été ajoutés dans [`app/__init__.py`](app/__init__.py), à l'aide d'un gestionnaire Flask `after_request` :

- `X-Content-Type-Options: nosniff`
- `Content-Security-Policy`
- `Cache-Control: no-store`
- `Permissions-Policy: camera=(), microphone=(), geolocation=()`
- `Cross-Origin-Resource-Policy: same-origin`

Un nouveau scan a ensuite été effectué afin de vérifier les corrections.

![Rapport OWASP ZAP](preuves/TP04/rapport_zap.png)

### 5. Classification et justification des alertes

Le premier scan a fait apparaître les alertes suivantes :

| Identifiant | Alerte | Décision | Justification |
|---|---|---|---|
| 10021 | X-Content-Type-Options Header Missing | FAIL | L'absence de cet en-tête peut permettre au navigateur de déduire le type MIME d'une ressource. Cela augmente le risque d'attaques par MIME sniffing. La correction est considérée comme obligatoire. |
| 10038 | Content Security Policy Header Not Set | WARN | L'absence de CSP ne permet pas de définir explicitement les sources de contenu autorisées. Une politique restrictive contribue à limiter les risques d'injection de contenu, notamment les attaques XSS. |
| 10063 | Permissions Policy Header Not Set | WARN | L'absence de cet en-tête ne permet pas de restreindre explicitement certaines fonctionnalités du navigateur, comme la caméra ou la géolocalisation. |
| 90004 | Cross-Origin-Resource-Policy Header Missing or Invalid | WARN | L'absence de cet en-tête ne définit pas de restriction explicite concernant le chargement des ressources depuis d'autres origines. |
| 10049 | Storable and Cacheable Content | IGNORE | Cette alerte concerne la possibilité de mise en cache des réponses HTTP. Elle est ignorée dans le cadre du TP, car la configuration `Cache-Control: no-store` a été retenue pour privilégier la confidentialité des données. |

Le premier scan a donc permis d'identifier plusieurs points à améliorer dans la configuration des réponses HTTP de l'application.

Les décisions de classification sont cohérentes avec les principes de la PSSI concernant la sécurisation des applications, la protection des données et la maîtrise des échanges HTTP.

---

## TP4 – Étape 2 : Corriger et protéger

### 1. Ajout des en-têtes de sécurité

À la suite du premier scan OWASP ZAP, plusieurs alertes ont été identifiées concernant l'absence d'en-têtes de sécurité.

J'ai ajouté une fonction `@app.after_request` dans le fichier [`app/__init__.py`](app/__init__.py) afin d'ajouter automatiquement les en-têtes de sécurité aux réponses HTTP de l'application.

Les protections mises en place sont les suivantes :

- `X-Content-Type-Options: nosniff` : empêche le navigateur de deviner le type MIME d'une réponse.
- `Content-Security-Policy` : définit une politique de sécurité avec les directives `default-src`, `frame-ancestors`, `form-action` et `base-uri`.
- `Cache-Control: no-store` : empêche la mise en cache des réponses.
- `Permissions-Policy` : désactive l'accès à certaines fonctionnalités du navigateur, notamment la caméra, le microphone et la géolocalisation.
- `Cross-Origin-Resource-Policy: same-origin` : limite le chargement des ressources aux requêtes de même origine.

### 2. Tests de non-régression

J'ai créé le fichier [`tests/test_en_tetes.py`](tests/test_en_tetes.py) afin de vérifier la présence des trois en-têtes obligatoires demandés dans le TP :

- `X-Content-Type-Options`
- `Content-Security-Policy`
- `Cache-Control`

Les vérifications sont réalisées sur plusieurs routes de l'application : `/`, `/health` et `/tasks`.

L'exécution de la commande suivante :

`python -m pytest tests/test_en_tetes.py -v`

a donné le résultat suivant :

**3 tests réussis sur 3.**

Ces tests permettent de vérifier que les en-têtes restent présents et de détecter une éventuelle régression lors de futures modifications.

### 3. Nouveau scan DAST

Après les corrections, j'ai relancé le workflow [DAST](.github/workflows/dast.yml) sur GitHub Actions afin de vérifier que les alertes précédemment détectées avaient disparu.

Le dernier rapport OWASP ZAP confirme les corrections :

| Alerte | Résultat final |
|---|---|
| 10021 – X-Content-Type-Options Header Missing | Corrigée |
| 10038 – CSP Header Not Set | Corrigée |
| 10055 – CSP: Failure to Define Directive with No Fallback | Corrigée |
| 10049 – Non-Storable Content | Conservée volontairement |

L'alerte 10049 est liée à l'utilisation de `Cache-Control: no-store`. Elle est conservée volontairement afin d'empêcher la mise en cache des réponses de l'application.

La dernière analyse ne présente donc plus d'alerte classée bloquante ou nécessitant une correction supplémentaire selon les règles retenues.

**Preuve du résultat final :**

![Rapport final des en-têtes de sécurité](preuves/TP04/rapport_header.png)

Le rapport complet de cette dernière analyse peut être téléchargé depuis les artefacts de l'exécution du workflow [DAST sur GitHub Actions](https://github.com/lara139/vincitasks/actions), dans l'archive `rapports-dast`.

---

## TP4 – Étape 3 : IAST pédagogique

**Fichier concerné :** [`tests/test_iast.py`](tests/test_iast.py)

Le test utilise une sonde qui intercepte les appels à `execute()` de SQLite afin de surveiller les requêtes SQL (puits instrumenté). Il injecte un marqueur `ZZTAINTZZ` dans différentes entrées utilisateur : création, recherche et import de tâches. La sonde vérifie si ce marqueur apparaît directement dans le texte de la requête SQL. Si c'est le cas, cela indique qu'une donnée utilisateur a potentiellement été intégrée sans paramétrage. Le test permet ainsi de vérifier la séparation entre les données utilisateur et les instructions SQL.