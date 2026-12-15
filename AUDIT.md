# Viper Custom — audit de stabilité

La phase 1 a été revue sur `custom/phase-1-stability` à partir de `05fba0553faacc7a29a0cabe622a7fb452ca6152`. La comparaison utilise la base `abd97b2403198541c1cb3198865e4dd495882cce`.

## Correctifs et constats

- **Tests originaux.** Greybel-RS rejetait les rappels anonymes déclarés directement dans les arguments. Les rappels sont désormais déclarés dans des variables et transmis par référence. Les assertions sont conservées.

- **Registre des commandes.** La base et la branche déclarent chacune 53 noms distincts, dans le même ordre. Le décompte de 52 indiqué dans le premier audit était erroné.
- **Alias et saisie.** Le parcours des alias détecte la récursion directe et indirecte et borne les expansions à 32. Les saisies vides sont ignorées. La protection des alias s’applique à une seule chaîne d’expansion.
- **Historique.** La commande d’historique rejette un index négatif avant le décalage. Le gestionnaire conserve les entrées récentes et arrête l’élagage dès que la liste est vide, même si sa limite a été réglée à une valeur négative.
- **Sessions.** La suppression unitaire et par lot contrôle les bornes et nettoie la chaîne de navigation. Le lot est validé avant toute suppression pour éviter une modification partielle en présence de la session pivot ou active. Les index fractionnaires et les quantités non entières ou inférieures à un sont rejetés.
- **JSON.** L’ancien analyseur pouvait accéder à la fin de chaîne au-delà de ses bornes et rester bloqué sur une valeur de liste qui n’avançait pas. Il signale maintenant les erreurs avec leur position sans inclure le contenu du fichier. Il vérifie les séparateurs, la fin de l’entrée, les nombres, les chaînes et la profondeur d’imbrication. Les échappements Unicode par substituts sont rejetés avec un diagnostic, car `char` dans le moteur GreyScript utilisé ne les représente pas.
- **Configuration et démarrage.** La configuration exige un objet JSON et une lecture valide avant l’écriture. Une configuration illisible ou invalide reste préservée. Le thème exige un objet dont les valeurs sont des chaînes et conserve ses couleurs par défaut en cas d’erreur. Le démarrage affiche un diagnostic pour la configuration ou le thème.
- **Macros.** Le gestionnaire suit les macros actives sur chaque chemin d’expansion, y compris au travers d’un alias. Une macro déjà active est rejetée avec le chemin du cycle. L’expansion annule les commandes qu’elle a ajoutées à la file et conserve celles qui s’y trouvaient déjà. Le démarrage affiche le diagnostic si `init` rencontre un cycle. Le même enfant peut être appelé plusieurs fois sur des chemins distincts.

Les résultats d’exécution et les vérifications hors périmètre figurent dans [VALIDATION.md](VALIDATION.md).
