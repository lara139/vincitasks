# Rapport de TP – CI/CD M1

Nom(s) : SCHWITZGABEL Lara
Dépôt : lara1239\vincitasks

## Jour 1 – Contrôle des changements et premier pipeline

- Lancement en local du projet
L'application VinciTasks a été lancée en local après installation des dépendances. Les tests initiaux ont permis de vérifier son bon fonctionnement avant les modifications.
![alt text](preuves/TP01/A/code_fonctionne_local.png)

- Règles de protection choisies et justification :
Les règles suivantes ont été activées sur la branche principale main :

    - Require a pull request before merging : impose une Pull Request pour éviter les modifications directes non vérifiées.
    - Require approvals : demande une validation par un autre membre avant la fusion.
    - Dismiss stale pull request approvals when new commits are pushed : oblige à faire réexaminer les nouvelles modifications.
    - Require review from Code Owners : permet de solliciter les responsables des fichiers concernés.
    - Require conversation resolution before merging : évite de fusionner avec des discussions de revue non résolues.
    - Restrict deletions : empêche la suppression accidentelle de la branche principale.
    - Block force pushes : protège l'historique Git contre les réécritures forcées.
    - Bypass list vide : empêche de contourner les règles de protection.
![alt text](preuves/TP01/A/regle1.png)

- Preuve du refus de push direct (capture) :
Une tentative de push direct sur la branche main a été réalisée après activation des règles. GitHub a refusé l'opération, confirmant le bon fonctionnement de la protection.
![alt text](preuves/TP01/A/refus_push.png)

- Ajout des tests
Deux tests ont été ajoutés dans tests/test_tasks.py pour vérifier la priorité par défaut (normale) et le refus d'une priorité invalide avec un code HTTP 400.

L'ensemble de la suite de tests a ensuite été exécuté avec succès : 8 tests réussis sur 8.
![alt text](preuves/TP01/A/tests_ajoutes.png)

- Approuver la PR par un autre membre
Une Pull Request a été créée pour proposer les modifications. Un autre membre a été sollicité pour examiner le code, laisser un commentaire et approuver les changements avant leur fusion.
![alt text](preuves/TP01/A/validation_pr_autre.png)

- Durée du pipeline avant / après cache :

Durée du pipeline avant cache : Durée totale du job : 8 secondes Durée de l'installation des dépendances (pip install) : 3 secondes

Le pipeline automatise l'installation des dépendances, la vérification du code avec Ruff et l'exécution des tests avec Pytest.
![alt text](preuves/TP01/B/pipeline_initial.png)

![alt text](preuves/TP01/C/avec_cache1.png)

![alt text](preuves/TP01/C/avec_cache2.png)

- Génération d'une erreur dans le pipeline en modifiant Healthcheck
![alt text](preuves/TP01/B/erreur_pipeline.png)

- Correction de l'erreur générée avec git revert HEAD
![alt text](preuves/TP01/B/revert_HEAD_pipeline.png)

Le test défectueux a été détecté environ 7 secondes après le push. 
Cette durée est importante car elle permet à l'équipe d'identifier rapidement les erreurs introduites dans le code. Plus le retour est rapide, plus les corrections sont simples à effectuer et moins le risque d'intégrer un code défectueux dans la branche principale est élevé.

![alt text](preuves/TP01/B/temps_reperage.png)

- Pipeline obligatoire
![alt text](preuves/TP01/C/mr_grisee.png)

- Badge annulation 
![alt text](preuves/TP01/C/badge.png)

- Difficultés rencontrées :

## Jour 2 – Build, versionnement et déploiement continu

![alt text](preuves/TP02/A/local_user.png)

- Comparaison des tailles des images Docker
Après construction des deux images, j'ai comparé leur occupation sur le disque avec la commande docker images vincitasks.

![alt text](preuves/TP02/A/taille_images.png)

Les deux images Docker occupent respectivement 198 MB pour vincitasks:local et 1,64 GB pour vincitasks:full.
L'image `python:3.12-slim` est donc plus légère et permet de réduire l'espace disque utilisé.

- Versionning 
![alt text](preuves/TP02/A/digest.png)

Un tag est un nom attribué à une image Docker pour identifier une version, par exemple 1.0.0. Un digest est une empreinte SHA256 qui identifie précisément le contenu de l'image et permet de vérifier son intégrité.

- Création des environnements : 
![alt text](preuves/TP02/B/recette.png)
![alt text](preuves/TP02/B/production.png)


- Attendre la validation pour déployer en prod 
![alt text](preuves/TP02/B/validation_prod.png)

![alt text](preuves/TP02/B/deploiement_ok.png)


- Release
Le passage de la version 1.0.0 à la version 1.1.0 correspond à un incrément mineur. En effet, l'ajout du champ « priorité » constitue une nouvelle fonctionnalité qui enrichit l'application existante, sans introduire de rupture de compatibilité avec les fonctionnalités précédentes.

Selon les règles du versionnement sémantique (SemVer), une nouvelle fonctionnalité rétrocompatible justifie l'incrément du numéro de version mineure.

![alt text](preuves/TP02/C/release.png)

## Jour 3 – Sécurité dans le pipeline (secrets, SAST, SCA)

## Jour 4 – DAST, non-régression, performance du pipeline
