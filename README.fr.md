# Blender Master Skill

[English](README.md) · [Русский](README.ru.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md)

**Création et amélioration de modèles 3D dans Blender avec Codex ou Claude Code.**

Blender Master Skill réunit des méthodes de modélisation à partir de références, des guides spécialisés et des outils Python. Il accompagne la construction de la géométrie, des matériaux et des détails, la vérification visuelle et l’export GLB. Blender et les générateurs facultatifs s’installent séparément.

## Deux méthodes

**Blender natif.** L’agent construit le modèle dans Blender à partir des références, avec des maillages, des courbes, de la sculpture et des détails procéduraux.

**TRELLIS + Blender.** Un générateur externe fournit une base 3D. L’agent conserve les formes utiles puis corrige la géométrie, les surfaces et les détails dans Blender. TRELLIS est facultatif et ses poids ne sont pas fournis.

## Exemples examinés et rotation 360°

![Native Blender / TRELLIS + Blender](docs/media/reviewed/all_six_360.gif)

De gauche à droite : référence originale, Blender natif, TRELLIS + Blender. Les animations montrent 48 vues réelles du GLB réimporté. L’auteur a examiné cette collection et autorisé sa publication.

### Coffre

![Coffre: reference / Native Blender / TRELLIS + Blender](docs/media/reviewed/chest_comparison.png)

[Voir la rotation 360°](docs/media/reviewed/chest_comparison_360.gif) · [Télécharger les modèles](docs/downloads.md#chest)

### Tonneau

![Tonneau: reference / Native Blender / TRELLIS + Blender](docs/media/reviewed/barrel_comparison.png)

[Voir la rotation 360°](docs/media/reviewed/barrel_comparison_360.gif) · [Télécharger les modèles](docs/downloads.md#barrel)

### Cristal

![Cristal: reference / Native Blender / TRELLIS + Blender](docs/media/reviewed/crystal_comparison.png)

[Voir la rotation 360°](docs/media/reviewed/crystal_comparison_360.gif) · [Télécharger les modèles](docs/downloads.md#crystal)

### Dragon Rubin

![Dragon Rubin: reference / Native Blender / TRELLIS + Blender](docs/media/reviewed/rubin_comparison.png)

[Voir la rotation 360°](docs/media/reviewed/rubin_comparison_360.gif) · [Télécharger les modèles](docs/downloads.md#rubin)

### Cyber Hero

![Cyber Hero: reference / Native Blender / TRELLIS + Blender](docs/media/reviewed/cyber_hero_comparison.png)

[Voir la rotation 360°](docs/media/reviewed/cyber_hero_comparison_360.gif) · [Télécharger les modèles](docs/downloads.md#cyber-hero)

### Cyber Shadow

![Cyber Shadow: reference / Native Blender / TRELLIS + Blender](docs/media/reviewed/cyber_shadow_comparison.png)

[Voir la rotation 360°](docs/media/reviewed/cyber_shadow_comparison_360.gif) · [Télécharger les modèles](docs/downloads.md#cyber-shadow)

## Détails et limites

La version 1.4.5 prévoit un inventaire des petits détails avant la construction : couverture, échelle, densité, direction, technique et vérification après export. Les éléments symétriques sont contrôlés avec un plan de miroir explicite ; les queues et poses volontairement asymétriques sont préservées.

Il s’agit de prototypes statiques. Le visage et les écailles de Rubin, certaines textures, la mousse et les irrégularités des bases générées restent approximatifs. Les contrôles techniques ne prouvent ni une ressemblance parfaite ni une aptitude à la production. Aucun rig, LOD, collision ou test d’exécution Godot n’est fourni.

## Utilisation

Pour Codex, installez le dossier complet dans `.agents/skills/blender-master` et utilisez `$blender-master`. Pour Claude Code, utilisez `.claude/skills/blender-master` dans le projet ou `~/.claude/skills/blender-master`, puis `/blender-master`. Donnez à l’agent le chemin de Blender, les références et un dossier de sortie.

Les exemples ont été exécutés avec Codex et Blender CLI. Le guide Claude Code décrit l’installation ; il ne constitue pas un test de bout en bout de ce client. Les guides techniques détaillés sont en anglais.

[Codex](docs/installation.md) · [Claude Code](docs/claude-code.md) · [Workflow](docs/workflow.md) · [Downloads](docs/downloads.md)

Le code et la documentation sont sous MIT. Les illustrations, rendus et modèles conservent les droits distincts de leur auteur ; leur publication ne leur applique pas automatiquement la licence MIT.

[License](LICENSE) · [Media rights](THIRD_PARTY_NOTICES.md)
