# Viper Custom — audit de stabilité, première série

Base : `abd97b2403198541c1cb3198865e4dd495882cce`. Branche expérimentale, sans publication officielle.

## Constats et corrections
- CommandManager : récursion directe et indirecte des alias, profondeur limitée à 32 ; saisies vides et fins CR ignorées ; historique borné à 200 entrées par défaut (propriété historyLimit).
- commands.src : rejet des index négatifs de l'historique avant décalage ; propagation de l'erreur de suppression d'une session.
- SessionManager : rejet des index hors limites ; protection de la session pivot et de la session active ; nettoyage de la chaîne de navigation après suppression.
- Les lignes vides des macros passent par le même gestionnaire de commandes.
- Les 52 déclarations de commandes ont été comparées statiquement avant/après, noms et ordre identiques. Les imports de production n'ont pas changé.

## À traiter ensuite
- Analyseur JSON : entrées malformées, index hors limites et absence de progression ; validation des types de configuration. Ne pas écraser les données invalides.
- Cycles de macros, diagnostics de démarrage, affichage local/distant et validation des paramètres ordinaires.
- Couverture supplémentaire des index d'historique, des sessions et des configurations.
- Audit intégral de tous les modules non réalisé ; les fonctions spécifiques de jeu liées aux actions offensives restent inchangées.

## Validation
Six tests de régression GreyScript ajoutés au point d'entrée test.src. Ils n'ont pas été exécutés dans cet environnement : Cargo et le simulateur ne sont pas disponibles, et l'accès Git direct est bloqué. La comparaison statique du registre ne vaut pas compilation. Voir VALIDATION.md. La documentation locale de référence indique le jeu 0.9.7442 ; validation réelle à faire avec 0.9.7445 BETA.
