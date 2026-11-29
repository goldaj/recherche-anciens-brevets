# CR07 — Reprise et clôture documentaire de l'audit (2026-11-29)

## Point de reprise
Branche main au commit `850d1c8` ; les deux workflows précédents ont conclu au succès : [correctifs techniques](https://github.com/goldaj/recherche-anciens-brevets/actions/runs/46295181708) et [registres scientifiques](https://github.com/goldaj/recherche-anciens-brevets/actions/runs/46295735394). Les jobs Python 3.10/3.12 ont exécuté tests, régénération des trois CSV, contrôle des registres et interfaces CLI. Cela ne valide pas les modèles sur le terrain.

## Cinq références en attente retrouvées
| Preuve | Source contrôlée | Niveau / limite |
|---|---|---|
| R27 | [Rizzo, NACA-TN-228 (1925)](https://ntrs.nasa.gov/citations/19930080992) | Notice et résumé : théorie et résultats de soufflerie utilisés pour Buckau ; valeurs à extraire |
| R28 | [Betz, NACA-TM-310 (1925)](https://ntrs.nasa.gov/citations/19930086918) | Notice et résumé : principe de portance/traînée ; polaires non extraites |
| R29 | [NEL/Roxburgh, juin 1979](https://era.ed.ac.uk/handle/1842/37432) | Notice et résumé : étude préliminaire d'un dispositif OWC posé au fond ; rapport et coûts à analyser |
| R30 | [Ren et al., ECM 338, 119933 (2025)](https://doi.org/10.1016/j.enconman.2025.119933) | Résumé éditeur : échangeur air-sol à PCM en cascade, étude numérique ; pas de gain transférable |
| R31 | [Lim et al., JMS 629, 119292 (2021)](https://doi.org/10.1016/j.memsci.2021.119292) | Résumé éditeur et [notice AGRIS](https://agris.fao.org/search/fr/records/65de3aa10f3e94b9e5cc2215) : revue des membranes SWRO ; la plage 55–70 bar précédemment attribuée reste non confirmée |

Les cinq entrées ont été mises à jour dans [preuves.csv](../data/preuves.csv) au niveau résumé. Aucune valeur numérique n'est inventée ni promue par simple identification d'un article. Les 32 entrées ont un niveau de lecture renseigné, pas une validation intégrale de 32 textes.

## Corrections de cohérence
- Le catalogue compte 30 documents, pas 21 : README, méthodologie, règles agents, backlog et historique synchronisés.
- C01 : le stockage PCM et les échangeurs sont décrits dans les revendications 15–16 du brevet P17. Cela ne démontre pas l'antériorité du couplage précis avec caloduc. Correction dans le CSV, la matrice et un addendum du CR04. Le protocole 2 × 2 précède un éventuel contrôle séparé du caloduc.
- C03 : la plage de pression historique n'a pas été confirmée au niveau résumé de la source citée ; correction de l'attribution et addendum CR05. Les scénarios du modèle restent hypothétiques.
- L'échelle E2 est explicitement documentaire. E3/E4/E5 sont bloqués dans le validateur tant qu'un registre probant de données, protocoles et résultats n'est pas ajouté ; test de non-régression.
- Le seuil de 30 publications est atteint, mais le chantier de qualification (classes, familles, déclin, concurrence, classement) reste ouvert. Aucune invention abandonnée n'est présumée.

## Décision et suites
Aucune expérimentation matérielle, aucun achat, aucune fabrication, aucun essai en mer pendant cette phase. Le prochain travail utile est de qualifier P25/P29/P30 sur papier avec des comparateurs contemporains, puis de reprendre les benchmarks des issues ouvertes. Les tests logiciels restent autorisés. Le choix final d'une piste, ses seuils, les données primaires et la revue de sécurité restent à établir.

Le niveau de preuve scientifique n'est pas une conséquence d'une CI verte. Le présent CR documente l'assainissement, pas une validation industrielle.

## Addendum — décision du responsable du 29 novembre 2026
Le chiffre de 30 publications cité dans ce rapport est un constat historique de l'audit, non un objectif validé ni un seuil de complétude. Toute mention d'un objectif numérique antérieur est caduque : la recherche de brevets et d'assemblages se poursuit sans limite de nombre, selon la pertinence des pistes et la qualité des preuves. La clôture de l'audit n'est pas la clôture du programme de recherche. Voir [méthodologie](METHODOLOGIE.md) et [backlog](PROCHAINES_ETAPES.md).
