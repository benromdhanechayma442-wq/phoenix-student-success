# Journal IA — Phoenix Team

**Machine Learning — L3 GLSI — IIT Sfax — 2026–2027**

## 1. Identification

| Champ | Information |
|---|---|
| Groupe | G3 |
| Nom de l'équipe | Phoenix Team |
| Sujet | 2 — Réussite des étudiants |
| Membres | Chayma Ben Romdhane, Rania Ben Jmeaa, Khalil Affes, Adem Chikhrouhou et Majd Triki |
| Outils IA utilisés | Claude Opus 5.5 (Claude Code, extension VS Code) ; ChatGPT ; Claude (claude.ai) |
| Notebook Colab 1 | https://colab.research.google.com/drive/1BivBqOHsnk2MfX-w9ESQUrUbBWnV5ugz?authuser=1 |
| Notebook Colab 2 | https://colab.research.google.com/drive/1DCySsJVpzNAUegqZ_bUqCeWc_zCvgfXE?authuser=1 |
| Notebook Colab 3 | https://colab.research.google.com/drive/199ahP1vHn1yGhww6H54VaveT9M9PDW0V?authuser=1#scrollTo=XdelZVCV_ubJ |

## 2. Journal d'utilisation de l'IA

Les membres de Phoenix Team ont travaillé collectivement sur les différentes étapes du projet : préparation des données, modélisation, évaluation, application et vérification des livrables.

Les lignes ci-dessous décrivent les utilisations de l'IA et les vérifications réalisées par l'équipe. Elles ne constituent pas une répartition individuelle des tâches.

| N° | Date | Membre(s) | Jalon | Outil | Prompt (résumé) | Ce qui a été gardé | Vérification | Erreur détectée / correction |
|---|---|---|---|---|---|---|---|---|
| 1 | 25/11 | Phoenix Team — travail collectif | J1 — Données | Claude Opus 5.5 | À partir des consignes du projet et de la fiche du sujet 2, réaliser le J1 et préparer le notebook Colab 1. | Structure du notebook : chargement UCI, contrôle de qualité, cible `echec`, découpage stratifié, graphiques, pipeline `ColumnTransformer`, `log1p` sur `absences`, préprocesseurs avec et sans `G1/G2`. | Les chiffres des cellules de texte ont été comparés aux sorties du code et les contrôles `assert` ont été réalisés, selon les éléments consignés dans le notebook. | Deux commentaires incorrects par rapport aux sorties ont été détectés et corrigés : voir E1 et E2. |
| 2 | 25/11 | Phoenix Team — travail collectif | J1 — Données | Claude Opus 5.5 | Vérifier les affirmations concernant les 382 élèves communs aux deux fichiers et les élèves ayant `G3 = 0` sans absence. | Décision de garder le fichier portugais seul ; conservation des élèves ayant `G3 = 0` comme cas d'échec. | Les vérifications consignées indiquent une jointure sur 13 variables d'identité donnant 382 lignes et 15 élèves avec `G3 == 0`, tous avec `absences = 0`. | Aucune erreur signalée pour ces affirmations dans le journal initial. |
| 3 | 25/11 | Phoenix Team — travail collectif | Cadrage / J1 | Claude Opus 5.5 | Rédiger les sections 1 et 2 du README et le journal IA à partir des modèles fournis. | Plan du cadrage : métrique de rappel sur la classe échec, justification par le coût des erreurs, référence `failures >= 1` et tableau de préparation. | Les chiffres ont été comparés aux sorties du notebook ; le contenu a été relu par l'équipe et comparé au cours. | Aucune erreur signalée. |
| 4 | 27/11 | Phoenix Team — travail collectif | J2/J3 — Préparation | ChatGPT (GPT-6) | À partir des consignes du projet et du notebook J1, préparer les notebooks de modélisation et d'évaluation ainsi que l'application. | Code utilisé comme base de travail ; organisation des étapes de modélisation, d'évaluation et de préparation de l'application. | Syntaxe vérifiée et tests synthétiques effectués ; exécution sur les données UCI réelles à confirmer pour chaque notebook. | Erreur de séquencement dans J2 : `cv` et `scoring` étaient définis après leur premier usage. Ils ont été déplacés avant les cellules de baseline : voir E3. |
| 5 | 27/11 | Phoenix Team — travail collectif | Revue J1/J2/J3 | ChatGPT (GPT-6) | Revoir le travail réalisé, vérifier sa cohérence et corriger les problèmes détectés. | Correction du split et du graphique dans J1 ; ajout de fichiers CSV locaux de secours dans J2/J3 ; indication que le score de l'application n'est pas calibré. | Syntaxe vérifiée et tests synthétiques des trois notebooks effectués ; exécution sur les données UCI réelles à confirmer. | Écart de protocole dans J1 : le graphique de la cible était placé avant le split. Il a été déplacé après le split pour être calculé sur le train : voir E4. |

## 3. Erreurs de l'IA détectées

### E1 — Corrélation de `failures` avec G3 sous-estimée

- **Ligne du journal :** 1
- **Proposition incorrecte :** « Hors G1/G2, aucune variable n'est fortement corrélée à G3 (`|r| < 0,4`). »
- **Pourquoi c'est faux :** le commentaire a été écrit avant la lecture du résultat. `failures` présente une corrélation d'environ `−0,42` avec G3.
- **Détection :** relecture du texte en face de la sortie de la cellule de corrélation, avec `corr["G3"]` triée.
- **Correction :** « Hors G1/G2, seule `failures` dépasse `|r| = 0,4` (`r ≈ −0,42`) ; les autres variables citées ont des corrélations plus faibles. »
- **Effet :** le commentaire correspond aux sorties consignées : `failures` −0,42, `studytime` 0,26, `Medu`/`Fedu` 0,23. `failures` devient la base de référence à comparer au J2.

### E2 — Taux d'échec arrondi de façon trompeuse

- **Ligne du journal :** 1
- **Proposition incorrecte :** « Environ 50 % et plus dès un échec passé. »
- **Pourquoi c'est faux :** le taux pour un échec passé est de 45 %. Les groupes 2 et 3 ne comptent que 14 élèves chacun ; leur faible effectif doit être indiqué.
- **Détection :** comparaison avec la sortie de `taux_echec("failures")`.
- **Correction :** présenter les taux et les effectifs correspondants.
- **Valeurs consignées :** 0 → 9 % (`n = 435`), 1 → 45 % (`n = 56`), 2 → 57 % (`n = 14`), 3 → 64 % (`n = 14`).

### E3 — Variables de validation croisée utilisées avant leur définition

- **Jalon :** J2 — Notebook 2
- **Problème :** la cellule de baseline utilisait `cv` et `scoring` avant leur définition.
- **Conséquence :** l'exécution de haut en bas provoquait une `NameError`.
- **Détection :** vérification de l'ordre d'exécution et test dans un environnement synthétique.
- **Correction :** définition de `StratifiedKFold` et du dictionnaire `scoring` dans la cellule des paramètres, avant les baselines.
- **Vérification :** syntaxe et test synthétique signalés comme réussis ; exécution sur le dataset UCI réel à confirmer.

### E4 — Graphique de la cible calculé avant le split

- **Jalon :** J1 — Notebook 1
- **Problème :** le split train/test était placé après le graphique de distribution de `G3` et de la cible, alors que le texte indiquait que le test restait « jamais vu ».
- **Correction :** déplacement du split avant le graphique ; les barres et la distribution de `G3` sont calculées sur `train`. Les effectifs globaux de la cible restent affichés comme résumé descriptif du dataset.
- **Vérification :** syntaxe et test synthétique signalés comme réussis. La sortie de la cellule modifiée a été effacée ; réexécuter Notebook 1 sur les données UCI pour produire la sortie finale.

## 4. Sources externes

| N° | Source | Type | Contenu repris | Utilisation |
|---|---|---|---|---|
| S1 | https://archive.ics.uci.edu/dataset/320/student+performance | Documentation UCI | Description des variables et liste des variables d'identité du script `student-merge.R`. | Notebook 1, sections 1 et 1.1. |
| S2 | P. Cortez, A. Silva (2008), *Using Data Mining to Predict Secondary School Student Performance* | Article scientifique | Seuil de réussite `G3 >= 10` et constat que `G1/G2` dominent la prédiction. | Notebook 1, section 3 ; README, section 1. |
| S3 | https://scikit-learn.org/stable/modules/compose.html | Documentation | `Pipeline` et `ColumnTransformer`. | Notebook 1, section 6. |

## 5. Critique d'un notebook public

**Notebook consulté :** [Student Performance — Samanyu K. (Kaggle)](https://www.kaggle.com/code/samanyuk/student-performance)

Les informations visibles lors de la consultation indiquaient que le notebook était public, utilisait un dataset Kaggle et affichait une exécution réussie. Le code n'a pas pu être consulté dans une vue lisible. Nous ne prétendons donc pas avoir vérifié ses cellules ni ses métriques.

Pour notre objectif de repérage en début d'année, les points suivants restent à vérifier dans les cellules :

- si la cible est définie explicitement par `G3 < 10` ;
- si `G1` et `G2` sont exclues du modèle principal ;
- si le découpage train/test précède toute préparation apprise ;
- si le rappel de la classe échec est évalué, plutôt que l'accuracy seule.

Si le notebook public prédit `G3` à partir des notes intermédiaires, il répond à un objectif de prédiction tardive et n'est pas directement comparable à notre objectif de repérage précoce.

**Statut : critique provisoire.** Avant le rendu, ajouter une capture ou le numéro d'une cellule qui prouve une limite réellement observée. Ne pas présenter une limite comme vérifiée sans preuve.

### Différences avec notre approche

Notre projet utilise le fichier portugais seul (649 lignes), une cible échec, un split stratifié 80/20 avec `random_state = 42`, un pipeline de prétraitement ajusté dans les folds, une comparaison avec et sans `G1/G2`, ainsi qu'une évaluation centrée sur le rappel de la classe échec.

## 6. Bilan de l'équipe et répartition des responsabilités

Le projet Phoenix Team a été réalisé par cinq membres :

- **Chayma Ben Romdhane**
- **Rania Ben Jmeaa**
- **Khalil Affes**
- **Adem Chikhrouhou**
- **Majd Triki**

Les membres ont participé aux différentes étapes du projet : préparation des données, modélisation, évaluation, développement de l'application, documentation et préparation du rendu.

### Responsabilité spécifique de Majd Triki

Majd Triki est chargé de la validation fonctionnelle et du contrôle qualité de l'application Streamlit.

Ses tâches sont les suivantes :

1. Vérifier que le fichier `model.joblib` est correctement chargé par l'application.
2. Tester l'application avec plusieurs profils d'élèves.
3. Vérifier l'affichage des prédictions et des scores estimés.
4. Tester la gestion des valeurs incorrectes ou hors limites.
5. Vérifier l'installation des bibliothèques indiquées dans `requirements.txt`.
6. Identifier les éventuels problèmes d'affichage ou d'exécution.
7. Documenter les tests effectués et les corrections nécessaires.

Les résultats de ces vérifications doivent être ajoutés au dossier de documentation après leur réalisation.

### Travail collectif

Les autres étapes ont été réalisées de manière collective par les membres de l'équipe. Elles comprennent :

- la préparation et le contrôle des données ;
- l'analyse exploratoire ;
- la construction des pipelines de prétraitement ;
- la comparaison des modèles ;
- l'évaluation des performances ;
- la préparation de l'application ;
- la rédaction et la vérification de la documentation.

La répartition présentée doit être confirmée par les membres et correspondre aux contributions réellement effectuées.

## 7. Vérifications avant le dépôt

- [ ] Chaque membre a vérifié et validé les informations qui le concernent dans le journal IA.
- [x] Au moins une erreur de l'IA est décrite en détail.
- [x] Les sources externes utilisées sont listées.
- [ ] La critique du notebook public est validée avec une preuve précise.
- [x] Aucune donnée personnelle n'a été envoyée à un assistant.
- [ ] Chaque membre peut expliquer les lignes de code reprises d'une IA.
- [x] Les lignes d'exemple du modèle sont supprimées.
- [ ] Les notebooks sont réexécutés sur les données UCI réelles après les corrections.
- [ ] L'application est testée avec le modèle final exporté depuis le Notebook 3.
- [ ] Les tests fonctionnels confiés à Majd sont réalisés et documentés.
- [ ] Les liens GitHub et Streamlit sont ajoutés lorsqu'ils sont disponibles.
- [ ] Les informations d'équipe et le bilan sont confirmés par les cinq membres.

## 8. Conclusion

L'utilisation de l'IA a servi d'appui à la préparation, à la vérification et à la correction de plusieurs éléments du projet Phoenix Team.

Les propositions générées ont été confrontées aux sorties du code et certaines erreurs ont été détectées puis corrigées.

Les tests synthétiques ont permis de vérifier le fonctionnement technique de certaines parties du projet. Ils ne remplacent toutefois pas l'exécution sur les données UCI réelles.

Avant le dépôt final, l'équipe doit terminer cette validation, réaliser les tests fonctionnels de l'application et finaliser la critique du notebook public avec une preuve vérifiable.