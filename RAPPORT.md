# Rapport de TP – CI/CD M1

Nom(s) : SCHWITZGABEL Lara
Dépôt : lara139\vincitasks


# TP01 – Contrôle des changements et premier pipeline


## A – Préparation du projet et gestion des changements

**Fichiers concernés :** [CODEOWNERS](.github/CODEOWNERS) · [Modèle de Pull Request](.github/pull_request_template.md)

- Lancement en local du projet

L'application VinciTasks a été lancée en local après installation des dépendances. Les tests initiaux ont permis de vérifier son bon fonctionnement avant les modifications.


Les 6 tests initiaux passent avec succès en 0,19 seconde et Ruff ne détecte aucune erreur.


![Capture d'écran – code fonctionne local](preuves/TP01/A/code_fonctionne_local.png)


- Mise en place de CODEOWNERS et du modèle de Pull Request


Deux fichiers ont été ajoutés dans le dossier .github du dépôt.


Le fichier CODEOWNERS permet d'associer certains fichiers ou dossiers à des responsables afin de faciliter leur relecture.


![Capture d'écran – CODEOWNERS](preuves/TP01/A/CODEOWNERS.png)


Le fichier pull_request_template.md permet de proposer automatiquement une structure lors de la création d'une Pull Request. Il aide à présenter les modifications et les vérifications effectuées.


![Capture d'écran – modele PR](preuves/TP01/A/modele_PR.png)


- Règles de protection choisies et justification


Les règles suivantes ont été activées sur la branche principale `main` :


- **Require a pull request before merging** : évite les modifications directes sur `main` sans relecture préalable.

- **Require approvals** : impose la validation d'un autre membre avant la fusion pour limiter les erreurs non détectées.

- **Dismiss stale pull request approvals when new commits are pushed** : évite qu'une ancienne validation reste valable après de nouvelles modifications non vérifiées.

- **Require review from Code Owners** : garantit que les fichiers concernés sont relus par leurs responsables.

- **Require conversation resolution before merging** : évite de fusionner du code alors que des remarques de revue restent sans réponse.

- **Restrict deletions** : empêche la suppression accidentelle de la branche principale.

- **Block force pushes** : protège l'historique Git contre les réécritures forcées.

- **Bypass list vide** : empêche les utilisateurs ou rôles autorisés de contourner les règles de protection.


![Capture d'écran – regle1](preuves/TP01/A/regle1.png)

![Capture d'écran – regle2](preuves/TP01/A/regle2.png)

![Capture d'écran – regle3](preuves/TP01/A/regle3.png)


- Preuve du refus de push direct :


Une tentative de push direct sur la branche main a été réalisée après l'activation des règles de protection. GitHub a refusé l'opération avec l'erreur GH013, indiquant que les modifications doivent obligatoirement passer par une Pull Request. Cela confirme que la protection de la branche fonctionne.


![Capture d'écran – refus push](preuves/TP01/A/refus_push.png)


- Ajout des tests


Deux tests ont été ajoutés dans tests/test_tasks.py pour vérifier la priorité par défaut (normale) et le refus d'une priorité invalide avec un code HTTP 400.


L'ensemble de la suite de tests a ensuite été exécuté avec succès : 8 tests réussis sur 8.


![Capture d'écran – tests ajoutes](preuves/TP01/A/tests_ajoutes.png)


- Création et fusion de la Pull Request


Une Pull Request a été créée depuis la branche feat/priorite-taches pour proposer les modifications dans la branche main.


Les commits respectent la convention Conventional Commits :

    - feat: ajout du champ priorite

    - test: ajout des tests de priorite


La Pull Request a ensuite été validée pour être fusionnée dans main par un autre membre du dépôt.


![Capture d'écran – commits](preuves/TP01/A/commits.png)


- Approbation de la PR par un autre membre


Un autre membre, YSO-DEV, a examiné les modifications, laissé un commentaire et approuvé la Pull Request avant sa fusion.


![Capture d'écran – validation pr autre](preuves/TP01/A/validation_pr_autre.png)


## B – Mise en place et validation du pipeline CI

**Fichiers concernés :** [Workflow CI](.github/workflows/ci.yml) · [Tests Python](tests/test_tasks.py)

- Durée du pipeline avant :


Le pipeline CI a été exécuté avec succès. La durée totale du job était de 8 secondes, dont 3 secondes consacrées à l'installation des dépendances avec pip install.


Le pipeline automatise l'installation des dépendances, la vérification du code avec Ruff et l'exécution des tests avec Pytest.

![Capture d'écran – pipeline initial](preuves/TP01/B/pipeline_initial.png)


- Génération d'une erreur dans le pipeline en modifiant le test test_health :


Pour vérifier le fonctionnement de la CI, le test test_health a été volontairement modifié afin de provoquer une erreur.


Le pipeline a détecté l'échec du test et s'est terminé en erreur. Cela permet de vérifier que les problèmes sont signalés automatiquement lors d'une modification du code.

![Capture d'écran – erreur pipeline](preuves/TP01/B/erreur_pipeline.png)


- Correction de l'erreur avec git revert HEAD


Après avoir constaté l'échec du pipeline, la modification qui avait provoqué l'erreur a été annulée avec la commande git revert HEAD.


Une nouvelle exécution du pipeline a ensuite confirmé que les tests fonctionnaient à nouveau correctement.

![Capture d'écran – revert HEAD pipeline](preuves/TP01/B/revert_HEAD_pipeline.png)


Le test défectueux a été détecté environ 7 secondes après le lancement du pipeline.


Ce délai correspond au temps d'exécution de la vérification automatique, sans compter le temps d'attente avant le lancement du pipeline, qui dépendait de la validation par un autre membre de l'équipe.


Cette durée est importante car elle permet à l'équipe d'identifier rapidement les erreurs introduites dans le code. Plus le retour est rapide, plus les corrections peuvent être effectuées tôt et moins le risque d'intégrer du code défectueux dans la branche principale est élevé.


![Capture d'écran – temps reperage](preuves/TP01/B/temps_reperage.png)


## C – Optimisation et contrôles obligatoires de la CI

**Fichier concerné :** [Workflow CI](.github/workflows/ci.yml)

- Comparaison des durées d'installation avec et sans cache


Avant la mise en place du cache, l'installation des dépendances avec pip install durait environ 12 secondes.


![Capture d'écran – sans cache](preuves/TP01/C/sans_cache.png)


Après l'ajout du cache, les durées observées étaient les suivantes :

    - Deuxième exécution : 13 secondes.

    - Troisième exécution : 14 secondes.


Les résultats ne montrent pas de réduction du temps d'installation. Le projet ayant peu de dépendances, le temps nécessaire à leur installation est déjà relativement court. Ici, le cache n'apporte pas de gain visible.


![Capture d'écran – avec cache1](preuves/TP01/C/avec_cache1.png)


![Capture d'écran – avec cache2](preuves/TP01/C/avec_cache2.png)


- Pipeline obligatoire :


Lorsqu'un test est défectueux, le pipeline échoue et GitHub grise le bouton de fusion de la Pull Request. Il n'est donc pas possible de fusionner les modifications tant que les vérifications obligatoires ne sont pas validées.


![Capture d'écran – mr grisee](preuves/TP01/C/mr_grisee.png)


- Badge CI :


Un badge a été ajouté au README.md pour afficher directement l'état du pipeline CI. Il permet de voir rapidement si les dernières vérifications du projet ont réussi.


![Capture d'écran – badge](preuves/TP01/C/badge.png)


- Difficultés rencontrées :

J'ai rencontré quelques difficultés lors de la configuration du pipeline et des règles de protection de main. Il a fallu faire plusieurs ajustements pour que les vérifications fonctionnent correctement.


# TP02 – Conteneurisation, versionnement et déploiement continu


## A – Construction et conteneurisation de l'application

**Fichiers concernés :** [Dockerfile](Dockerfile) · [Dockerfile complet](Dockerfile.full) · [.dockerignore](.dockerignore)

- Test de l'image en local&#x20;


L'image Docker a été construite et lancée en local. J'ai vérifié que l'application fonctionnait correctement et que le conteneur utilisait un utilisateur non-root (UID 10001).


![Capture d'écran – local user](preuves/TP02/A/local_user.png)


- Comparaison des tailles des images Docker

Après la construction des deux images, j'ai comparé leur taille avec la commande docker images vincitasks.


![Capture d'écran – taille images](preuves/TP02/A/taille_images.png)


L'image vincitasks:local occupe 198 MB, contre 1,64 GB pour vincitasks:full.

L'image `python:3.12-slim` est donc plus légère et permet de réduire l'espace disque utilisé.


## B – Déploiement continu sur les environnements de recette et de production

**Fichier concerné :** [Workflow CD](.github/workflows/cd.yml)

- Mise en place du déploiement&#x20;


Le workflow CD a été configuré pour automatiser la construction et le déploiement de l'image Docker sur les différents environnements.


Les deux environnements ont d'abord été créés avec des paramètres adaptés à chacun.&#x20;


![Capture d'écran – recette](preuves/TP02/B/recette.png)


![Capture d'écran – production](preuves/TP02/B/production.png)


- Déploiement en environnement de recette puis validation avant le déploiement en production :


L'application est d'abord déployée sur l'environnement de recette. Cela permet de vérifier son bon fonctionnement avant de passer en production.

Le passage en production nécessite une validation manuelle par un autre membre de l'équipe.


![Capture d'écran – validation prod](preuves/TP02/B/validation_prod.png)


- Déploiement en production :&#x20;


Une fois la validation effectuée, le workflow pousuit le déploiement sur l'environnement de production.&#x20;


![Capture d'écran – deploiement ok](preuves/TP02/B/deploiement_ok.png)


## C – Versionnement, publication et rollback

**Fichier concerné :** [Workflow de rollback](.github/workflows/rollback.yml)

- Publication de la release


La version 1.1.0 a été publiée sur GitHub sous forme de release. Elle permet de retrouver la version du projet et les notes associées.


![Capture d'écran – release](preuves/TP02/C/release.png)


- Lancement du rollback


Un retour à une version précédente a été lancé manuellement depuis GitHub Actions. J'ai renseigné la version 1.0.0 afin de restaurer cette version sur l'environnement de production.


![Capture d'écran – début](preuves/TP02/C/début.png)


- Exécution du rollback


Le workflow a récupéré l'image 1.0.0 depuis GitHub Container Registry, puis l'a déployée sur l'environnement de production.


Un smoke test a ensuite été exécuté pour vérifier que l'application répondait avec la version attendue.


Le workflow s'est terminé avec succès. Le job de rollback a duré 11 secondes, pour une durée totale d'exécution d'environ 30 secondes.


![Capture d'écran – rollback](preuves/TP02/C/rollback.png)


### Bonus – Automatisation des releases avec Release Please

**Fichiers concernés :** [Workflow Release Please](.github/workflows/release-please.yml) · [Configuration](release-please-config.json) · [Manifest de version](.release-please-manifest.json)


Pour automatiser le versionnement du projet, j'ai intégré **Release Please** dans GitHub Actions.


L'outil analyse les messages de commits respectant la convention Conventional Commits afin de déterminer automatiquement la prochaine version du projet.


La configuration repose sur deux fichiers :

- `release-please-config.json` : définit le type de versionnement utilisé (`simple`).

- `.release-please-manifest.json` : conserve la version actuelle du projet.


Un workflow `.github/workflows/release-please.yml` a également été ajouté. Il permet à Release Please de créer ou de mettre à jour automatiquement une Pull Request de release.


Un secret GitHub `RELEASE_PLEASE_TOKEN` a été configuré pour autoriser le workflow à effectuer les opérations nécessaires sur le dépôt.


Cette automatisation permet de limiter les manipulations manuelles lors de la préparation des releases et de conserver un historique de versions cohérent avec les commits.


**Résultat :** le versionnement est désormais géré automatiquement à partir des commits conventionnels, avec une release identifiée par un tag Git.


1. Exécution du workflow Release Please&#x20;


Le workflow Release Please s'exécute automatiquement à la suite des modifications intégrées sur la branche principale. Les exécutions présentées se sont toutes terminées avec succès.


![Capture d'écran – execution workflow release](preuves/TP02/Bonus/execution_workflow_release.png)


2. Validation de la PR de release par la CI


La PR de release déclenche automatiquement la CI. La vérification du code et les tests sous Python 3.11 et 3.12 sont réussis.


![Capture d'écran – validation PR release](preuves/TP02/Bonus/validation_PR_release.png)


3. Publication de l'image Docker versionnée


Après l'intégration de la PR de release, l'image Docker est publiée sur GitHub Container Registry (GHCR). Elle est disponible avec le tag de version 1.2.0, ainsi qu'avec un tag basé sur le commit.


![Capture d'écran – image docker versionnée](preuves/TP02/Bonus/image_docker_versionnée.png)


# TP03 – Sécurité dans le pipeline (secrets, SAST et SCA)

## A – Chasse aux secrets et durcissement des workflows

### Fichiers concernés

- [Configuration de l'application](app/config.py)
- [Workflow de sécurité](.github/workflows/security.yml)
- [Configuration Gitleaks](.gitleaksignore)
- [Configuration pre-commit](.pre-commit-config.yaml)
- [Configuration Dependabot](.github/dependabot.yml)
- [Script de déploiement](scripts/deploy.sh)
- [Point d'entrée WSGI](wsgi.py)

### Étape 1 – Inventaire des secrets

Un premier inventaire a été réalisé avec Gitleaks et Bandit afin de rechercher les secrets potentiellement exposés dans le dépôt.

**Détections Gitleaks**

| Fichier et ligne | Règle Gitleaks | Vrai secret ou faux positif ? | Justification |
|---|---|---|---|
| `app/config.py:10` | `generic-api-key` | Vrai secret | Clé d'accès au stockage détectée dans le code et dans l'historique Git. |

**Détections Bandit – Alertes B105**

| Fichier et ligne | Règle | Vrai secret ou faux positif ? | Justification |
|---|---|---|---|
| `app/config.py:8` | B105 | Valeur sensible codée en dur | Clé secrète Flask présente directement dans le code. |
| `app/config.py:10` | B105 | Vrai secret | Clé d'accès au stockage codée en dur. |

**Comparaison des deux outils**

Les deux outils détectent un secret associé à `STORAGE_SECRET_ACCESS_KEY` dans `app/config.py`, à la ligne 10.

Cependant, Gitleaks recherche les secrets exposés dans les fichiers et dans l'historique Git, tandis que Bandit analyse statiquement le code Python et repère notamment les chaînes ressemblant à des mots de passe grâce à la règle B105.

Les résultats ne sont donc pas identiques : Gitleaks a détecté une seule valeur, tandis que Bandit a également identifié la clé `SECRET_KEY` à la ligne 8. Les deux outils sont complémentaires.

### Étape 2 – Procédure de remédiation des secrets exposés

Lorsqu'un secret réel est découvert dans le code ou dans l'historique Git, l'équipe doit appliquer une procédure de remédiation dans un ordre précis.

**1. Révoquer immédiatement le secret**

La première action consiste à révoquer ou désactiver le secret compromis auprès du service concerné (clé API, accès au stockage, mot de passe, etc.).

Un nouveau secret doit ensuite être généré et ne doit jamais être ajouté directement dans le code source.

Cette action est prioritaire, car supprimer le secret du fichier ne suffit pas : il peut toujours être récupéré depuis l'historique Git.

**2. Prévenir les personnes concernées**

L'incident doit être signalé rapidement :
- Au responsable technique ou administrateur du projet.
- Au RSSI ou au responsable de la sécurité.
- À l'équipe DevOps ou aux personnes responsables de l'infrastructure.

Ils doivent être informés de la nature du secret exposé, de son emplacement et de la période pendant laquelle il a pu être accessible.

**3. Vérifier l'absence d'utilisation frauduleuse**

L'équipe examine les journaux d'activité du service concerné afin de rechercher :
- Des connexions inhabituelles ou provenant d'adresses IP inconnues.
- Des utilisations à des horaires inhabituels.
- Des requêtes ou opérations non autorisées.
- Une augmentation anormale de la consommation ou des coûts.

Les journaux GitHub et les journaux d'accès au service sont également examinés pour déterminer si le secret a pu être consulté ou utilisé.

Les éléments suspects sont conservés comme preuves et font l'objet d'une investigation.

**4. Corriger le code et sécuriser le secret**

Les valeurs sensibles sont supprimées du code source et remplacées par des variables d'environnement.

Le nouveau secret est stocké dans un gestionnaire de secrets, par exemple les secrets d'un environnement GitHub Actions.

L'application et le pipeline sont ensuite mis à jour pour utiliser ce nouveau secret sans l'exposer dans le dépôt.

**5. Faut-il réécrire l'historique Git ?**

La réécriture de l'historique Git peut être envisagée pour supprimer les anciennes versions contenant le secret, notamment à l'aide de `git filter-repo`.

Avantages :
- Évite que le secret reste visible dans les anciens commits du dépôt.
- Réduit le risque de récupération accidentelle depuis l'historique GitHub.

Risques :
- Modifie les identifiants des commits concernés.
- Peut perturber le travail des collaborateurs et nécessiter une synchronisation de leurs dépôts.
- Nécessite généralement un push forcé et une coordination avec l'équipe.

Limites :
- Ne révoque pas le secret.
- Ne supprime pas nécessairement les copies présentes dans les clones, forks, caches ou autres sauvegardes.
- Ne garantit pas que personne n'a déjà récupéré le secret.

La réécriture de l'historique est donc une mesure complémentaire. Elle ne remplace jamais la révocation du secret.

**Application au projet**

Une clé d'accès de type AWS a été détectée dans l'historique Git du projet. Je ne dispose toutefois pas d'un accès au compte AWS associé. Je n'ai donc pas pu procéder moi-même à sa révocation ni vérifier son état actuel.

La révocation reste à effectuer par le responsable disposant des droits sur ce compte. Cette limite doit être prise en compte : l'externalisation de la valeur dans le code et l'ajout d'une exception Gitleaks ne permettent pas de considérer cette clé comme neutralisée.

**Conclusion de la procédure**

L'ordre de priorité est donc le suivant : révoquer le secret, prévenir les responsables, rechercher une éventuelle utilisation frauduleuse, remplacer le secret dans le code et les outils de déploiement, puis envisager le nettoyage de l'historique Git.

### Étape 3 – Externalisation des secrets

Les valeurs sensibles précédemment codées en dur dans `app/config.py` ont été remplacées par des variables d'environnement à l'aide de `os.environ.get("NOM", "")`.

Cette modification permet de séparer la configuration de l'application du code source et d'éviter de stocker directement les secrets dans le dépôt.

Pour l'environnement de production, le principe consiste à stocker `SECRET_KEY` dans les secrets de l'environnement GitHub `production`, puis à transmettre cette valeur au conteneur lors du déploiement via le script `scripts/deploy.sh`.

Après ces modifications, les tests de l'application ont été exécutés afin de vérifier que le fonctionnement existant était conservé.

**Résultat :** les tests sont réussis après l'externalisation des secrets.

![Capture d'écran – tests réussis après externalisation](preuves/TP03/A/tests_ok.png)

Et on peut voir que le lancement de gitleaks n'affiche plus l'accès A.

![Capture d'écran – correction et externalisation des clés](preuves/TP03/A/correction_cle.png)


### Étape 4 – Gitleaks en CI et en pre-commit

**Intégration de Gitleaks dans GitHub Actions**

Un workflow de sécurité a été ajouté dans `.github/workflows/security.yml`. Il contient un job dédié à Gitleaks afin de rechercher automatiquement les secrets exposés.

L'étape `actions/checkout` utilise `fetch-depth: 0`, ce qui permet de récupérer l'ensemble de l'historique Git et de rechercher également les secrets présents dans les anciens commits.

**Premier résultat du scan**

Le premier lancement du workflow a échoué alors que les secrets avaient déjà été retirés du fichier `app/config.py`.

Cela s'explique par leur présence dans les anciens commits Git. Grâce à la récupération complète de l'historique, Gitleaks retrouve les anciennes valeurs.

![Capture d'écran – premier échec du job Gitleaks](preuves/TP03/A/echec_job.png)


**Gestion de la détection historique**

Le fichier `.gitleaksignore` a été ajouté pour référencer l'empreinte de la détection historique et éviter que celle-ci ne soit signalée à chaque nouvelle analyse.

Cette exception permet de distinguer une détection historique connue des nouvelles détections. Elle ne supprime toutefois pas le secret de l'historique et ne remplace pas sa révocation.

Dans le cas de la clé AWS, la révocation n'ayant pas pu être effectuée faute d'accès au compte, son état reste à confirmer par le responsable concerné.

![Capture d'écran – configuration Gitleaks ignore](preuves/TP03/A/gitleaksignore.png)


**Mise en place du hook pre-commit**

Un hook Gitleaks a également été configuré dans `.pre-commit-config.yaml`, puis installé avec `pre-commit install`.

Ce contrôle intervient directement avant la création d'un commit. Il permet de bloquer localement l'ajout d'un secret détecté, avant même que les modifications soient envoyées sur GitHub.

Un test a été réalisé avec un faux jeton commençant par `ghp_`, suivi de 36 caractères. Le commit a été refusé par le contrôle.

![Capture d'écran – commit refusé par le contrôle pre-commit](preuves/TP03/A/commit_refuse.png)


**Activation des protections GitHub**

Les paramètres de sécurité du dépôt ont également été vérifiés dans les paramètres GitHub, au niveau de la rubrique Code security.

![Capture d'écran – paramètres Code Security](preuves/TP03/A/code_security.png)



### Étape 5 – Durcissement des workflows GitHub Actions

Les workflows GitHub Actions du projet ont été renforcés afin de limiter les privilèges accordés aux automatisations et de réduire les risques liés à leur exécution.

Les principales modifications sont les suivantes :

- **Permissions minimales :** ajout de `permissions: {}` au niveau global des workflows, puis définition des droits nécessaires directement au niveau de chaque job.
- **Sécurisation du checkout :** ajout de `persist-credentials: false` sur les étapes `actions/checkout` qui n'ont pas besoin de conserver les identifiants Git.
- **Épinglage des actions :** remplacement des références classiques d'`actions/checkout` et d'`actions/setup-python` par leurs SHA de commit complets, avec la version correspondante en commentaire.
- **Prévention des injections :** vérification des commandes `run:` pour éviter d'y intégrer directement des expressions provenant de `github.event` ou des entrées utilisateur. Les valeurs nécessaires sont transmises par des variables d'environnement.

Les permissions ont été adaptées aux besoins de chaque workflow. Par exemple, le workflow CD conserve les droits nécessaires à la publication et à la récupération des images sur GHCR, tandis que Release Please conserve les droits nécessaires à la création et à la mise à jour des Pull Requests.

Ces changements permettent de limiter les privilèges accordés aux workflows et de réduire les risques liés à l'exécution des actions GitHub.

### Étape 6 – Configuration de Dependabot

Le fichier `.github/dependabot.yml` a été créé afin d'automatiser la surveillance des dépendances du projet.

Trois écosystèmes ont été configurés avec une fréquence de vérification hebdomadaire :
- `pip` pour les dépendances Python.
- `github-actions` pour les actions utilisées dans les workflows.
- `docker` pour les images de conteneurs.

Après l'intégration de cette configuration dans la branche principale, Dependabot a effectué ses premières vérifications et a proposé des mises à jour sous forme de Pull Requests.

![Capture d'écran – premières propositions Dependabot](preuves/TP03/A/PR_dependabot.png)


Les Pull Requests ouvertes ont ensuite été consultées. Conformément à la consigne, elles n'ont pas été fusionnées à cette étape.

![Capture d'écran – Pull Requests ouvertes par Dependabot](preuves/TP03/A/PR_ouvertes_dependabot.png)


## B – Automatisation des contrôles de sécurité et analyse des dépendances

**Fichiers concernés :** [Configuration Dependabot](.github/dependabot.yml) · [Workflow Security](.github/workflows/security.yml) · [Dépendances Python](requirements.txt)

J'ai configuré Dependabot pour surveiller chaque semaine les dépendances Python (pip), les GitHub Actions et les images Docker. Après l'intégration de la configuration dans main, Dependabot a lancé automatiquement ses trois vérifications.


![Capture d'écran – PR dependabot](preuves/TP03/A/PR_dependabot.png)


Il a ensuite lancé des PR :

![Capture d'écran – PR ouvertes dependabot](preuves/TP03/A/PR_ouvertes_dependabot.png)


### Exécution des contrôles de sécurité


## Exécution du workflow


Le workflow `Security` a été lancé manuellement sur la branche `main`, à partir du code actuel du dépôt.


| Élément | Valeur |
|---|---|
| Dépôt | `lara139/vincitasks` |
| Branche | `main` |
| Commit | `2afff9a241a10c4fc79e87b13274c96bb9546445` |
| Exécution | [Workflow Security n°30](https://github.com/lara139/vincitasks/actions/runs/50086905173) |
| Résultat global | **Échec** |


L'échec est attendu : plusieurs contrôles sont configurés pour bloquer le workflow en cas de détection de problèmes de sécurité.


### Résultat des jobs


| Job | Résultat |
|---|---|
| Gitleaks | Échec |
| Semgrep | Réussi |
| Bandit | Échec |
| SCA (pip-audit) | Échec |
| Trivy (image Docker) | Échec |
| Génération du SBOM | Réussie |


## B – Automatisation des contrôles de sécurité et analyse des dépendances

### Fichiers concernés

- [Workflow Security](.github/workflows/security.yml)
- [Dépendances Python](requirements.txt)
- [Dockerfile](Dockerfile)
- [Configuration de l'application](app/config.py)
- [Routes de l'application](app/routes.py)
- [Point d'entrée WSGI](wsgi.py)

### Étape 7 – Mise en place du pipeline de sécurité

Un workflow GitHub Actions nommé `Security` a été créé dans `.github/workflows/security.yml` afin d'automatiser les contrôles de sécurité du projet.

Il est déclenché dans quatre situations :
- Lors d'un push sur la branche `main`.
- Lors d'une Pull Request vers `main`.
- Chaque semaine, selon la planification `0 6 * * 1`.
- Manuellement avec `workflow_dispatch`.

Plusieurs outils ont été intégrés pour couvrir différents aspects de la sécurité : la recherche de secrets, l'analyse statique du code Python, l'analyse des dépendances et l'analyse de l'image Docker.

**Organisation des contrôles**

| Job | Outil | Rôle | Bloquant |
|---|---|---|---|
| `secrets` | Gitleaks | Détecter les secrets exposés dans le dépôt et son historique. | Oui |
| `sast` | Semgrep | Analyser le code avec les règles Python et OWASP Top 10. | Non |
| `bandit` | Bandit | Rechercher les problèmes de sécurité dans le code Python. | Oui |
| `sca` | pip-audit et Trivy | Identifier les dépendances vulnérables et analyser le système de fichiers. | Oui |
| `image` | Trivy et CycloneDX | Analyser l'image Docker et générer un SBOM. | Oui |

Semgrep produit un rapport au format SARIF, transmis à GitHub Code Scanning. Les résultats peuvent ainsi être consultés directement dans l'onglet Security du dépôt.

Les contrôles bloquants utilisent les codes de sortie des outils pour faire échouer le workflow lorsqu'une anomalie répond aux critères définis.

### Étape 8 – Rendre les contrôles obligatoires et analyser les résultats

**1. Exécution du workflow Security**

Le workflow `Security` a été lancé manuellement sur la branche `main`, à partir du code du dépôt.

| Élément | Valeur |
|---|---|
| Dépôt | `lara139/vincitasks` |
| Branche | `main` |
| Commit | `2afff9a241a10c4fc79e87b13274c96bb9546445` |
| Exécution | [Workflow Security n°30](https://github.com/lara139/vincitasks/actions/runs/50086905173) |
| Résultat global | Échec |

L'échec est attendu dans le cadre de cette étape : les contrôles sont destinés à identifier les problèmes de sécurité présents dans le projet et à bloquer les vérifications lorsque des anomalies sont détectées.

**Résultat des jobs**

| Job | Résultat |
|---|---|
| Gitleaks | Échec |
| Semgrep | Réussi |
| Bandit | Échec |
| SCA (pip-audit) | Échec |
| Trivy (image Docker) | Échec |
| Génération du SBOM | Réussie |

![Capture d'écran – Échec Security](preuves/TP03/B/echec_security.png)

**2. Gitleaks – Détection de secrets**

Gitleaks a retrouvé un secret de type AWS Access Token dans l'historique Git du projet.

| Règle | Fichier | Ligne | Sévérité |
|---|---|---:|---|
| `aws-access-token` | `app/config.py` | 9 | Non précisée |

La détection correspond au commit `2734fab6928f86f41cb08924ed736eedc3de3401`.

Cette détection concerne une ancienne valeur présente dans l'historique Git. Elle montre l'intérêt de récupérer l'ensemble de l'historique lors de l'analyse, même lorsque les valeurs sensibles ont déjà été retirées des fichiers actuels.

![Capture d'écran – Gitleaks](preuves/TP03/B/gitleaks.png)

**3. Bandit – Analyse statique du code Python**

Bandit a analysé les fichiers Python du projet, notamment les routes de l'application et le point d'entrée WSGI.

Fichiers concernés : [Routes](app/routes.py) · [Point d'entrée WSGI](wsgi.py)

Trois alertes de niveau Medium ont été relevées.

| Règle | Fichier | Ligne | Sévérité |
|---|---|---:|---|
| `B104 – hardcoded_bind_all_interfaces` | `wsgi.py` | 6 | Medium |
| `B608 – hardcoded_sql_expressions` | `app/routes.py` | 72 | Medium |
| `B506 – yaml_load` | `app/routes.py` | 80 | Medium |

Les problèmes identifiés sont les suivants :

- **B104 :** utilisation de `0.0.0.0` pour l'écoute réseau, avec le mode debug activé dans le serveur de développement.
- **B608 :** construction d'une requête SQL par concaténation de chaînes, pouvant permettre une injection SQL.
- **B506 :** utilisation de `yaml.load()` avec `yaml.Loader`, qui peut permettre la désérialisation de données YAML dangereuses.

![Capture d'écran – Bandit](preuves/TP03/B/bandit.png)

**4. Semgrep – Analyse SAST**

Semgrep a effectué une analyse statique du code à l'aide des règles Python et OWASP Top 10.

Les résultats ont notamment fait apparaître des alertes concernant la désérialisation YAML et les injections SQL. D'autres avertissements concernent la configuration du serveur Flask, les références d'actions GitHub et la configuration de Dependabot.

Les résultats sont transmis à GitHub Code Scanning au format SARIF, ce qui permet de consulter les alertes directement dans l'interface du dépôt.

![Capture d'écran – Code Scanning](preuves/TP03/B/code_scanning.png)

**5. SCA – Analyse des dépendances**

L'outil `pip-audit` a analysé les dépendances Python déclarées dans le projet.

L'analyse a identifié 25 vulnérabilités connues dans quatre paquets : Flask, Werkzeug, Jinja2 et Requests. Les résultats indiquent également les versions corrigées disponibles pour les dépendances concernées.

Le job SCA a échoué à cause des vulnérabilités détectées. L'analyse s'est arrêtée à cette étape, avant l'exécution de Trivy sur le système de fichiers.

![Capture d'écran – SCA](preuves/TP03/B/SCA.png)

**6. Trivy – Analyse de l'image Docker et génération du SBOM**

Trivy a été utilisé pour analyser l'image Docker à la recherche de vulnérabilités de sévérité HIGH et CRITICAL, en ignorant celles qui ne disposent pas de correctif.

Le contrôle de l'image a échoué à la suite des détections effectuées.

En parallèle, la génération du SBOM au format CycloneDX a abouti. Cet inventaire permet de conserver une liste des composants présents dans l'image Docker et facilite leur suivi.

![Capture d'écran – Docker et SBOM](preuves/TP03/B/Docker_SBOM.png)

**7. Rendre les contrôles obligatoires**

Les contrôles de sécurité bloquants ont été ajoutés aux vérifications obligatoires de la branche `main`.

Les vérifications concernées sont :
- `Secrets (Gitleaks)`
- `Analyse Python (Bandit)`
- `Analyse des dépendances (SCA)`
- `Analyse image Docker et SBOM`

Une Pull Request ne peut donc pas être intégrée tant que ces vérifications obligatoires ne sont pas validées.

![Capture d'écran – Contrôles obligatoires](preuves/TP03/B/controles_obligatoires.png)


# TP03 – Suite : remédiation, non-régression et conformité

## C – Remédiation, tests de non-régression et conformité PSSI

Cette dernière partie consiste à corriger les vulnérabilités détectées précédemment, à ajouter des tests pour éviter leur réapparition, à mettre à jour les dépendances et à évaluer le niveau de conformité du projet avec les règles de la PSSI.

**Fichiers concernés :** [Routes de l'application](app/routes.py) · [Point d'entrée WSGI](wsgi.py) · [Dépendances Python](requirements.txt) · [Tests de sécurité](tests/test_security.py) · [Configuration Trivy](.trivyignore)



### Étape 9 – Correction des vulnérabilités et tests de non-régression

À la suite des analyses réalisées avec Bandit et Semgrep dans la partie précédente, trois problèmes principaux ont été corrigés dans le code de l'application :

- Une injection SQL possible dans la recherche de tâches.
- Une désérialisation YAML non sécurisée avec `yaml.load()`.
- Une configuration du serveur de développement qui activait le mode debug et écoutait sur toutes les interfaces réseau.

Pour chaque problème, j'ai d'abord ajouté un test de sécurité qui échouait avec l'ancien code. Après la correction, j'ai relancé les tests afin de vérifier que le comportement attendu était bien respecté.

#### 1. Correction de l'injection SQL

**Fichier concerné :** [Routes de l'application](app/routes.py)  
**Test ajouté :** [Tests de sécurité](tests/test_security.py)

La fonction de recherche construisait initialement sa requête SQL en ajoutant directement le contenu fourni par l'utilisateur dans la requête. Cette méthode permettait de modifier la requête SQL en utilisant une entrée spécialement construite.

J'ai ajouté un test qui crée deux tâches, puis effectue une recherche contenant une tentative d'injection SQL. Le test vérifie que cette recherche ne retourne aucune tâche.

**Résultat avant correction :** le test échoue, car l'ancienne requête retourne les deux tâches au lieu d'une liste vide.

![Capture d'écran – erreur injection SQL](preuves/TP03/C/erreur_injection_sql.png)

Pour corriger le problème, j'ai remplacé la concaténation directe de la requête par un paramètre SQL `?`. La valeur recherchée est désormais transmise séparément à la base de données.

Cette méthode permet de traiter le contenu fourni par l'utilisateur comme une simple valeur et non comme une partie de la requête SQL.

**Résultat après correction :** le test passe et la tentative d'injection ne permet plus de récupérer les tâches.

![Capture d'écran – correction injection SQL](preuves/TP03/C/correction_injection_sql.png)

#### 2. Sécurisation de l'import YAML

**Fichier concerné :** [Routes de l'application](app/routes.py)  
**Test ajouté :** [Tests de sécurité](tests/test_security.py)

La fonction d'import utilisait initialement `yaml.load()` avec `yaml.Loader`. Cette méthode pouvait permettre de désérialiser des objets Python et d'exécuter des opérations non souhaitées à partir d'un document YAML malveillant.

J'ai ajouté un test qui envoie un contenu YAML contenant une instruction dangereuse. Le test vérifie que l'application refuse la requête avec le code HTTP `400`.

**Résultat avant correction :** le test échoue avec l'ancienne méthode de chargement YAML.

![Capture d'écran – erreur YAML](preuves/TP03/C/erreur_yaml.png)

J'ai remplacé `yaml.load()` par `yaml.safe_load()`, qui limite le chargement aux types de données simples autorisés. J'ai également ajouté une gestion des erreurs YAML afin que l'application retourne une réponse `400` lorsqu'un document est invalide ou non autorisé.

**Résultat après correction :** le test passe et le contenu YAML dangereux est rejeté.

![Capture d'écran – correction YAML](preuves/TP03/C/correction_yaml.png)

#### 3. Sécurisation du serveur de développement

**Fichier concerné :** [Point d'entrée WSGI](wsgi.py)  
**Test ajouté :** [Tests de sécurité](tests/test_security.py)

La configuration initiale du serveur de développement présentait deux problèmes :

- Le mode debug était activé avec `debug=True`.
- Le serveur écoutait sur `0.0.0.0`, ce qui le rendait accessible depuis toutes les interfaces réseau.

J'ai ajouté un test qui vérifie que ces deux configurations ne sont plus présentes dans le fichier `wsgi.py`.

**Résultat avant correction :** le test échoue avec l'ancienne configuration.

![Capture d'écran – erreur serveur](preuves/TP03/C/erreur_serveur.png)

J'ai ensuite modifié le point d'entrée WSGI pour désactiver le mode debug et limiter le serveur de développement à l'adresse locale `127.0.0.1`.

**Résultat après correction :** le test passe. Le serveur de développement n'active plus le mode debug et n'écoute plus sur toutes les interfaces réseau.

![Capture d'écran – correction serveur](preuves/TP03/C/correction_serveur.png)

#### Bilan des corrections

Les trois vulnérabilités identifiées précédemment ont donc été traitées. Les tests de non-régression permettent de vérifier que les corrections restent effectives et qu'une modification ultérieure ne réintroduit pas ces problèmes.


### Étape 10 – Mise à jour des dépendances

**Fichier concerné :** [Dépendances Python](requirements.txt)

L'analyse réalisée avec `pip-audit` dans la partie précédente avait identifié plusieurs vulnérabilités dans les versions utilisées par le projet.

J'ai mis à jour les dépendances concernées en utilisant des versions corrigées, notamment :

| Dépendance | Ancienne version | Nouvelle version |
|---|---:|---:|
| Flask | 3.0.3 | 3.1.3 |
| Werkzeug | 3.0.3 | 3.1.9 |
| Jinja2 | 3.1.4 | 3.1.6 |
| Requests | 2.31.0 | 2.33.0 |
| pytest | 8.3.3 | 9.0.3 |

J'ai également ajouté `pytest` dans `requirements.txt`. En effet, après la première mise à jour, `pip-audit` signalait encore des vulnérabilités sur cette dépendance, car elle était installée dans l'environnement virtuel mais n'était pas déclarée dans le fichier des dépendances. J'ai donc ajouté sa version corrigée pour que l'audit prenne également en compte cette dépendance.

La mise à jour a été effectuée directement dans `requirements.txt`, puis les dépendances ont été réinstallées à partir de ce fichier.

![Capture d'écran – mise à jour requirements](preuves/TP03/C/maj_requirements.png)

L'objectif de cette étape est de réduire les vulnérabilités connues dans les composants utilisés par l'application et de maintenir les dépendances à jour.

Les tests du projet et l'audit des dépendances sont ensuite relancés pour vérifier que les nouvelles versions restent compatibles avec l'application et qu'aucune vulnérabilité connue ne subsiste.


### Étape 11 – Gestion des exceptions Trivy

**Fichier concerné :** [Configuration Trivy](.trivyignore)

J'ai créé un fichier `.trivyignore` à la racine du projet afin de montrer comment documenter une éventuelle exception lors d'une analyse de vulnérabilités avec Trivy.

L'exemple ajouté est volontairement fictif et commenté. Il présente les informations qui doivent accompagner une exception :

- L'identifiant de la vulnérabilité concernée.
- La justification de l'exception.
- Le nom de la personne ayant approuvé l'exception.
- Une date d'expiration limitée à 30 jours maximum.

![Capture d'écran – fichier trivyignore](preuves/TP03/C/.trivyignore.png)

Cet exemple sert uniquement à illustrer le format attendu. Il ne correspond pas à une dérogation réellement approuvée et ne désactive aucun contrôle Trivy.



### Étape 12 – Matrice de conformité PSSI

Pour terminer, j'ai établi une matrice permettant de comparer les contrôles réellement mis en place dans le projet avec les dix règles de l'annexe A de la PSSI.

Cette matrice indique, pour chaque règle, le contrôle associé, son emplacement dans le pipeline, les preuves disponibles et les éventuelles limites restantes.

| Règle | Contrôle mis en place | Emplacement / preuve | Limites restantes |
|---|---|---|---|
| **R1 – Gestion des secrets** | Gitleaks analyse le dépôt et son historique. Les secrets utilisés par les workflows sont stockés dans les secrets GitHub. | Workflow `security.yml`, job Gitleaks, `app/config.py` et historique Git. | Un ancien secret AWS a été détecté dans l'historique. Sa révocation n'a pas pu être vérifiée. |
| **R2 – Revue des modifications** | Protection de la branche `main`, Pull Requests obligatoires, approbations et règles CODEOWNERS. | Paramètres de protection GitHub, Pull Requests et environnement de production. | La qualité de la revue dépend toujours d'une validation humaine par une personne différente de l'auteur. |
| **R3 – Vulnérabilités en production** | Analyse des dépendances avec `pip-audit` et analyse des images avec Trivy. Mise à jour des dépendances vulnérables. | Workflow `security.yml`, jobs SCA et Trivy, fichier `requirements.txt`. | Les bases de vulnérabilités évoluent régulièrement. Les analyses sont planifiées chaque semaine afin de détecter les nouvelles vulnérabilités. En revanche, la détection ne déclenche pas automatiquement la mise à jour des dépendances : une correction peut nécessiter une intervention.|
| **R4 – Analyse de sécurité automatisée** | Utilisation de Bandit et Semgrep pour analyser le code, complétée par les tests de non-régression. | Workflow `security.yml`, jobs Bandit et Semgrep, fichier `tests/test_security.py`. | Bandit bloque le pipeline en cas de détection, mais Semgrep reste informatif. Le blocage systématique de toutes les alertes de sévérité moyenne ou supérieure n'est donc pas garanti. |
| **R5 – Sécurité des conteneurs** | Dockerfile multi-stage basé sur `python:3.12-slim`, exécution avec un utilisateur non-root et analyse de l'image avec Trivy. | [Dockerfile](Dockerfile), workflow `security.yml` et résultats Trivy. | L'image de base doit être régulièrement mise à jour pour bénéficier des derniers correctifs. |
| **R6 – Inventaire logiciel** | Génération d'un SBOM au format CycloneDX avec Trivy et archivage comme artefact GitHub Actions. | Workflow `security.yml`, job SBOM et artefact généré. | La génération d'un SBOM ne garantit pas l'absence de vulnérabilités. Sa conservation doit être assurée pour chaque version publiée. |
| **R7 – Moindre privilège** | Permissions minimales au niveau des workflows et des jobs, actions épinglées par SHA et utilisation des secrets GitHub Actions. | Fichiers .github/workflows/, configuration permissions: {} et secret RELEASE_PLEASE_TOKEN. | Les permissions sont définies au niveau des workflows et des jobs pour limiter les droits accordés aux pipelines. |
| **R8 – Gestion des exceptions** | Création d'un fichier .trivyignore présentant le format de documentation d'une exception : identifiant, justification, validation et date d'expiration. | Fichier .trivyignore | L'exemple est fictif et sert uniquement à illustrer le format. Aucune dérogation réelle validée par le RSSI n'a été mise en place. |
| **R9 – Tests DAST** | **Non couverte.** Aucun test DAST automatisé n'est actuellement intégré au pipeline. | Aucun job DAST dans .github/workflows/security.yml. | Ajouter un scan OWASP ZAP sur l'application déployée en recette avant d'autoriser sa mise en production. |
| **R10 – Conservation des journaux** | Les exécutions GitHub Actions conservent les journaux des pipelines et les résultats des contrôles sont disponibles sous forme d'artefacts. | Historique GitHub Actions et artefacts des workflows. | La conservation effective des journaux et preuves pendant au moins 90 jours n'est pas démontrée pour l'ensemble des contrôles. Il faudrait définir et vérifier une durée de rétention de 90 jours minimum. |

