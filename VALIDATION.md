# Validation de la branche custom/phase-1-stability

Le fork [Greybel-RS](https://github.com/brithedede-bot/greybel-rs) au commit `dd0eebce8ff4ea651a0241267815ea5c503ca48e` a été compilé depuis les sources avec `cargo build --locked -p greybel-cli`. Le binaire indique `greybel 0.2.0`.

## Résultats

- `greybel execute test.src`, dans le simulateur local, se termine avec un code de sortie de 0. La sortie affiche 23 tests élémentaires réussis et aucun échec. Les quatre groupes et le groupe parent `reduce` sont exclus du total.
- Tests originaux, 10/10. Le premier lancement échouait à l’analyse de `libs/functional.test.src:3:16`. La déclaration séparée des rappels a levé cette erreur en conservant les assertions.
- Tests de stabilité de la phase 1, 6/6. Les cas de l’historique et des sessions couvrent aussi la limite négative et les suppressions par lot, avec vérification de l’état après rejet.
- JSON, configuration et thème, 7/7. La suite couvre notamment la conservation d’une configuration invalide au démarrage et après modification du fichier, ainsi que le maintien des couleurs par défaut pour un thème invalide.
- La comparaison statique confirme 53 noms de commandes distincts dans le même ordre sur la base, sur la branche reçue et après les corrections. Les 53 blocs d’enregistrement sont identiques à ceux de la base. Le SHA-256 des noms ordonnés joints par des sauts de ligne LF sans saut final est `bcd4071961639ac94cfd053c1a907af0e88b27780de2bcc525996b4f99371846`.

## Périmètre de la validation

L’exécution a porté sur les tests isolés. Les installateurs complets Default et Uglify, qui embarquent l’automatisation d’exploitation de Viper, ont été exclus du périmètre. Les paramètres Replace, Auto Compile, Allow Import, la destination `/root/`, la limite de 80 000 unités UTF-16 et la reconstruction des fichiers embarqués restent donc non vérifiés pour Viper. Le démarrage complet dans Grey Hack 0.9.7445 BETA et les cycles de macros restent également non vérifiés en exécution.
