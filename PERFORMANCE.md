# Phase 2 — performances de l’interface

Sur le simulateur, le rendu de dix historiques de 50 lignes a pris **89,771 ms** en médiane, contre **98,818 ms** à la réception de la branche (`20e0fce`, −9,2 %) et **106,363 ms** en phase 1 (`509f45e`, −15,6 %). Ces écarts portent sur cette charge synthétique. Les mesures ne permettent pas de conclure à un démarrage plus rapide.

## Protocole

Greybel-RS corrigé `dd0eebce8ff4ea651a0241267815ea5c503ca48e`, CLI 0.2.0, Rust 1.100.1, Linux x86-64, profil de développement. Compilation depuis `apps/rs` avec `cargo build --locked -p greybel-cli`. Chaque essai lance un nouveau processus avec la sortie redirigée. Les scripts lisent `time` en secondes et les durées ci-dessous sont converties en millisecondes.

Depuis la racine de chaque copie, utiliser le même binaire et les mêmes scripts de mesure. Copier uniquement le script manquant dans `tests/` des anciennes versions. Le premier benchmark nécessite les fonctions introduites au lot 1.

```sh
greybel execute tests/benchmark-table.src
greybel execute tests/benchmark-ui.src > mesure-ui.txt
tail -2 mesure-ui.txt
```

## Remplissage des cellules

Cinq essais par version en alternant celle lancée en premier. Chaque essai mesure la boucle historique puis la fonction courante, sur 500 répétitions de cinq largeurs (2, 8, 24, 64 et 128 espaces). Le script vérifie les chaînes avant chronométrage et les longueurs cumulées après les 2 500 appels par variante (130 500 caractères). Le ratio divise la médiane de la boucle historique par celle de la fonction courante.

| Version | Variante | 1 | 2 | 3 | 4 | 5 | Médiane (ms) | Ratio |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Lot 1 · `20e0fce` | Boucle | 96,469 | 106,971 | 93,620 | 115,351 | 95,343 | 96,469 | |
| Lot 1 | Répétition | 12,708 | 13,817 | 12,926 | 17,503 | 12,742 | 12,926 | 7,46× |
| Lot 2 | Boucle | 108,091 | 95,698 | 105,747 | 96,383 | 102,842 | 102,842 | |
| Lot 2 | Répétition directe | 18,785 | 10,769 | 13,345 | 11,481 | 12,743 | 12,743 | 8,07× |

Le premier lot a remplacé les boucles d’espaces et de tirets et supprimé une double lecture de longueur. Le second évite un appel de fonction et un deuxième contrôle du nombre d’espaces. Les deux séries de répétition se recouvrent largement. Le ratio de 8,07× compare le lot 2 à la boucle historique uniquement.

## Création de l’interface et rendu de l’historique

Le premier intervalle couvre `ViperUi.New()` et `ui.init()`, bandeau et version compris, après les imports. Il exclut le lancement du simulateur, la configuration, les sessions et le reste de `main.src`. Le second couvre dix appels à `ui.history`, construction des cellules, couleurs, calcul des largeurs et impressions comprises. Les 50 entrées fictives par appel sont préparées hors mesure. Aucune commande n’est exécutée.

Une première série de cinq essais alternés a donné 0,081 et 0,080 ms pour l’interface, 99,023 et 91,226 ms pour l’historique (lots 1 et 2). La comparaison à trois versions ci-dessous utilise une série distincte de 15 essais chacune, avec rotation de l’ordre à chaque tour. Les intervalles se recouvrent, surtout pour le bandeau dont le code est inchangé entre les deux lots.

| Essai | Interface phase 1 | Interface lot 1 | Interface lot 2 | Historique phase 1 | Historique lot 1 | Historique lot 2 |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 0,124 | 0,087 | 0,081 | 92,907 | 106,027 | 83,330 |
| 2 | 0,105 | 0,252 | 0,074 | 95,803 | 88,027 | 83,882 |
| 3 | 0,079 | 0,079 | 0,077 | 107,232 | 86,964 | 87,525 |
| 4 | 0,074 | 0,079 | 0,214 | 106,363 | 98,620 | 89,771 |
| 5 | 0,146 | 0,099 | 0,095 | 101,909 | 94,974 | 90,995 |
| 6 | 0,194 | 0,078 | 0,407 | 108,344 | 91,379 | 125,007 |
| 7 | 0,206 | 0,103 | 0,077 | 108,709 | 95,253 | 88,671 |
| 8 | 0,079 | 0,080 | 0,085 | 94,468 | 123,337 | 86,142 |
| 9 | 0,100 | 0,076 | 0,075 | 106,887 | 101,120 | 138,915 |
| 10 | 0,077 | 0,166 | 0,092 | 107,321 | 99,905 | 101,458 |
| 11 | 0,077 | 0,085 | 0,083 | 119,089 | 109,330 | 103,189 |
| 12 | 0,077 | 0,121 | 0,076 | 102,961 | 98,818 | 91,614 |
| 13 | 0,075 | 0,080 | 0,076 | 101,051 | 94,447 | 89,219 |
| 14 | 0,081 | 0,242 | 0,082 | 102,126 | 109,532 | 89,467 |
| 15 | 0,166 | 0,084 | 0,111 | 143,210 | 101,853 | 99,240 |
| **Médiane (ms)** | 0,081 | 0,085 | 0,082 | 106,363 | 98,818 | 89,771 |

## Calculs et allocations

- L’en-tête et le séparateur partagent un parcours et le calcul du remplissage. Le rendu conserve localement la cellule et son texte. Chaque ligne est imprimée dès sa construction.
- L’historique prépare trois fonctions de couleur par affichage, contre trois par ligne auparavant. Pour 50 lignes, cela représente 3 créations au lieu de 150 pour les cellules, hors en-tête. Ce décompte vient du code. La mémoire en octets et le pic d’utilisation n’ont pas été mesurés. Un historique vide crée désormais aussi ces trois fonctions.
- Les couleurs sont recalculées au prochain affichage. Un cache persistant risquerait de conserver un thème périmé. La réutilisation des couleurs dans l’aide et la répétition directe de l’indentation de l’arborescence restent à mesurer avant toute modification.
- Aucun résultat ne mesure le rendu graphique dans Grey Hack ni les performances globales de Viper.

## Phase 3 — comparaison avec de67e73

Même outil, même profil et mêmes scripts que ci-dessus. Chaque paire alterne l’ordre de lancement sur la même machine. Les valeurs sont des médianes en millisecondes. L’interface et l’historique utilisent les options par défaut.

| Série | Version | Création et bandeau | Dix historiques | Remplissage direct |
|---|---|---:|---:|---:|
| 15 essais UI, 5 de remplissage | `de67e73` | 0,107 | 100,485 | 14,372 |
| Même série | Avec palettes | 0,103 | 105,196 | 22,305 |
| 31 essais UI, 21 de remplissage | `de67e73` | 0,123 | 100,921 | 12,666 |
| Même série | Avec palettes | 0,104 | 98,558 | 12,559 |

Le premier écart de +4,7 % sur l’historique ne se reproduit pas dans la série longue (−2,3 %). Le test isolé de remplissage, dont le code est inchangé, varie également. Les mesures ne montrent pas de régression reproductible. Les 541 lignes hors durées sont identiques dans les deux copies et les deux méthodes de remplissage produisent chacune 130 500 caractères. Les essais excluent le chargement des préférences, l’application des palettes, le rendu en jeu et la consommation mémoire.
