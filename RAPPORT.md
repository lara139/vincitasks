# Rapport de TP – CI/CD M1

Nom(s) : SCHWITZGABEL Lara
Dépôt : lara139\vincitasks

## Jour 1 – Contrôle des changements et premier pipeline

- Lancement en local du projet
L'application VinciTasks a été lancée en local après installation des dépendances. Les tests initiaux ont permis de vérifier son bon fonctionnement avant les modifications.

Les 6 tests initiaux passent avec succès en 0,19 seconde et Ruff ne détecte aucune erreur.

![alt text](preuves/TP01/A/code_fonctionne_local.png)

- Mise en place de CODEOWNERS et du modèle de Pull Request

Deux fichiers ont été ajoutés dans le dossier .github du dépôt.

Le fichier CODEOWNERS permet d'associer certains fichiers ou dossiers à des responsables afin de faciliter leur relecture.

![alt text](preuves/TP01/A/CODEOWNERS.png)


Le fichier pull_request_template.md permet de proposer automatiquement une structure lors de la création d'une Pull Request. Il aide à présenter les modifications et les vérifications effectuées.

![alt text](preuves/TP01/A/modele_PR.png)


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

![alt text](preuves/TP01/A/regle1.png)
![alt text](preuves/TP01/A/regle2.png)
![alt text](preuves/TP01/A/regle3.png)


- Preuve du refus de push direct :

Une tentative de push direct sur la branche main a été réalisée après l'activation des règles de protection. GitHub a refusé l'opération avec l'erreur GH013, indiquant que les modifications doivent obligatoirement passer par une Pull Request. Cela confirme que la protection de la branche fonctionne.

![alt text](preuves/TP01/A/refus_push.png)


- Ajout des tests

Deux tests ont été ajoutés dans tests/test_tasks.py pour vérifier la priorité par défaut (normale) et le refus d'une priorité invalide avec un code HTTP 400.

L'ensemble de la suite de tests a ensuite été exécuté avec succès : 8 tests réussis sur 8.

![alt text](preuves/TP01/A/tests_ajoutes.png)


- Création et fusion de la Pull Request

Une Pull Request a été créée depuis la branche feat/priorite-taches pour proposer les modifications dans la branche main.

Les commits respectent la convention Conventional Commits :
    - feat: ajout du champ priorite
    - test: ajout des tests de priorite

La Pull Request a ensuite été validée pour être fusionnée dans main par un autre membre du dépôt.

![alt text](preuves/TP01/A/commits.png)


- Approbation de la PR par un autre membre

Un autre membre, YSO-DEV, a examiné les modifications, laissé un commentaire et approuvé la Pull Request avant sa fusion.

![alt text](preuves/TP01/A/validation_pr_autre.png)


- Durée du pipeline avant :

Le pipeline CI a été exécuté avec succès. La durée totale du job était de 8 secondes, dont 3 secondes consacrées à l'installation des dépendances avec pip install.

Le pipeline automatise l'installation des dépendances, la vérification du code avec Ruff et l'exécution des tests avec Pytest.
![alt text](preuves/TP01/B/pipeline_initial.png)


- Génération d'une erreur dans le pipeline en modifiant le test test_health :

Pour vérifier le fonctionnement de la CI, le test test_health a été volontairement modifié afin de provoquer une erreur.

Le pipeline a détecté l'échec du test et s'est terminé en erreur. Cela permet de vérifier que les problèmes sont signalés automatiquement lors d'une modification du code.
![alt text](preuves/TP01/B/erreur_pipeline.png)


- Correction de l'erreur avec git revert HEAD

Après avoir constaté l'échec du pipeline, la modification qui avait provoqué l'erreur a été annulée avec la commande git revert HEAD.

Une nouvelle exécution du pipeline a ensuite confirmé que les tests fonctionnaient à nouveau correctement.
![alt text](preuves/TP01/B/revert_HEAD_pipeline.png)


Le test défectueux a été détecté environ 7 secondes après le lancement du pipeline.

Ce délai correspond au temps d'exécution de la vérification automatique, sans compter le temps d'attente avant le lancement du pipeline, qui dépendait de la validation par un autre membre de l'équipe.

Cette durée est importante car elle permet à l'équipe d'identifier rapidement les erreurs introduites dans le code. Plus le retour est rapide, plus les corrections peuvent être effectuées tôt et moins le risque d'intégrer du code défectueux dans la branche principale est élevé.

![alt text](preuves/TP01/B/temps_reperage.png)


- Comparaison des durées d'installation avec et sans cache

Avant la mise en place du cache, l'installation des dépendances avec pip install durait environ 12 secondes.

![alt text](preuves/TP01/C/sans_cache.png)

Après l'ajout du cache, les durées observées étaient les suivantes :
    - Deuxième exécution : 13 secondes.
    - Troisième exécution : 14 secondes.

Les résultats ne montrent pas de réduction du temps d'installation. Le projet ayant peu de dépendances, le temps nécessaire à leur installation est déjà relativement court. Ici, le cache n'apporte pas de gain visible.

![alt text](preuves/TP01/C/avec_cache1.png)

![alt text](preuves/TP01/C/avec_cache2.png)


- Pipeline obligatoire :

Lorsqu'un test est défectueux, le pipeline échoue et GitHub grise le bouton de fusion de la Pull Request. Il n'est donc pas possible de fusionner les modifications tant que les vérifications obligatoires ne sont pas validées.

![alt text](preuves/TP01/C/mr_grisee.png)


- Badge CI :

Un badge a été ajouté au README.md pour afficher directement l'état du pipeline CI. Il permet de voir rapidement si les dernières vérifications du projet ont réussi.

![alt text](preuves/TP01/C/badge.png)


- Difficultés rencontrées :
J'ai rencontré quelques difficultés lors de la configuration du pipeline et des règles de protection de main. Il a fallu faire plusieurs ajustements pour que les vérifications fonctionnent correctement.



## Jour 2 – Build, versionnement et déploiement continu

- Test de l'image en local 

L'image Docker a été construite et lancée en local. J'ai vérifié que l'application fonctionnait correctement et que le conteneur utilisait un utilisateur non-root (UID 10001).

![alt text](preuves/TP02/A/local_user.png)


- Comparaison des tailles des images Docker
Après la construction des deux images, j'ai comparé leur taille avec la commande docker images vincitasks.

![alt text](preuves/TP02/A/taille_images.png)

L'image vincitasks:local occupe 198 MB, contre 1,64 GB pour vincitasks:full.
L'image `python:3.12-slim` est donc plus légère et permet de réduire l'espace disque utilisé.


- Mise en place du déploiement 

Le workflow CD a été configuré pour automatiser la construction et le déploiement de l'image Docker sur les différents environnements.

Les deux environnements ont d'abord été créés avec des paramètres adaptés à chacun. 

![alt text](preuves/TP02/B/recette.png)

![alt text](preuves/TP02/B/production.png)


- Déploiement en environnement de recette puis validation avant le déploiement en production :

L'application est d'abord déployée sur l'environnement de recette. Cela permet de vérifier son bon fonctionnement avant de passer en production.
Le passage en production nécessite une validation manuelle par un autre membre de l'équipe.

![alt text](preuves/TP02/B/validation_prod.png)


- Déploiement en production : 

Une fois la validation effectuée, le workflow pousuit le déploiement sur l'environnement de production. 

![alt text](preuves/TP02/B/deploiement_ok.png)


- Publication de la release

La version 1.1.0 a été publiée sur GitHub sous forme de release. Elle permet de retrouver la version du projet et les notes associées.

![alt text](preuves/TP02/C/release.png)

- Lancement du rollback

Un retour à une version précédente a été lancé manuellement depuis GitHub Actions. J'ai renseigné la version 1.0.0 afin de restaurer cette version sur l'environnement de production.

![alt text](preuves/TP02/C/début.png)


- Exécution du rollback

Le workflow a récupéré l'image 1.0.0 depuis GitHub Container Registry, puis l'a déployée sur l'environnement de production.

Un smoke test a ensuite été exécuté pour vérifier que l'application répondait avec la version attendue.

Le workflow s'est terminé avec succès. Le job de rollback a duré 11 secondes, pour une durée totale d'exécution d'environ 30 secondes.

![alt text](preuves/TP02/C/rollback.png)


Bonus :
Remplacer le tag manuel par release-please (calcul automatique de la version à partir des commits
conventionnels).
à ompleter

## Jour 3 – Sécurité dans le pipeline (secrets, SAST, SCA)

### Détections Gitleaks

| Fichier et ligne   | Règle Gitleaks    | Nature           | Justification                                      |
|--------------------|-------------------|------------------|----------------------------------------------------|
| `app/config.py:10` | `generic-api-key` | Secret exposé   | Clé d'accès détectée dans le code et l'historique Git. |

### Détections Bandit – Alertes B105

| Fichier et ligne   | Règle | Nature         | Justification                           |
|--------------------|-------|----------------|-----------------------------------------|
| `app/config.py:8`  | B105  | Secret exposé | Clé secrète Flask codée en dur.         |
| `app/config.py:10` | B105  | Secret exposé | Clé d'accès au stockage codée en dur.   |

### Comparaison des deux outils

Les deux outils détectent un secret associé à `STORAGE_SECRET_ACCESS_KEY` dans `app/config.py`, à la ligne 10.

Cependant, Gitleaks analyse les fichiers ainsi que l'historique Git pour rechercher les secrets exposés, tandis que Bandit analyse statiquement le code Python et repère notamment les chaînes ressemblant à des mots de passe grâce à la règle B105.

Les résultats ne sont donc pas identiques : Gitleaks a détecté une seule valeur, tandis que Bandit a également identifié la clé `SECRET_KEY` à la ligne 8. Les deux outils sont complémentaires.


### Étape 2 – Procédure de remédiation des secrets exposés

Si un secret réel est découvert dans le code ou dans l'historique Git, l'équipe applique la procédure suivante.

#### 1. Révoquer immédiatement le secret

La première action consiste à révoquer ou désactiver le secret compromis auprès du service concerné (clé API, accès au stockage, mot de passe, etc.).

Un nouveau secret est ensuite généré. Il ne doit pas être ajouté directement dans le code source.

Cette action est prioritaire, car supprimer le secret du fichier ne suffit pas : il peut toujours être récupéré depuis l'historique Git.

#### 2. Prévenir les personnes concernées

L'incident doit être signalé rapidement :
- Au responsable technique ou administrateur du projet.
- Au RSSI ou au responsable de la sécurité.
- À l'équipe DevOps ou aux personnes responsables de l'infrastructure.

Ils doivent être informés de la nature du secret exposé, de son emplacement et de la période pendant laquelle il a pu être accessible.

#### 3. Vérifier l'absence d'utilisation frauduleuse

L'équipe examine les journaux d'activité du service concerné afin de rechercher :
- Des connexions inhabituelles ou provenant d'adresses IP inconnues.
- Des utilisations à des horaires inhabituels.
- Des requêtes ou opérations non autorisées.
- Une augmentation anormale de la consommation ou des coûts.

Les journaux GitHub et les journaux d'accès au service sont également examinés pour déterminer si le secret a pu être consulté ou utilisé.

Les éléments suspects sont conservés comme preuves et font l'objet d'une investigation.

#### 4. Corriger le code et sécuriser le secret

Les valeurs sensibles sont supprimées du code source et remplacées par des variables d'environnement.

Le nouveau secret est stocké dans un gestionnaire de secrets, par exemple les secrets d'un environnement GitHub Actions.

L'application et le pipeline sont ensuite mis à jour pour utiliser ce nouveau secret sans l'exposer dans le dépôt.

#### 5. Faut-il réécrire l'historique Git ?

La réécriture de l'historique Git peut être envisagée pour supprimer les anciennes versions contenant le secret, notamment à l'aide de `git filter-repo`.

**Avantages :**
- Évite que le secret reste visible dans les anciens commits du dépôt.
- Réduit le risque de récupération accidentelle depuis l'historique GitHub.

**Risques :**
- Modifie les identifiants des commits concernés.
- Peut perturber le travail des collaborateurs et nécessiter une synchronisation de leurs dépôts.
- Nécessite généralement un push forcé et une coordination avec l'équipe.

**Limites :**
- Ne révoque pas le secret.
- Ne supprime pas nécessairement les copies présentes dans les clones, forks, caches ou autres sauvegardes.
- Ne garantit pas que personne n'a déjà récupéré le secret.

La réécriture de l'historique est donc une mesure complémentaire. Elle ne remplace jamais la révocation du secret.

#### Conclusion

L'ordre de priorité est le suivant : révoquer le secret, prévenir les responsables, rechercher une éventuelle utilisation frauduleuse, remplacer le secret dans le code et les outils de déploiement, puis envisager le nettoyage de l'historique Git.

**Vérification après externalisation des secrets**

Après remplacement des valeurs codées en dur dans `app/config.py` par des variables d'environnement, une nouvelle analyse Bandit a été effectuée.

Les deux alertes B105 précédemment détectées ont disparu. Le nombre total d'anomalies est passé de 5 à 3.

Les trois alertes restantes (B104, B608 et B506) concernent d'autres problèmes de sécurité, indépendants de l'externalisation des secrets.


- verif des tests 
![alt text](preuves/TP03/A/tests_ok.png)
![alt text](preuves/TP03/A/correction_cle.png)

**Résultat du premier scan Gitleaks**

Le premier lancement du workflow échoue alors que les secrets ont été retirés du fichier `app/config.py`.

![alt text](preuves/TP03/A/echec_job.png)

Cela s'explique par leur présence dans les anciens commits Git. Grâce à `fetch-depth: 0`, Gitleaks analyse l'ensemble de l'historique du dépôt et retrouve les anciennes valeurs.

L'empreinte du secret révoqué est donc ajoutée dans `.gitleaksignore`, avec un commentaire indiquant sa date de révocation, afin d'éviter de signaler à nouveau cette détection connue.

![alt text](preuves/TP03/A/gitleaksignore.png)


![alt text](preuves/TP03/A/commit_refuse.png)

![alt text](preuves/TP03/A/code_security.png)


### Étape 5 – Durcissement des workflows GitHub Actions

J'ai renforcé la sécurité des cinq workflows GitHub Actions du projet : CI, CD, rollback, Release Please et Gitleaks.

Les modifications réalisées sont les suivantes :

- **Permissions minimales :** ajout de `permissions: {}` au niveau global de chaque workflow, puis définition des droits nécessaires directement au niveau de chaque job.
- **Sécurisation du checkout :** ajout de `persist-credentials: false` sur les étapes `actions/checkout` qui n'ont pas besoin de conserver les identifiants Git.
- **Épinglage des actions :** remplacement des références classiques d'`actions/checkout` et d'`actions/setup-python` par leurs SHA de commit complets, avec la version correspondante en commentaire.
- **Prévention des injections :** vérification des commandes `run:` pour éviter d'y intégrer directement des expressions provenant de `github.event` ou des entrées utilisateur. Les valeurs nécessaires sont désormais transmises par des variables d'environnement.

Les permissions ont été adaptées aux besoins de chaque workflow. Par exemple, le workflow CD conserve les droits nécessaires à la publication et à la récupération des images sur GHCR, tandis que Release Please conserve les droits nécessaires à la création et à la mise à jour des Pull Requests.

Ces changements permettent de limiter les privilèges accordés aux workflows et de réduire les risques liés à l'exécution des actions GitHub.


J'ai configuré Dependabot pour surveiller chaque semaine les dépendances Python (pip), les GitHub Actions et les images Docker. Après l'intégration de la configuration dans main, Dependabot a lancé automatiquement ses trois vérifications.

![alt text](preuves/TP03/A/PR_dependabot.png)

Il a ensuite lancé des PR :
![alt text](preuves/TP03/A/PR_ouvertes_dependabot.png)


## Jour 4 – DAST, non-régression, performance du pipeline
