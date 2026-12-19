# Backlog scientifique — état au 29 novembre 2026

Les CR01–07 et Git conservent les étapes historiques. Les [registres](../data/qualification.csv) sont la référence des fiches de qualification ; ce backlog priorise les travaux ouverts. Les six issues GitHub détaillent les livrables. Aucun essai physique n'est autorisé pendant l'assainissement.

## Chantier permanent — découverte sans limite

- [ ] Poursuivre la recherche de nouveaux brevets, inventions historiques et assemblages dans tous les secteurs civils pertinents ; enrichir le corpus sans limite de nombre.
- [ ] Alterner découverte, tri, qualification, comparaison aux solutions modernes et réexamen des pistes ; documenter les preuves et les résultats négatifs à chaque cycle.
- [ ] Approfondir les pistes réellement intéressantes, sans imposer de quota ou limiter la recherche aux candidats actuels.

Ce chantier reste ouvert : les effectifs du catalogue sont des constats datés et jamais des critères d'achèvement. Une hypothèse réfutée peut être abandonnée sans arrêter le programme.

## Terminé : assainissement (CR06/07)
- [x] Corpus de 30 publications identifiées (21 + 9), 10 assemblages, qualification des 40 cibles.
- [x] Vérification documentaire des notices ; registre des preuves avec limites et niveau de lecture.
- [x] Harmonisation des bilans, contrôles des entrées non finies, régénération et comparaison des trois CSV, tests des registres.
- [x] Identification des cinq références R27–R31 en attente au niveau résumé ; les données et chiffres non extraits restent à vérifier.
- [x] Mise à jour des documents actifs, clarification C01 et correction d'attribution SWRO dans les sources, conservation des CR historiques.

## P1 — Qualification sur papier
- [ ] P25, P29, P30 : choisir une niche civile définie, un comparateur moderne réel et des unités à service égal ; lire les textes accessibles et relever les données indépendantes avec leurs limites. Aucun finaliste ni gain présumé.
- [ ] Issue [#4](https://github.com/goldaj/recherche-anciens-brevets/issues/4) : compléter CPC/IPC, familles et revendications, causes de déclin (ou absence de preuve), citations postérieures, et reclasser sur preuves ; enrichissement et qualification sans objectif numérique, chantier permanent.
- [ ] Rechercher les sources manquantes des CR historiques, notamment les chiffres dont le périmètre, la page ou les unités ne sont pas confirmés ; ne pas réutiliser ces chiffres comme mesures établies.
- [ ] Prioriser après revue contradictoire : avantage minimal à justifier, coût total, contraintes et preuves manquantes. Archiver les scénarios négatifs sans effacer leurs données.

## P2 — Benchmarks et simulations sur données publiées
- [ ] [#1 P20](https://github.com/goldaj/recherche-anciens-brevets/issues/1) / C03 : lire Das 2024 et Mi 2023 ; frontière SEC, salinité, pression absolue/manométrique, données brutes, coûts LCOW et comparateur PV+SWRO. Pas de test en mer.
- [ ] [#2 P16](https://github.com/goldaj/recherche-anciens-brevets/issues/2) / C02 : benchmark AWH avec mêmes conditions climatiques et unités, bilan thermique et auxiliaires, débit et dénivelé ; éviter double comptage. Pas de fabrication.
- [ ] [#3 P01](https://github.com/goldaj/recherche-anciens-brevets/issues/3) : extraire polaires historiques et modernes CL/CD/puissance, Reynolds et géométrie ; rotor arrêté et météo publique, comparer à voile rigide à service égal.
- [ ] [#6 C08](https://github.com/goldaj/recherche-anciens-brevets/issues/6) : températures, flux et coûts publiés, chaleur directe contre cascade ; ne pas comparer sans bilan complet.
- [ ] P07 : archives historiques OWC, hypothèses de coût, LCOE en monnaie constante ; P06 : volant vs LFP/supercondensateurs (durée, sécurité, dégradation) ; P11 : PCM vs alternatives.
- [ ] P03 : chaîne de compression et COP global ; P02 : fatigue et rendement par courant ; P10/P12 : uniquement si niche mesurable.
- [ ] C09 : chaîne complète de désorption et collecte ; C05 : comparer les échangeurs air-sol PCM sur données sourcées.
- [ ] Envisager contrôle bibliographique via API avec cache, limites et provenance, hors CI réseau ; le contrôle hors ligne actuel vérifie structure et concordance, pas l'authenticité distante.

## P3 — Préparation d'essais éventuels, différée
- [ ] [#5 C01](https://github.com/goldaj/recherche-anciens-brevets/issues/5) : protocole factoriel sur deux sorbants, avec/sans PCM ; ne tester le caloduc que séparément si un verrou thermique est établi. Protocole papier existant, seuil minimal et taille d'échantillon restent à fixer.
- [ ] Familles, droits et normes pour les candidats effectivement retenus ; revue professionnelle avant exploitation.
- [ ] **Reporté volontairement** : pilote, mesures physiques, prototypes, tests en mer ou sur banc, achats/instrumentation. Ne démarrer qu'après choix d'une piste suffisamment intéressante par le responsable et revue de sécurité.

## Barrière de décision
Aucun résultat illustratif ne démontre avantage industriel, rentabilité, liberté d'exploitation ou sécurité. Aucun passage E3+ sans données/paramètres, protocole et résultats traçables. Un résultat négatif est un livrable recevable.

## Reprise du 19 décembre — CR08
- [ ] Qualifier les trois pistes froid entraîné par chaleur du [CR08](CR_2026-12-19_REVUE_08_FROID_PASSIF.md), vérifier familles et comparateurs avant entrée canonique. Poursuivre les autres secteurs et P25/P29/P30 ; aucune priorité exclusive.

## CR09 — diversification
- [ ] Qualifier les axes du [CR09](CR_2026-12-19_REVUE_09_DIVERSIFICATION.md) : stockage latent (P11), pivots flexibles (P24), froid évaporatif ; vérifier familles et données indépendantes. Aucun quota.

## CR10 — priorité domestique
- [ ] Qualifier [CR10](CR_2026-12-19_REVUE_10_FAISABILITE_DOMESTIQUE.md) : irrigation passive et amortissement liquide. Prioriser les essais domestiques sûrs et économiques sans exclure les autres pistes. Aucun achat ni essai physique avant accord.

## Seuils budgétaires validés le 19 décembre
0–200 € : priorité domestique ; >200–1 000 € : dossier convaincant et accord ; >1 000 € : démonstration théorique documentée préalable, puis accord. Préserver la recherche ouverte et les exigences de sûreté. Remplace les seuils indicatifs du CR10.

## CR11 — radiatif et acoustique
- [ ] Qualifier les pistes du [CR11](CR_2026-12-19_REVUE_11_RADIATIF_ACOUSTIQUE.md), vérifier les données indépendantes et les antériorités ; prioriser les essais sûrs sous 200 € sans achat implicite.

## CR12 — filtration et fixation
- [ ] Qualifier les deux axes et reprendre la recherche de diode thermique selon le [CR12](CR_2026-12-19_REVUE_12_FILTRATION_ADHERENCE.md).

## CR13 — mécatronique
- [ ] Qualifier [CR13](CR_2026-12-19_REVUE_13_MECATRONIQUE.md) : affichage mécanique, mémoire/logique élastique, transmission. Prioriser temporairement les domaines hors eau, thermique et écologie.

## CR14
- [ ] Qualifier [CR14](CR_2026-12-19_REVUE_14_OPTIQUE_TACTILE_AUXETIQUE.md). Conserver la mémoire mécanique en favorite et tenir le [registre des idées](REGISTRE_IDEES_CONVERSATION.md).

## Rapprochements et favoris
- [ ] Étudier ultérieurement affichage multivue/holographie pour le modèle 3D de Jade, sans modifier Jade.
- [ ] Conserver le relief programmable et son association avec la mémoire mécanique bistable.
- [ ] À chaque cycle, rechercher des assemblages pertinents avec le corpus existant et documenter antériorités, interfaces, hypothèses, coûts et limites.

## CR15
- [ ] Qualifier les pistes et quatre assemblages du [CR15](CR_2026-12-19_REVUE_15_MUSIQUE_ROBOTIQUE_OPTique.md). Vérifier antériorités et comparateurs avant essais.
