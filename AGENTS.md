# AGENTS — protocole de collaboration / continuité

## Avant une modification
1. Lire `README.md`, `docs/METHODOLOGIE.md`, `docs/CHATGPT_PROJECT_HISTORY.md`, les registres `data/`, le dernier CR et `docs/PROCHAINES_ETAPES.md`.
2. Inspecter les [issues ouvertes](https://github.com/goldaj/recherche-anciens-brevets/issues), les autres branches et les contributions concurrentes avant toute fusion. Travailler sur les hypothèses et critères d'acceptation déjà définis.
3. Préserver les documents sources, hypothèses négatives et versions antérieures. Pas de suppression silencieuse des résultats contradictoires.

## Preuves et attribution
- Un identifiant de brevet + lien vérifié prouve l'existence du **document**, non la performance, l'abandon, la priorité d'invention ni l'absence de droits actuels.
- Vérifier date de priorité/dépôt/publication, le périmètre exact des revendications, les familles INPADOC, les registres nationaux et les publications postérieures. Les champs de Google Patents sont indicatifs.
- Au minimum : problème, hypothèse falsifiable, application, méthode, unités, paramètres sourcés ou explicitement fictifs, baseline, critères d'arrêt, sensibilité, degré de confiance, prochaine preuve.
- Documenter aussi les **non-résultats**. Ne jamais transformer des paramètres illustratifs en observations.
- Ne pas proclamer de « brevet libre » sans analyse pays par pays et sans avis professionnel adapté.

## Modèle et tests
- Faire tourner `python3 -m unittest discover -s tests -v` puis `python tools/check_results.py` et `python tools/check_repository.py` après modification. La CI teste Python 3.10 et 3.12 ; vérifier le statut réel du commit.
- Mettre les résultats dérivés dans `resultats/`. CSV reproductible, pas seulement captures d'écran.
- Si aucune exécution réelle n'a eu lieu, l'écrire explicitement. Tests unitaires ≠ validation avec données de terrain.
- Ne pas introduire de dépendances ou outils lourds avant justification.

## Journal de continuité
Après chaque recherche, créer un CR daté distinguant **faits vérifiés / hypothèses / calculs / conclusions provisoires / objections / suite** ; mettre à jour `docs/CHATGPT_PROJECT_HISTORY.md` (texte exact uniquement quand réellement disponible ; sinon résumé non verbatim) et `docs/PROCHAINES_ETAPES.md`. Maintenir les liens relatifs et le catalogue.

## Sécurité
Dépôt public : pas d'identifiants, secrets, informations privées ou documents sous licence non redistribuable. Les brevets donnent des descriptions techniques, pas une validation de sûreté. Pour tout appareil sous pression, cryogénique, électromagnétique ou à haute vitesse de rotation, commencer par une étude papier et une revue des dangers, non par une fabrication improvisée.

## Croisement de brevets (phase du 2026-11-01)
Lire `docs/MATRICE_ASSEMBLAGES.md`, `docs/SOURCES_ASSEMBLAGES.md` et le CR04 avant d'ajouter des idées. Chercher dans les **revendications historiques** et essais modernes l'antériorité de chaque couplage. Chiffrer chaque interface (température, pression, débit, rendement) et ne pas valider une combinaison grâce aux performances d'une seule étape.

## Sensibilité et préenregistrement (CR05)
Consulter `docs/CR_2026-11-01_REVUE_05_FRONTIERES.md` et `docs/PROTOCOLE_C01_AWH_FACTORIEL.md`. Une publication avec plusieurs facteurs modifiés simultanément **ne prouve pas l'effet causal d'un seul facteur**. Conserver les modèles élémentaires indépendants des données d'essai, qui restent à obtenir.

## Décision 2026-11-29
Le corpus contient 30 publications et 10 assemblages, sans candidat validé pour prototype. Consulter le CR06/07 et les registres avant les anciens rapports. Mettre à jour ces registres à chaque preuve ; distinguer notice, résumé, texte intégral et extraction de chiffres. Le schéma actuel n'autorise aucun E3+ sans ajout explicite d'une chaîne de preuve adaptée. Le responsable a différé tous les essais matériels jusqu'à sélection d'une piste convaincante ; pas de fabrication, de pilote ou d'achat expérimental. Poursuivre les recherches documentaires, données publiées et tests logiciels, non les expériences réelles.

## Règle permanente prioritaire : recherche ouverte (décision du 29 novembre 2026)
La recherche est ouverte, itérative et sans plafond numérique : aucun nombre de brevets, familles, candidats ou assemblages n'est un objectif de complétude, un quota ou un critère d'arrêt du programme. Poursuivre la découverte dans tous les domaines civils pertinents jusqu'à identifier des pistes réellement intéressantes, puis continuer à enrichir et à réexaminer le corpus lors des sessions suivantes. Le volume est un indicateur descriptif, non un indicateur de succès. La pertinence, la nouveauté d'opportunité, la qualité des preuves et l'avantage potentiel face aux alternatives modernes déterminent les priorités.
- À chaque reprise de recherche, poursuivre aussi la découverte de nouveaux documents, familles, domaines et combinaisons potentiellement utiles ; ne pas se limiter aux candidats déjà classés.
- Enrichir les registres au fil de l'eau, dédupliquer et justifier chaque entrée ; conserver les hypothèses réfutées et les recherches négatives.
- Les limites de temps ou de ressources d'une session sont des points de reprise documentés, pas une clôture scientifique. Aucun processus permanent en arrière-plan n'est implicite.
- La règle de report des essais physiques reste en vigueur. Cette décision annule tout ancien objectif numérique de taille du corpus.


## Socle commun des agents

Lorsque le référentiel privé du propriétaire est accessible via un accès autorisé ou une installation locale, charger ses instructions et les skills pertinents à une révision approuvée. Les règles locales, autorisations, branches et validations restent prioritaires. Signaler les accès manquants et ne pas publier de contenu privé. Cette intégration ne constitue pas une autorisation de déploiement, d'opération financière ou d'expérimentation.


## GOLD-R&D — cadre scientifique commun

Appliquer le référentiel scientifique privé du propriétaire via accès autorisé, en complément de docs/METHODOLOGIE.md et des registres existants. Skills prioritaires : literature-review, research-protocol, scientific-validation, statistical-analysis, benchmarking, data-provenance-audit et independent-replication. Préserver les niveaux locaux E1/E2 et la chaîne de preuve exigée pour E3+ ; aucune équivalence automatique avec les niveaux N/R du référentiel commun. Comparer à service égal, documenter antériorités, unités, incertitudes, critères de falsification et résultats négatifs. Le volume du corpus ne constitue ni quota ni critère d'arrêt du programme. Préserver le report des essais physiques, achats et fabrications ; cette intégration n'autorise aucune nouvelle recherche ou expérience. Ne pas publier de contenu privé du référentiel.

## Décision propriétaire du 19 décembre 2026 — budgets expérimentaux
Prioriser les pistes testables à domicile de 0 à 200 € inclus ; au-delà de 200 € et jusqu'à 1 000 € inclus, présenter un dossier convaincant au propriétaire avant achat ; au-delà de 1 000 €, exiger en plus une démonstration théorique de fonctionnement documentée avant tout achat. Budgets totaux estimés, instruments et consommables compris. Ces seuils ne sont ni des quotas ni une autorisation de dépense ou d'essai ; la revue de sûreté et l'accord explicite restent requis. Ne pas exclure les pistes coûteuses. Cette décision remplace les catégories budgétaires indicatives du CR10.

## Registre des idées
Maintenir docs/REGISTRE_IDEES_CONVERSATION.md pour les idées présentées au propriétaire, y compris pistes non qualifiées et préférences. Mémoire informatique mécanique favorite à conserver ; aucun essai implicite.

## Décision propriétaire — rapprochements interdisciplinaires (19 décembre 2026)
À chaque cycle de recherche, examiner les rapprochements pertinents entre nouvelles pistes et idées déjà recensées, y compris les assemblages entre domaines et applications à d'autres projets. Proposer et documenter les combinaisons dès que possible : références des composants, fonction de chaque élément, interfaces, hypothèse falsifiable, comparateur, budget, risques, antériorités et prochaine preuve. Ne pas forcer de combinaison artificielle ; consigner les incompatibilités et résultats négatifs. Ne jamais présenter une combinaison comme nouvelle ou validée sans preuve. Aucun lancement, achat ou modification d'un autre projet implicite.

Lors des échanges, consigner aussi les préférences et appréciations du propriétaire dans le registre des idées, distinctement des preuves et sans publier de détails personnels inutiles. Une préférence ne vaut ni validation scientifique ni autorisation de prototypage.

## Contrôle facultatif · Comparer les trois CSV de référence et les tolérances

Lire [le journal](docs/CHATGPT_PROJECT_HISTORY.md) et [le guide de reproduction](PROJECT_TOOLKIT.md). Conserver le témoin local autonome et vérifier la parité avant de modifier la révision du toolkit.
