# Comparer les trois CSV de référence et les tolérances

Base de comparaison sur `main` au commit `f5f6f1ee535fafbd25eeef9e27385addcf331c99`. Le 26 décembre 2026, capacité `scientific-csv-comparison` vérifiée sur Agent Toolkit 0.11.3 au commit `e5041c177f31f4f46d03eabd664e2c9ba9bf826f`. Contrôle local facultatif avec Git et un clone privé autorisé. Aucun accès privé requis dans la CI publique.

## Reproduire depuis la racine

```powershell
$env:AGENT_TOOLKIT_DIR = 'D:\chemin\agent-toolkit'
python -B -m unittest discover -s tests -v
python -B tools/check_results.py
python -B tools/check_repository.py
python -B tools/check_toolkit.py
```

52 tests historiques, liens et registres cohérents. Les deux comparateurs acceptent les trois CSV reproduits et concordent sur dix cas synthétiques aux limites. Python 3.11.1 et Git. Le profil rejoue uniquement les trois commandes de JOBS avec les paramètres historiques dans un dossier temporaire, puis compare les mêmes sorties. Tolérances relative 1e-10 et absolue 1e-9, chaînes exactes, NaN et infini refusés. Les résultats versionnés et les niveaux de preuve sont inchangés. Aucun essai de terrain, étude nouvelle ou décision sur les six pistes en attente.

## Maintenance

Le profil reste dans ce dépôt. Aucun changement de l’outil générique. Conserver les deux commandes, vérifier le catalogue, les tests et les écarts avant un changement de SHA. Aucune synchronisation automatique. La réversion de la PR retire uniquement le contrôle optionnel et sa documentation.
