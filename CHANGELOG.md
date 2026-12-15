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
