# Validation avant fusion

1. Utiliser le Greybel-RS corrigé : https://github.com/brithedede-bot/greybel-rs (commit dd0eebce8ff4ea651a0241267815ea5c503ca48e ou version équivalente vérifiée).
2. Compiler test.src et exécuter dans le simulateur ; vérifier les résultats de chacun des six tests (le lanceur existant affiche les échecs, ne pas se fier uniquement au code de sortie).
3. Générer main.src en Default puis Uglify, avec Replace, max 80000 unités UTF-16, Auto Compile et Allow Import activés, destination /root/.
4. Vérifier la syntaxe de chaque installateur, les limites UTF-16, les dépendances et la reconstruction exacte des fichiers embarqués. Comparer les 51 commandes à la version originale.
5. Dans une partie Grey Hack de test, vérifier le démarrage, les commandes ordinaires, la saisie vide, un alias cyclique et la protection des sessions actives. Vérifier l'historique et le retour arrière.
6. Ne fusionner qu'après résultats satisfaisants. Aucun résultat de compilation/simulateur/jeu n'est revendiqué à ce stade.
