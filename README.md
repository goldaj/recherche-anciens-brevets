# RETRO-LAB | Recherche d'anciens brevets et inventions réévaluables

Programme de recherche ouvert le 1er novembre 2026. Identifier des inventions historiques dont les contraintes ont changé, puis chercher à réfuter leur intérêt moderne à service égal. Un brevet ancien ne prouve ni l'abandon, ni la faisabilité, ni la liberté d'exploitation.

## Principe permanent : recherche sans limite de nombre

La recherche est ouverte, itérative et sans plafond numérique : aucun nombre de brevets, familles, candidats ou assemblages n'est un objectif de complétude, un quota ou un critère d'arrêt du programme. Poursuivre la découverte dans tous les domaines civils pertinents jusqu'à identifier des pistes réellement intéressantes, puis continuer à enrichir et à réexaminer le corpus lors des sessions suivantes. Le volume est un indicateur descriptif, non un indicateur de succès. La pertinence, la nouveauté d'opportunité, la qualité des preuves et l'avantage potentiel face aux alternatives modernes déterminent les priorités.

Les chiffres ci-dessous décrivent uniquement l'état du dépôt à la date indiquée ; 30 publications ne constituent ni un objectif à atteindre ni un plafond. La clôture d'une piste non compétitive n'interrompt pas la recherche d'autres pistes.

## État au 29 novembre 2026

- **30 publications de brevet identifiées**, dont 9 hors du corpus initial, et **10 assemblages**. Ce ne sont pas 40 inventions indépendantes.
- **40 fiches de qualification** : comparateur, métrique, critère d'arrêt et preuve suivante. Aucun candidat qualifié pour une fabrication.
- Niveaux documentaires E1/E2 seulement ; les bilans existants sont illustratifs, pas des performances mesurées ou des preuves industrielles.
- Aucun essai matériel ni prototype nouveau. Les expérimentations réelles sont différées jusqu'à la sélection d'une piste suffisamment intéressante et à l'accord du responsable du projet.

| Ressource | Objet |
|---|---|
| [Catalogue](data/candidats.csv) et [notices vérifiées](data/verification_brevets.csv) | Documents historiques, identification et limites |
| [Assemblages](data/combinaisons.csv) et [matrice](docs/MATRICE_ASSEMBLAGES.md) | Dix hypothèses de couplage, antériorités à qualifier |
| [Qualification](data/qualification.csv) | Comparateurs, critères d'arrêt et preuves manquantes |
| [Registre des preuves](data/preuves.csv) | Affirmations, sources, niveau de lecture et limites |
| [Méthode](docs/METHODOLOGIE.md), [sources](docs/SOURCES.md) et [sources des assemblages](docs/SOURCES_ASSEMBLAGES.md) | Règles d'évaluation et bibliographie |
| [CR06](docs/CR_2026-11-29_REVUE_06_ASSAINISSEMENT.md) et [CR07](docs/CR_2026-11-29_REVUE_07_CLOTURE_AUDIT.md) | Assainissement technique et documentaire |
| [Backlog scientifique](docs/PROCHAINES_ETAPES.md) et [journal](docs/CHATGPT_PROJECT_HISTORY.md) | Travaux ouverts, décisions, continuité |

Le registre des preuves et les corrections des CR06/07 prévalent sur les formulations historiques contradictoires. Les anciennes revues restent conservées : [CR01](docs/CR_2026-11-01_REVUE_01.md), [CR02](docs/CR_2026-11-01_REVUE_02.md), [CR03](docs/CR_2026-11-01_REVUE_03.md), [CR04](docs/CR_2026-11-01_REVUE_04_ASSEMBLAGES.md), [CR05](docs/CR_2026-11-01_REVUE_05_FRONTIERES.md).

## Reproductibilité

Python 3.10+ ; aucune dépendance externe. Depuis la racine :

```bash
python -m unittest discover -s tests -v
python tools/check_repository.py
python tools/check_results.py
```

Les trois CSV versionnés sont régénérés dans un dossier temporaire puis comparés par valeur : [Flettner](resultats/sensibilite_rotor.csv), [bilans hybrides](resultats/assemblages_scenarios.csv), [frontières](resultats/frontieres_assemblages.csv). Aucun fichier versionné n'est écrasé par le contrôle. La [CI](.github/workflows/tests.yml) exécute également les interfaces CLI sous Python 3.10 et 3.12.

Études et modèles : [rotor Flettner](etudes/flettner/ETUDE_01.md), [eau atmosphérique et gravité](etudes/eau-atmospherique/ETUDE_02.md), [dessalement par vagues](etudes/dessalement-vagues/ETUDE_03.md), [assemblages](etudes/combinaisons/ETUDE_04_BILANS.md), [protocole C01](docs/PROTOCOLE_C01_AWH_FACTORIEL.md).

## Suite

Mener en parallèle la découverte de nouveaux brevets et assemblages, sans restriction numérique, et l'analyse documentaire contradictoire des pistes déjà identifiées (notamment P25, P29, P30) avec des références/benchmarks réellement comparables. Ces trois pistes ne constituent pas une liste fermée. Les six chantiers sont suivis dans [les issues GitHub](https://github.com/goldaj/recherche-anciens-brevets/issues) : [P20](https://github.com/goldaj/recherche-anciens-brevets/issues/1), [P16](https://github.com/goldaj/recherche-anciens-brevets/issues/2), [P01](https://github.com/goldaj/recherche-anciens-brevets/issues/3), [corpus](https://github.com/goldaj/recherche-anciens-brevets/issues/4), [C01](https://github.com/goldaj/recherche-anciens-brevets/issues/5), [C08](https://github.com/goldaj/recherche-anciens-brevets/issues/6). Aucun travail autonome continu n'est implicite.

La [fiche d'origine](archives/RETRO-LAB_FICHE_ORIGINALE_2026-10-31.md) est conservée à l'identique. Ce dépôt ne fournit ni conseil juridique, ni certification de sécurité, ni autorisation d'exploitation.
