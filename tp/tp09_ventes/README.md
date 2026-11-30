# TP 9 — Rapport des ventes

Lancement, depuis le dossier du projet : `uv run ventes`. Les résultats sont écrits dans `sorties/`.

## Question 8 — `chiffre_par_jour.csv` dans un tableur

Oui, les colonnes sont bien séparées, parce que le fichier utilise le point-virgule. Sur une machine réglée en français, le tableur utilise justement le point-virgule comme séparateur de colonnes, car la virgule y sert de séparateur décimal. Avec la virgule comme séparateur, tout serait dans une seule colonne (ou les colonnes seraient mal coupées).

## Question 9 — Lancer le programme depuis le dossier `src`

Le programme affiche « Fichier des ventes introuvable : donnees/ventes.csv » et s'arrête avec le code 1. Les chemins `donnees/ventes.csv` et `sorties` sont **relatifs au dossier courant**. Depuis `src`, Python cherche `src/donnees/ventes.csv`, qui n'existe pas.

## Question 10 — Deux lancements de suite : résultats en double ?

Non. Les fichiers sont ouverts en mode `"w"` (écriture), qui vide le fichier avant d'écrire. Chaque lancement remplace donc le rapport précédent. Avec le mode `"a"` (ajout), les résultats s'ajouteraient à la fin du fichier et seraient en double.
