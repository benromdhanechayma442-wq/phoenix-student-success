# Phoenix Team — audit de révision (27/11)

## 1. Éléments confirmés par inspection

### Notebook 1 — Données
- La cible est définie par `echec = 1` lorsque `G3 < 10`.
- Le jeu de données portugais est utilisé seul : 649 lignes et 33 colonnes.
- La qualité des données a été vérifiée : aucune valeur manquante et aucun doublon.
- Les 15 cas où `G3 = 0` et `absences = 0` sont conservés.
- Le découpage est stratifié, avec 80 % pour l’entraînement et 20 % pour le test, et `random_state = 42`.
- Le jeu d’entraînement contient 519 observations et le jeu de test 130 observations, dont 20 cas d’échec.
- Le prétraitement est ajusté sur le jeu d’entraînement afin d’éviter les fuites de données.
- Les variables `G1` et `G2` sont comparées, mais exclues du scénario précoce.
- La variable `sex` est exclue.
- Les chiffres et la fusion de 382 observations sont conformes au script de fusion UCI référencé.

### Notebook 2 — Modélisation
- Une baseline Dummy et une règle simple basée sur `failures >= 1` sont comparées aux modèles.
- Les modèles Logistic Regression et Random Forest sont étudiés.
- Une validation croisée stratifiée à 5 folds est utilisée.
- Deux scénarios sont comparés :
  - Scénario A : sans les notes `G1` et `G2`.
  - Scénario B : avec les notes `G1` et `G2`.
- La recherche des hyperparamètres avec `GridSearchCV` est réalisée sur le jeu d’entraînement.
- Le jeu de test reste séparé pour l’évaluation finale.

### Notebook 3 — Évaluation
- Le modèle est choisi à partir du rappel moyen obtenu en validation croisée.
- Les métriques sur le jeu de test, la matrice de confusion et les erreurs sont étudiées.
- Un audit exploratoire par groupe est réalisé.
- Le pipeline final est prévu pour être exporté.

### Application
- Les 29 caractéristiques du scénario A sont présentes dans le formulaire.
- Les variables `G1`, `G2`, `G3` et `sex` ne sont pas demandées à l’utilisateur.
- Les contrôles de saisie et l’avertissement d’utilisation responsable sont présents.
- L’application affiche le résultat de prédiction et un score estimé non calibré.

## 2. Corrections appliquées pendant la révision

1. **Notebook 1 :** le découpage des données a été déplacé avant le graphique de distribution de la cible. Le graphique est désormais calculé sur le jeu d’entraînement. La sortie de la cellule modifiée a été effacée afin de forcer sa réexécution.
2. **Notebooks 2 et 3 :** des fichiers locaux de secours ont été ajoutés si le téléchargement depuis UCI échoue :
   - Notebook 2 : `student-mat.csv`
   - Notebook 3 : `student-por.csv`
3. **Application :** le résultat issu de `predict_proba` est présenté comme un « score estimé (non calibré) », avec une explication indiquant qu’il ne s’agit pas d’une probabilité calibrée.
4. **Documentation :** le README, le journal IA et le guide de déploiement ont été mis à jour pour refléter l’état réel du projet.

## 3. Tests exécutés pendant cette révision

- `py_compile app.py` : **PASS**.
- Smoke test synthétique du Notebook 1 : **PASS** — toutes les cellules de code ont été exécutées.
- Smoke test synthétique du Notebook 2 : **PASS** — baselines, validation croisée, modèles, GridSearch, métriques et matrice de confusion.
- Smoke test synthétique du Notebook 3 : **PASS** — GridSearch, test, erreurs, audit de groupe et export.

**Important :** ces smoke tests utilisent des données synthétiques. Ils vérifient le fonctionnement technique du code, mais ne constituent pas des résultats du projet et ne doivent pas figurer dans la présentation.

## 4. État de l’application

L’application Streamlit a déjà été lancée et testée localement avec un modèle téléchargé. Le formulaire a permis d’obtenir une prédiction de risque d’échec.

Il reste à :
- tester l’application avec le modèle réel réexporté depuis Notebook 3 ;
- vérifier les saisies normales et les valeurs limites ;
- réaliser le déploiement Streamlit Cloud et vérifier l’URL publique.

Le score affiché par l’application est un score estimé non calibré : il ne doit pas être interprété comme une probabilité exacte.

## 5. Points techniques à vérifier

- Le runtime local utilise `scikit-learn 1.8.0`, alors que Notebook 1 affichait précédemment `scikit-learn 1.6.1`.
- La version réellement utilisée dans Colab doit être confirmée avant l’export du modèle.
- La version confirmée doit être cohérente avec celle déclarée dans `requirements.txt`.
- Le modèle final doit être exporté depuis Notebook 3 après l’exécution sur les données UCI réelles.

## 6. Travail restant obligatoire avant le rendu

### Données et modélisation
- [ ] Réexécuter intégralement Notebook 1 sur les données UCI réelles.
- [ ] Vérifier la cellule du graphique modifiée et confirmer que le graphique est calculé sur le train.
- [ ] Exécuter Notebook 2 sur les données UCI réelles et remplacer les placeholders par les résultats obtenus.
- [ ] Exécuter Notebook 3 sur les données UCI réelles et remplacer les placeholders par les résultats obtenus.
- [ ] Confirmer la version de `scikit-learn` utilisée dans Colab.
- [ ] Exporter le pipeline final `model.joblib` depuis Notebook 3.

### Application et déploiement
- [ ] Tester localement l’application avec le modèle réel exporté depuis Notebook 3.
- [ ] Tester des saisies normales et des valeurs limites.
- [ ] Réaliser le déploiement Streamlit Cloud.
- [ ] Vérifier que l’application déployée fonctionne et noter son URL.

### Documentation et présentation
- [ ] Ajouter les liens Colab des Notebooks 2 et 3.
- [ ] Ajouter le lien du dépôt GitHub public et l’URL de l’application déployée.
- [ ] Compléter les rôles et contributions réels des membres de l’équipe.
- [ ] Finaliser le journal IA.
- [ ] Finaliser la critique du notebook Kaggle avec des preuves et des cellules inspectées.
- [ ] Remplacer les placeholders dans les diapositives.
- [ ] Régénérer et vérifier le PDF final.

## 7. Limite de la critique du notebook Kaggle

La critique du notebook Kaggle reste provisoire. La page et son état d’exécution sont visibles, mais le code source des cellules n’a pas été vérifié.

Il ne faut donc pas présenter cette critique comme une inspection complète du code. Elle devra être finalisée après inspection des cellules et ajout de preuves précises.

## 8. Conclusion de l’audit

La structure générale du projet, les principales étapes de traitement et de modélisation, ainsi que plusieurs vérifications techniques ont été confirmées. Les corrections de révision ont été appliquées et les smoke tests synthétiques ont réussi.

Cependant, le projet n’est pas encore prêt pour le rendu final. La validation sur les données UCI réelles, l’export du modèle final, le test de l’application avec ce modèle, le déploiement, ainsi que la finalisation des liens et des documents restent obligatoires.