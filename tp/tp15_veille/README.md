# TP 15 — Outil de veille de la salle informatique

1. Créer les dépôts d'essai : `uv run preparer.py`
2. Simuler : `uv run veille.py --simulation`
3. Lancer : `uv run veille.py --garder 2 --equipements equipements.csv`
4. Tests : `uv run pytest`

Le journal est écrit dans `journaux/veille.log` et à l'écran. Le code de retour vaut 0 si tout s'est bien passé, 1 si le dossier des dépôts est introuvable (`echo %ERRORLEVEL%` sous cmd, `echo $LASTEXITCODE` sous PowerShell, `echo $?` sous Linux).

## Planification

Sous Linux, ligne de `crontab -e`, toutes les deux minutes :

```
*/2 * * * * cd /home/salima/tp15_veille && /home/salima/.local/bin/uv run veille.py --garder 2 >> journaux/cron.log 2>&1
```

Sous Windows (Planificateur de tâches), en ligne de commande :

```
schtasks /Create /SC MINUTE /MO 2 /TN veille_salle /TR "cmd /c cd /d C:\chemin\vers\tp15_veille && uv run veille.py --garder 2"
```

À la fin de la séance : `crontab -r` sous Linux, ou `schtasks /Delete /TN veille_salle /F` sous Windows.

## Question 11 — Peut-on relancer le script sans dégât ? Même nom de fichier ?

Oui. Au second lancement, les fichiers déjà rangés ne sont plus dans `depots` : il ne reste que les fichiers refusés, qui sont de nouveau signalés. La sauvegarde crée une nouvelle archive datée, et la purge garde seulement les plus récentes.

Les noms commencent par le matricule, donc deux étudiants différents ne peuvent pas avoir le même nom de fichier. Si un fichier du même nom est redéposé (le même étudiant renvoie son `tp3`), la destination existe déjà : le script **refuse** de l'écraser, laisse le nouveau fichier dans `depots` et écrit un avertissement. Sans cette vérification, `shutil.move` écraserait l'ancien fichier sous Linux.

## Question 12 — Quelle ligne serait dangereuse avec une option vide ?

La purge : `destination.glob(...)` suivi de `archive.unlink()`. Avec `--sauvegardes ""`, `Path("")` désigne le **dossier courant**, et la purge supprimerait des archives ailleurs que prévu. De même, un classement vide rangerait les fichiers dans le dossier courant.

Protections :
- la fonction `dossier` refuse toute valeur vide dès la lecture des options (`argparse.ArgumentTypeError`, code de retour 2) ;
- la purge ne supprime que les fichiers qui suivent le motif `classement_*.zip`, jamais les autres ;
- `--garder` vaut 3 par défaut.

## Question 13 — Tests de `ranger_depots` avec `tmp_path`

Voir `tests/test_rangement.py` : rangement par matricule avec refus du nom mal formé, simulation qui ne déplace rien, fichier déjà rangé non écrasé, et purge qui garde les archives récentes.
