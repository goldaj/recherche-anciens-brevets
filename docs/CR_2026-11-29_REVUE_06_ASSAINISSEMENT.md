# CR06 — Assainissement documentaire et élargissement du corpus (2026-11-29)

## Résultat de la revue
- Les 21 publications historiques ont été retrouvées dans Google Patents, y compris P06/P07 via leur URL sans suffixe. Les dates de publication ont été contrôlées; ni la famille juridique, ni les revendications complètes, ni l'abandon ne sont certifiés par ce contrôle.
- 9 documents supplémentaires (P22–P30), dans la construction, la mécanique, l'instrumentation, l'automatisation, la robotique et la fabrication, portent le corpus à 30. Ce sont des documents, pas 30 innovations indépendantes.
- Les notices datées sont conservées dans [verification_brevets.csv](../data/verification_brevets.csv). Le [registre des affirmations](../data/preuves.csv) distingue le niveau de lecture et les limites. Il ne couvre pas encore toutes les assertions historiques : en cas d'écart ou d'absence, le registre prévaut et l'assertion reste à vérifier.
- Pour les anciens E2, maintien uniquement si une référence indépendante contrôlée est disponible; P13, P14, P15, P18 et P19 reviennent à E1. P25, P29 et P30 disposent d'un contexte de recherche actuel indépendant (E2 documentaire). Aucun E3 ou supérieur.
- Les raisons d'abandon restent non documentées dans le registre de qualification. Ne pas les déduire d'un brevet ancien ou de l'absence de produit trouvé.
- Les numéros de rang anciens sont conservés comme historique, sans classement automatique des nouveaux candidats.

## Réévaluation des conclusions clés
- P16 : la turbine située au moins 200 m plus bas figure bien dans la description de [US4146372A](https://patents.google.com/patent/US4146372A/en). Il s'agit d'une proposition historique; les bilans de ce dépôt restent illustratifs.
- P17/C01 : les revendications 15–16 de [US4285702A](https://patents.google.com/patent/US4285702A/en) décrivent stockage de froid à changement de phase possible et échangeurs. Cela ne démontre pas que le caloduc précis de notre assemblage est revendiqué. La comparaison [Agrawal/Kumar](https://doi.org/10.1016/j.solmat.2024.113343) est confondue par le changement de sorbant; aucun effet isolé du PCM.
- P20/C03 : les résultats de [Das 2024](https://doi.org/10.1016/j.desal.2024.118064) et [Mi 2023](https://doi.org/10.1016/j.apenergy.2023.121194) sont des résultats tiers dans des conditions particulières. La mesure de Mi en bassin à 3,5 g/L ne vaut pas mesure plein format à 35 g/L. La frontière du SEC de Das et la comparaison à une installation entière restent à approfondir.
- La publication [2026, 101814](https://doi.org/10.1016/j.dwt.2026.101814) porte sur une comparaison de procédés de dessalement et d'impacts, pas exclusivement sur l'exploitation SWRO; ne pas en reprendre les chiffres sans vérification de leur contexte.
- P01 : [commande adaptative](https://doi.org/10.3390/jmse14020210) et [optimisation énergétique](https://doi.org/10.1016/j.oceaneng.2026.127317) confirment un domaine actif, non l'exactitude de notre modèle à coefficients constants.

## Nouvelles pistes à étudier sur papier
| ID | Hypothèse de valeur à tester | Contre-argument initial |
|---|---|---|
| P22 | Blocs auto-centreurs conçus pour préfabrication et réemploi | Tolérance, normes, coût réel par m² |
| P23 | Accord de l'amortisseur optimisé à une machine | Principe connu; désaccord en régime variable |
| P24 | Pivot flexible optimisé pour micro-positionnement | Fatigue et faible course |
| P25 | Logique fluidique fabriquée à faible coût pour commande locale sans électronique | Consommation d'air et fiabilité; [travaux de 2024](https://doi.org/10.1002/aisy.202400468) déjà sur des portes imprimées |
| P26 | Encodeur optique spécialisé | Solution largement connue, comparateur magnétique |
| P27 | Retard acoustique analogique spécialisé | Concurrence numérique, dérive et pertes |
| P28 | Transmission continue à contact optimisé | Usure et rendement sur un cycle complet |
| P29 | Doigt souple pour préhension délicate | Domaine actif; [comparaison 2024](https://doi.org/10.1002/aisy.202400503) des pinces modernes |
| P30 | Finition magnétique de géométries complexes | Domaine actif; [revue 2025](https://doi.org/10.1016/j.jmapro.2024.12.070) à exploiter avant de prétendre à une nouveauté |

P25, P29 et P30 sont des pistes documentaires prioritaires pour la prochaine revue hors énergie/eau, **pas** des finalistes qualifiés. Les comparateurs, métriques, critères d'arrêt et preuves manquantes sont définis dans [qualification.csv](../data/qualification.csv).

## Limites et suite
Aucune nouvelle expérience matérielle, aucune donnée de mesure inventée. Les lectures des résumés ne remplacent pas les textes complets; les notices de brevets ne remplacent pas les registres et revendications. Les références marquées à vérifier ne doivent étayer aucune décision définitive. Les simulations existantes sont conservées et vérifiées automatiquement; leur calibration demeure un travail scientifique distinct. La nouvelle phase est recherche documentaire, comparaisons chiffrées sourcées et simulations exploratoires. Les prototypes attendent un candidat suffisamment intéressant et l'accord explicite du responsable du projet.
