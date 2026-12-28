# Personnaliser le terminal

Dans Grey Hack, ouvrez le fichier `Config/viper-config.json` de votre dossier personnel. Ajoutez ou complétez l’objet `ui` à la racine, en conservant les autres clés, notamment `theme`. Redémarrez Viper après modification.

Pour une fenêtre étroite sur fond sombre, cet exemple réduit les espaces, place les descriptions sous les noms de commandes et affiche les libellés en français.

```json
{
  "ui": {
    "density": "compact",
    "help": "cards",
    "prompt": "line",
    "language": "fr",
    "preset": "dark"
  }
}
```

| Clé | Par défaut | Autres valeurs |
|---|---|---|
| `density` | `normal` laisse deux espaces entre colonnes | `compact` en laisse un, `wide` en laisse trois |
| `help` | `table` affiche l’aide générale en colonnes | `cards` regroupe le nom et les arguments, puis la description sur la ligne suivante |
| `prompt` | `classic` conserve la disposition d’origine | `line` affiche les mêmes champs sans décalages verticaux |
| `language` | `en` conserve les textes anglais | `fr` traduit les libellés génériques et le message des tableaux vides |
| `preset` | `classic` reprend votre thème | `dark`, `cyber` ou `high-contrast` |

Chaque clé est facultative. Pour modifier uniquement l’aide, utilisez `"ui": {"help": "cards"}`. Les fiches conservent les couleurs et l’ordre de la liste. Les textes longs restent entiers et peuvent revenir à la ligne selon la largeur de la fenêtre.

## Choisir une palette

| Thème | Valeur de `ui.preset` | Rendu |
|---|---|---|
| Classic | `classic` | Couleurs de Viper complétées par vos réglages `theme`. L’invite classique garde ses couleurs historiques. |
| Dark | `dark` | Texte gris clair, titres lavande et informations bleu ciel. |
| Cyber | `cyber` | Titres roses, informations cyan et confirmations vert menthe. |
| High Contrast | `high-contrast` | Texte blanc, titres jaunes et séparateurs gris clair. |

Les trois nouvelles palettes remplacent temporairement les couleurs de `theme` en mémoire pour les éléments gérés par le thème et les deux invites. Elles laissent le fichier intact. Pour retrouver vos couleurs en gardant les autres options, retirez uniquement `preset` ou indiquez `"preset": "classic"`. Le fond dépend du terminal. Les mesures de contraste utilisent un fond `#121212`. Sur fond clair, choisissez des couleurs personnelles adaptées avec Classic.

## Langue et retour aux réglages initiaux

En français, les largeurs et les tirets suivent les titres affichés, par exemple `PROPRIÉTAIRE` et `ÉTAT`. L’aide détaillée adapte ses libellés. Les commandes, arguments, descriptions techniques, données et diagnostics restent inchangés. La traduction est partielle. Le bandeau et le premier tableau précèdent le chargement des préférences et gardent leur présentation d’origine.

Une valeur invalide pour une clé reconnue entraîne un diagnostic et le rejet de tout le bloc `ui` au démarrage. Les clés inconnues sont ignorées. Pour réinitialiser seulement l’interface, remplacez `ui` par `{}` puis relancez Viper.
