# Phoenix Team — Sujet 2 : Réussite des étudiants

## 1. Présentation du projet

Ce projet porte sur le repérage précoce du risque d’échec scolaire à partir des caractéristiques des élèves disponibles au début de l’année.

L’objectif est de construire un modèle de classification qui estime si un élève risque d’échouer, afin d’aider à identifier les profils nécessitant une attention particulière.

Cette prédiction constitue une aide à la réflexion et ne remplace pas l’évaluation humaine.

- **Équipe :** Phoenix Team
- **Groupe :** G3
- **Sujet :** 2 — Réussite des étudiants
- **Formation :** L3 GLSI, IIT Sfax
- **Année universitaire :** 2026–2027

## 2. Contenu de la livraison

L’organisation du projet est la suivante :

```text
phoenix-student-success/
│
├── README.md
│
├── notebooks/
│   ├── 01_donnees.ipynb
│   ├── 02_modeles.ipynb
│   └── 03_evaluation.ipynb
│
├── app/
│   ├── app.py
│   ├── model.joblib
│   └── requirements.txt
│
├── presentation/
│   └── presentation.pdf
│
└── docs/
    ├── JOURNAL_IA.md
    └── AUDIT.md
```

Description des fichiers :

- `notebooks/01_donnees.ipynb` : exploration, analyse et préparation des données.
- `notebooks/02_modeles.ipynb` : entraînement et comparaison des modèles de classification.
- `notebooks/03_evaluation.ipynb` : évaluation du modèle retenu et export du pipeline.
- `app/app.py` : application interactive développée avec Streamlit.
- `app/model.joblib` : modèle exporté utilisé par l’application.
- `app/requirements.txt` : dépendances Python nécessaires.
- `presentation/` : présentation du projet.
- `docs/` : journal d’utilisation de l’IA et documents d’audit.

## 3. Données et définition de la cible

Le projet utilise le jeu de données **Student Performance** de l’UCI, dans sa version portugaise.

La cible est définie à partir de la note finale `G3` :

- **Échec :** `G3 < 10`
- **Réussite :** `G3 >= 10`

L’objectif étant le repérage en début d’année, les notes intermédiaires `G1` et `G2` sont exclues du modèle principal.

Cette décision permet d'étudier le risque d'échec sans utiliser les notes obtenues pendant les périodes intermédiaires de l'année.

**Source des données :**

https://archive.ics.uci.edu/dataset/320/student+performance

## 4. Modèle retenu et résultats

Le modèle retenu est une **régression logistique (Logistic Regression)**.

Les paramètres retenus sont :

- `C = 0.1`
- `class_weight = balanced`

Les résultats enregistrés dans le Notebook 3 sont les suivants :

| Métrique | Résultat |
|---|---:|
| Recall échec en validation croisée | `0.613 ± 0.145` |
| Recall échec sur le test | `0.55` |
| Précision échec sur le test | `0.379` |
| F1-score échec | `0.449` |
| Accuracy | `0.792` |
| ROC-AUC | `0.776` |

### Matrice de confusion

La matrice de confusion est présentée sous la forme `[[TN, FP], [FN, TP]]` :

```text
[[92, 18],
 [ 9, 11]]
```

Interprétation :

- `TN = 92` : élèves en situation de réussite correctement identifiés.
- `FP = 18` : élèves en situation de réussite classés à tort comme étant en échec.
- `FN = 9` : élèves en situation d’échec non détectés.
- `TP = 11` : élèves en situation d’échec correctement détectés.

Le modèle a donc détecté **11 des 20 élèves en situation d’échec** dans l’échantillon de test.

Ces résultats correspondent aux valeurs enregistrées dans le Notebook 3. Ils ne sont pas présentés comme une nouvelle exécution réalisée lors de la rédaction de ce README.

## 5. Lancer l’application

### 5.1. Prérequis

Pour exécuter l'application, il faut disposer de :

- Python installé sur la machine.
- Les fichiers `app.py`, `model.joblib` et `requirements.txt` dans le dossier `app/`.

### 5.2. Installation des dépendances

Ouvrir un terminal dans le dossier `app/` et exécuter :

```bash
py -m pip install -r requirements.txt
```

### 5.3. Démarrage de l'application

Toujours depuis le dossier `app/`, exécuter :

```bash
py -m streamlit run app.py
```

Ouvrir ensuite l'adresse locale affichée dans le terminal, généralement :

```text
http://localhost:8501
```

### 5.4. Fonctionnalités

L'application permet :

- de saisir les caractéristiques d'un élève ;
- de vérifier les informations saisies ;
- d'envoyer le profil au modèle de classification ;
- d'obtenir la classe prédite ;
- d'afficher un score estimé associé à la prédiction.

### 5.5. Vérification de l'application

Un test local du prototype a affiché une prédiction après la saisie d'un profil.

Pour ce profil de démonstration, le risque d'échec affiché était de `55.5 %`.

Ce score provient de `predict_proba` et **n'a pas été calibré**. Il ne doit donc pas être interprété comme une probabilité exacte.

Le résultat devra être vérifié de nouveau avec le modèle final exporté depuis le Notebook 3.

### 5.6. Tests fonctionnels et contrôle qualité

La validation fonctionnelle de l'application est confiée à Majd Triki.

Les vérifications à réaliser sont les suivantes :

| Test | Vérification attendue | Statut |
|---|---|---|
| Chargement du modèle | Le fichier `model.joblib` se charge correctement. | À vérifier |
| Profil standard | L'application affiche une prédiction. | À vérifier |
| Profil à risque élevé | L'application affiche une prédiction cohérente avec les données saisies. | À vérifier |
| Valeurs limites | Les valeurs incorrectes ou hors limites sont prises en charge. | À vérifier |
| Dépendances | Les bibliothèques de `requirements.txt` s'installent correctement. | À vérifier |
| Affichage | Les résultats et messages sont affichés sans erreur. | À vérifier |

Les statuts doivent être actualisés après la réalisation effective des tests.

## 6. Limites du projet

Le modèle présente plusieurs limites :

- Le modèle fournit une estimation statistique et non un diagnostic.
- Le rappel de la classe échec sur le test est de `0.55` : certains élèves en situation d'échec ne sont donc pas détectés.
- La précision de la classe échec est de `0.379` : certaines prédictions d'échec sont incorrectes.
- Les performances obtenues sur ce jeu de données ne sont pas garanties sur d'autres établissements ou populations.
- Le score affiché par l'application n'est pas calibré.
- Les résultats doivent être interprétés avec prudence et ne doivent pas être utilisés seuls pour prendre une décision concernant un élève.

## 7. Liens du projet

- **Notebook 1 — Données :** [à compléter avec le lien Colab]
- **Notebook 2 — Modèles :** [à compléter avec le lien Colab]
- **Notebook 3 — Évaluation :** [à compléter avec le lien Colab]
- **Dépôt GitHub :** [à compléter après création du dépôt]
- **Application déployée :** [à compléter si disponible]

## 8. Équipe et responsabilités

Le projet Phoenix Team a été réalisé par cinq membres :

1. **Chayma Ben Romdhane**
2. **Rania Ben Jmeaa**
3. **Khalil Affes**
4. **Adem Chikhrouhou**
5. **Majd Triki**

### Responsabilité spécifique de Majd Triki

Majd Triki prend en charge la validation fonctionnelle et le contrôle qualité de l'application.

Ses tâches comprennent :

- vérifier le chargement du modèle exporté ;
- tester l'application avec différents profils d'élèves ;
- vérifier la gestion des valeurs incorrectes ou hors limites ;
- contrôler l'installation des dépendances Python ;
- vérifier l'affichage des prédictions et des messages ;
- documenter les résultats des tests et les éventuels problèmes détectés.

Les autres membres participent collectivement à la préparation des données, à la modélisation, à l'évaluation, au développement de l'application, à la documentation et à la préparation de la présentation.

La répartition des responsabilités doit correspondre aux contributions réellement effectuées par chaque membre.

## 9. Exécution des notebooks

Les notebooks doivent être exécutés dans l'ordre suivant, de haut en bas :

1. `01_donnees.ipynb`
2. `02_modeles.ipynb`
3. `03_evaluation.ipynb`

Il est important de respecter cet ordre afin de garantir la cohérence entre la préparation des données, l'entraînement des modèles et l'évaluation finale.

Les résultats finaux doivent être vérifiés à partir des sorties produites sur les données UCI réelles.

Les tests synthétiques servent uniquement à vérifier le fonctionnement technique du code et ne doivent pas être présentés comme des résultats de l'étude.

## 10. Conclusion

Ce projet a permis de mettre en œuvre une démarche de Machine Learning appliquée au repérage précoce du risque d'échec scolaire.

Il comprend l'analyse des données, la préparation des variables, la comparaison de modèles de classification, l'évaluation des performances et le développement d'une application interactive.

La solution proposée constitue un outil d'aide à l'identification des profils nécessitant une attention particulière. Elle doit toutefois être utilisée avec prudence, en tenant compte des limites du modèle et de l'importance de l'évaluation humaine.