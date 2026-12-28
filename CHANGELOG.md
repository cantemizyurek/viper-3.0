# Journal des modifications

## Phase 1 — expérimental
- Protection contre les cycles d'alias et les commandes vides.
- Limitation de l'historique et rejet des index négatifs.
- Protection des sessions actives et nettoyage de l'historique de navigation.
- Six tests de régression ajoutés. Leur première exécution est documentée dans VALIDATION.md.
- Aucun changement des fonctionnalités offensives, des crédits ou de la licence MIT.

## Suite de l’audit de stabilité

- Correction du décompte du registre. Les 53 noms originaux sont présents dans le même ordre.
- Analyse JSON stricte avec diagnostic de position et limite de profondeur.
- Préservation de la configuration invalide et diagnostics de configuration et de thème au démarrage.
- Protection de l’historique contre l’élagage d’une liste vide.
- Validation préalable des suppressions de sessions par lot.
- Remplacement des rappels anonymes en argument dans les tests originaux par des références, avec les mêmes assertions.
- Sept cas de test sur le JSON, la configuration et le thème. Les résultats d’exécution figurent dans [VALIDATION.md](VALIDATION.md).

## Phase 1 — cycles de macros et validation des installateurs

- Rejet des cycles directs et indirects de macros, y compris par alias et dans `init`. Les commandes ajoutées par une expansion cyclique sont retirées de la file.
- Quatre cas de non-régression avec des macros inoffensives et un cas supplémentaire de protection de la configuration en cas d’erreur de lecture ou d’écriture.
- Ajout d’un projet inoffensif généré par le script de test des installateurs Default et Uglify. Il vérifie la limite UTF-16 et l’identité des fichiers reconstruits.

## 3.1.7-custom.1 — préparation de la fusion

- Numéro de version distinct dans le bandeau de démarrage pour différencier le fork de la version originale.
- Documentation des neuf essais manuels réussis dans Grey Hack, rapportés par le joueur le 15 décembre 2026.
- Validation manuelle des macros, de la configuration et du thème encore à effectuer ; aucune revendication de validation exhaustive.

## 3.1.7-custom.2-dev — phase 2, lot 1

- Répétition directe des espaces et des séparateurs des tableaux, et suppression d'une lecture redondante de longueur de cellule.
- Trois tests de formatage et un benchmark synthétique autonome ajoutés ; exécution et gains non vérifiés.
- Documentation des mesures attendues dans PERFORMANCE.md.

## 3.1.7-custom.2-dev — phase 2, lot 2

- Calcul commun de l’espacement des titres et des séparateurs, accès simplifié aux cellules et répétition directe des espaces après contrôle de la largeur.
- Réutilisation des trois fonctions de couleur pendant un affichage de l’historique. Un changement de thème est pris en compte à l’affichage suivant.
- 33 tests réussis dans Greybel-RS, dont deux nouveaux tests de rendu. Conservation du registre des 53 commandes, de la licence MIT et des crédits.
- Sur 15 essais simulés, la médiane de dix historiques synthétiques passe de 98,818 à 89,771 ms depuis le lot 1. Création et bandeau mesurés à 0,082 ms en médiane, sans gain établi au démarrage. [Résultats et limites](PERFORMANCE.md).

## 3.1.7-custom.2 — préparation de la fusion

- Dix essais manuels de présentation et de démarrage déclarés réussis dans Grey Hack le 15 décembre 2026 (voir VALIDATION.md).
- Retrait du suffixe de développement dans le bandeau. Aucun changement fonctionnel supplémentaire.
- Les mesures de performance restent celles des charges synthétiques du simulateur ; aucun gain en jeu ni en octets de mémoire n'est revendiqué.

## 3.1.7-custom.3-dev — phase 3, personnalisation du terminal

- Trois [préférences facultatives](INTERFACE.md) règlent l’espacement des tableaux, l’aide en fiches et l’invite sur une ligne.
- La présentation d’origine reste celle par défaut. Une option invalide déclenche un diagnostic avant toute application du bloc `ui`.
- 38 tests réussis dans le simulateur, dont cinq nouveaux cas d’interface. Validation en jeu à effectuer.

## Phase 3 — lot 2, langue de présentation expérimentale

- Préférence facultative `ui.language` : `en` (par défaut) ou `fr`.
- Libellés génériques traduits sans changer les clés internes ni les commandes ; alignement recalculé sur le libellé affiché.
- Deux nouveaux cas de test ajoutés, non exécutés dans cet environnement.

## Phase 3 — thèmes et validation de la langue

- Choix facultatif de Classic, Dark, Cyber ou High Contrast avec `ui.preset`. Les couleurs personnelles restent enregistrées.
- En-têtes français supplémentaires, ponctuation de l’aide détaillée et message français pour les tableaux vides. Anglais conservé par défaut.
- Les deux tests de langue du lot 2 et les quatre nouveaux cas réussissent avec Greybel-RS, soit 44/44. [Contraste et limites de validation](VALIDATION.md).
