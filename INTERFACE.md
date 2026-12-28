# Personnaliser le terminal

Ajoutez un objet `ui` à la racine du fichier `Config/viper-config.json` de votre dossier personnel dans Grey Hack. Gardez les autres réglages, notamment `theme`. Redémarrez Viper après modification.

Pour une fenêtre étroite, cet exemple réduit les espaces et déplace les descriptions de l’aide sous les noms.

```json
{
  "ui": {
    "density": "compact",
    "help": "cards",
    "prompt": "line"
  }
}
```

| Clé | Par défaut | Autres valeurs |
|---|---|---|
| `density` | `normal` laisse deux espaces entre colonnes | `compact` en laisse un, `wide` en laisse trois |
| `help` | `table` affiche l’aide générale en colonnes | `cards` regroupe le nom et les arguments, puis la description sur la ligne suivante |
| `prompt` | `classic` conserve l’invite d’origine | `line` affiche les mêmes champs sans décalages verticaux, avec les couleurs du thème |

Chaque clé est facultative. Pour modifier uniquement l’aide, utilisez `"ui": {"help": "cards"}`. Les fiches conservent les couleurs et l’ordre de la liste. L’aide détaillée reste inchangée. Les textes longs restent entiers et peuvent revenir à la ligne selon la largeur de la fenêtre.

Le premier tableau de démarrage précède le chargement des préférences. Son espacement reste donc normal. Si une valeur reconnue est invalide, Viper signale l’erreur et conserve les trois réglages par défaut au démarrage. Les clés inconnues sont ignorées.

Pour revenir à la présentation d’origine, remplacez la valeur de `ui` par `{}` et relancez Viper.

## Langue de présentation (lot 2, expérimental)

Ajoutez `"language": "fr"` dans l'objet `ui` existant pour afficher en français les en-têtes génériques des tableaux (droits, propriétaire, nom, taille, commande, arguments, etc.). L'option `"en"` (par défaut) conserve les libellés anglais. La largeur des colonnes utilise les libellés affichés, pas les clés internes.

Les noms de commandes, arguments, données utilisateur, descriptions techniques et diagnostics restent inchangés. Les libellés non traduits restent en anglais. Le premier tableau de démarrage précède le chargement de la configuration et conserve donc l'anglais. La traduction est partielle et son rendu accentué reste à vérifier dans Grey Hack.
