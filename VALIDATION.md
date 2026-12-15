# Validation de la branche custom/phase-1-stability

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
