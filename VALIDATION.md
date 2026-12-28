# Validation de Viper Custom Edition

## Phase 1 — custom/phase-1-stability

Les tests utilisent [Greybel-RS](https://github.com/brithedede-bot/greybel-rs) au commit `dd0eebce8ff4ea651a0241267815ea5c503ca48e`, compilé avec `cargo build --locked -p greybel-cli`. Le binaire indique `greybel 0.2.0`.

## Viper

`greybel execute test.src` a réussi dans le simulateur local avec un code de sortie de 0 et **28 tests élémentaires réussis**. Le décompte exclut les groupes et le parent `reduce`.

| Suite | Résultat |
| --- | ---: |
| Tests originaux | 10/10 |
| Stabilité de la phase 1 | 6/6 |
| Cas existants de JSON, configuration et thème | 7/7 |
| Protection de la configuration après erreur d’E/S | 1/1 |
| Macros inoffensives | 4/4 |

Les quatre cas de macros couvrent la récursion directe, la récursion indirecte via un alias, les appels répétés sans cycle et le chemin de démarrage `init`. Les tests de configuration vérifient la conservation du contenu invalide, y compris après un changement entre lecture et sauvegarde. Sur erreur de lecture, aucun appel d’écriture n’est effectué. Sur erreur d’écriture simulée, le contenu utilisateur et la configuration en mémoire restent inchangés.

Le registre conserve les 53 blocs d’enregistrement de la base, dans le même ordre. Le SHA-256 des noms ordonnés joints par des sauts de ligne LF sans saut final est `bcd4071961639ac94cfd053c1a907af0e88b27780de2bcc525996b4f99371846`.

## Projet de test inoffensif

`python3 tests/check_installers.py /chemin/vers/greybel` génère un projet autonome avec imports directs et transitifs, chaînes multilignes, JSON, thème et deux modules volumineux. Les données contiennent des caractères hors du plan multilingue de base pour distinguer la mesure UTF-16 du nombre d’octets UTF-8. Les deux modes utilisent Replace, Auto Compile et Allow Import, la destination `/root/` et une limite de 80 000 unités UTF-16. Le script décode les écritures des installateurs dans l’ordre et compare tous les fichiers obtenus aux sorties correspondantes, octet par octet.

| Mode | Taille des installateurs en unités UTF-16 | Fichiers identiques | Total reconstruit |
| --- | --- | ---: | ---: |
| Default | 80 000, 79 999, 80 000, 70 613 | 5/5 | 308 596 octets |
| Uglify | 80 000, 80 000, 80 000, 69 745 | 5/5 | 307 729 octets |

Les quatre installateurs de chaque mode ont aussi été exécutés dans le simulateur, avec un monde distinct par mode. Dans les deux cas, le dernier installateur a annoncé la réussite d’Auto Compile dans `/root`.

Les exécutables et installateurs de production de Viper restent hors du périmètre des tests automatisés ci-dessus.

## Validation manuelle dans Grey Hack — 15 décembre 2026

Le joueur a indiqué avoir effectué un Build et lancé Viper depuis la branche corrigée après avoir constaté que ses premiers essais utilisaient par erreur `main`. Référence de la branche au moment des essais : `9d1052fca92acf43576e97bf7e6c5ebdd841bf29` (SHA local non communiqué). Les neuf résultats suivants sont déclarés réussis par le joueur ; ils n'ont pas été réexécutés indépendamment.

| Test | Résultat déclaré |
| --- | --- |
| Démarrage de Viper | Réussi |
| Commande vide | Réussi |
| Alias normal | Réussi |
| Alias récursif direct | Réussi |
| Alias récursif indirect | Réussi |
| Historique : index négatif | Réussi |
| Historique : index inexistant | Réussi |
| Protection de la session principale | Réussi |
| Suppression d'une session inexistante | Réussi |

### Limites et contrôle restant

- Les macros, la configuration et le thème disposent de tests simulés, mais leur validation manuelle dans Grey Hack reste à effectuer. Utiliser une instance de test et sauvegarder les données utilisateur avant tout essai de configuration invalide.
- Les installateurs de production de Viper n'ont pas fait l'objet de la comparaison automatisée octet par octet ; celle-ci concerne uniquement le projet inoffensif décrit plus haut.
- Le nouveau libellé de version `3.1.7-custom.1` est une modification d'affichage postérieure aux neuf essais ; son affichage reste à vérifier au prochain démarrage.
- Ces résultats ne constituent pas une validation exhaustive des 53 commandes.

## Phase 2 — custom/phase-2-performance

Avec le même Greybel-RS corrigé (`dd0eebc`), `greybel execute test.src` a terminé avec le code 0, sans échec signalé. Les groupes et le parent `reduce` sont exclus du décompte.

| Révision | Tests élémentaires réussis |
|---|---:|
| Phase 1 fusionnée, `509f45e` | 28/28 |
| Lot 1, `20e0fce` | 31/31 |
| Lot 2 | 33/33 |

Les trois tests du lot 1 vérifient les espaces, les séparateurs et la parité avec la boucle historique. Les deux tests de `tests/ui.test.src` réussissent aussi en les ajoutant à la copie de référence du lot 1. Ils interceptent les chaînes avant rendu et vérifient les balises, les espaces de fin, les en-têtes, les séparateurs, l’ordre inverse et la numérotation de l’historique, un changement de thème, un tableau vide, une ligne vide et une valeur de 128 caractères.

Les cinq exécutions de `tests/benchmark-table.src` sur chacun des deux lots ont confirmé la parité. Les 55 sorties de `tests/benchmark-ui.src` coïncident ligne par ligne après exclusion des deux durées et normalisation du numéro de version de phase 1. Le bandeau conserve les crédits. Les médianes du lot 2 sont de 0,082 ms pour la création et le bandeau et de 89,771 ms pour dix historiques. Voir [le protocole et les résultats](PERFORMANCE.md).

Le contrôle statique de `commands.src` sur `abd97b2`, `509f45e` et `20e0fce` retrouve les 53 noms distincts dans le même ordre et l’empreinte SHA-256 indiquée plus haut. Le lot 2 conserve à l’identique `commands.src` et `LICENSE` de la phase 1. Les commandes n’ont pas été exécutées individuellement. Les neuf essais en jeu de phase 1 restent historiques. Le contrôle visuel de la phase 2 est documenté ci-dessous.

## Phase 2 — validation manuelle dans Grey Hack, 15 décembre 2026

Le joueur a déclaré les dix essais suivants réussis, avec le bandeau de développement `3.1.7-custom.2-dev`. Référence distante au moment de la validation : `ecf77ba8f6e5bf37ba3a9c8d0c7d61588fa9661d` (SHA local non communiqué). Ces essais n'ont pas été réexécutés indépendamment.

| Test | Résultat déclaré |
| --- | --- |
| Démarrage sans erreur | Réussi |
| Version 3.1.7-custom.2-dev affichée | Réussi |
| Affichage de help | Réussi |
| Affichage de ls | Réussi |
| Affichage de history | Réussi |
| Affichage de targets | Réussi |
| Affichage de libs | Réussi |
| Alignement des colonnes | Réussi |
| Couleurs correctes | Réussi |
| Commande clear | Réussi |

Le libellé final `3.1.7-custom.2` est une modification d'affichage postérieure à ces essais. Il reste à vérifier au prochain démarrage. Les 33 tests simulés et les mesures de PERFORMANCE.md portent sur la révision de développement. Aucun gain de vitesse en jeu ni de mémoire en octets n'a été mesuré. Les contrôles manuels de la phase 1 encore ouverts ne sont pas réputés réalisés.

## Phase 3 — custom/phase-3-interface

Base fusionnée `9ce8150`. Avec Greybel-RS corrigé `dd0eebc`, `greybel execute test.src` a réussi 33 tests sur la base puis **38/38** sur la branche, sans échec et avec le code de sortie 0. Les cinq nouveaux cas couvrent la lecture JSON et le retour aux valeurs par défaut, le rejet des réglages invalides sans application partielle, l’alignement compact et large, l’aide en fiches et l’invite linéaire avec thème personnalisé.

Les 541 lignes du bandeau et de l’historique synthétique de `tests/benchmark-ui.src` coïncident avec la sortie de référence de phase 2 après normalisation de la version et exclusion des durées. Le registre conserve l’empreinte des 53 noms ordonnés. Ces contrôles portent sur l’interface isolée dans le simulateur.

### À vérifier dans Grey Hack

1. Sans clé `ui`, vérifier le bandeau `3.1.7-custom.3-dev`, l’invite classique et les colonnes de `help` et `history`.
2. Dans une copie de test, appliquer [l’exemple compact](INTERFACE.md), relancer et vérifier les fiches, l’invite, les couleurs du thème et l’espacement de l’historique.
3. Essayer `wide`, puis une valeur inconnue pour `density`. Vérifier le diagnostic, le retour aux réglages par défaut et la conservation des autres préférences.
4. Remettre `ui` à `{}` et vérifier la présentation après redémarrage.

## Phase 3 — lot 2, traduction partielle

Deux nouveaux tests couvrent les en-têtes français, le recalcul des largeurs, le retour à l'anglais et le rejet d'une langue invalide sans application partielle. Ils ont été ajoutés après les 38 tests rapportés pour le lot 1. Leur première exécution est documentée ci-dessous. Le code de commandes et les descriptions techniques ne sont pas modifiés. Vérifier également l'affichage des accents et la compatibilité des réglages dans Grey Hack.

## Phase 3 — langues et thèmes

Greybel-RS corrigé `dd0eebc`, CLI 0.2.0, Rust 1.100.1, profil de développement. Exécution de `greybel execute test.src` dans chaque copie. Les trois processus ont terminé avec le code 0. Le décompte exclut les groupes et le parent `reduce`.

| Copie | Tests élémentaires réussis |
|---|---:|
| Premier lot `ea00b52` | 38/38 |
| Départ `de67e73`, dont les deux cas de langue | 40/40 |
| Avec les palettes | 44/44 |

Les quatre nouveaux cas vérifient les accents et séparateurs aux trois densités, les deux invites avec les palettes et le retour aux couleurs personnelles, le rejet atomique d’une palette invalide et l’aide française détaillée, en tableau et en fiches. Le contrôle compare les chaînes et les balises avant leur interprétation graphique. Les cas de stabilité et de conservation de la configuration restent réussis.

Exécuter `python3 tests/check_contrast.py` pour contrôler les huit couleurs de chaque nouvelle palette sur le fond sRGB `#121212`. Le rapport de contraste divise la luminance relative la plus élevée augmentée de 0,05 par la plus faible augmentée de 0,05.

| Palette | Seuil | Minimum mesuré | Rôle |
|---|---:|---:|---|
| Dark | 4,5 | 7,306 | secondary |
| Cyber | 4,5 | 7,356 | error |
| High Contrast | 7 | 10,332 | error |

Classic conserve les réglages existants et ne garantit aucun contraste minimal. Le registre garde ses 53 noms distincts et l’empreinte de phase 1. Les fichiers `commands.src` et `LICENSE` restent identiques à `de67e73`. Le bandeau avec crédits figure dans les 541 lignes comparées lors des [mesures](PERFORMANCE.md).

Aucune exécution de cette phase dans Grey Hack. En complément des contrôles manuels précédents, vérifier les glyphes de `PROPRIÉTAIRE` et `ÉTAT`, les retours à la ligne et chaque palette sur le fond réel du terminal. Après retour à Classic, vérifier les couleurs personnelles et le contenu du fichier de configuration.
