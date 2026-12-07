# Blender Master Skill

[English](README.md) · [Русский](README.ru.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md)

**Crea y mejora modelos 3D en Blender con Codex o Claude Code.**

Blender Master Skill combina métodos de modelado basados en referencias, guías especializadas y herramientas Python. Abarca geometría, materiales, detalles pequeños, revisión visual y exportación GLB. Blender y los generadores opcionales se instalan por separado.

## Dos métodos de trabajo

**Blender nativo.** El agente construye el modelo a partir de las referencias mediante mallas, curvas, escultura y detalles procedurales.

**TRELLIS + Blender.** Un generador externo crea una base 3D. El agente conserva las formas útiles y corrige geometría, superficies y detalles en Blender. TRELLIS es opcional; el ejecutable y los pesos no están incluidos.

## Ejemplos revisados y giro de 360°

![Native Blender / TRELLIS + Blender](docs/media/reviewed/all_six_360.gif)

De izquierda a derecha: referencia original, Blender nativo, TRELLIS + Blender. Las animaciones muestran 48 posiciones reales de cámara alrededor del GLB reimportado. El autor revisó esta colección y autorizó su publicación.

### Cofre

![Cofre: reference / Native Blender / TRELLIS + Blender](docs/media/reviewed/chest_comparison.png)

[Ver giro de 360°](docs/media/reviewed/chest_comparison_360.gif) · [Descargar modelos](docs/downloads.md#chest)

### Barril

![Barril: reference / Native Blender / TRELLIS + Blender](docs/media/reviewed/barrel_comparison.png)

[Ver giro de 360°](docs/media/reviewed/barrel_comparison_360.gif) · [Descargar modelos](docs/downloads.md#barrel)

### Cristal

![Cristal: reference / Native Blender / TRELLIS + Blender](docs/media/reviewed/crystal_comparison.png)

[Ver giro de 360°](docs/media/reviewed/crystal_comparison_360.gif) · [Descargar modelos](docs/downloads.md#crystal)

### Dragón Rubin

![Dragón Rubin: reference / Native Blender / TRELLIS + Blender](docs/media/reviewed/rubin_comparison.png)

[Ver giro de 360°](docs/media/reviewed/rubin_comparison_360.gif) · [Descargar modelos](docs/downloads.md#rubin)

### Cyber Hero

![Cyber Hero: reference / Native Blender / TRELLIS + Blender](docs/media/reviewed/cyber_hero_comparison.png)

[Ver giro de 360°](docs/media/reviewed/cyber_hero_comparison_360.gif) · [Descargar modelos](docs/downloads.md#cyber-hero)

### Cyber Shadow

![Cyber Shadow: reference / Native Blender / TRELLIS + Blender](docs/media/reviewed/cyber_shadow_comparison.png)

[Ver giro de 360°](docs/media/reviewed/cyber_shadow_comparison_360.gif) · [Descargar modelos](docs/downloads.md#cyber-shadow)

## Detalles y limitaciones

La versión 1.4.5 añade un inventario de detalles antes del modelado inicial: cobertura, escala, densidad, dirección, técnica y comprobación tras la exportación. Las partes simétricas se verifican mediante un plano de espejo explícito; se conservan las colas y poses intencionadamente asimétricas.

Son prototipos estáticos. La cara y las escamas de Rubin, algunas texturas, el musgo y las irregularidades de las bases generadas todavía difieren de las referencias. Las pruebas técnicas no certifican parecido perfecto ni preparación para producción. No se incluyen rig, LOD, colisiones ni validación de ejecución en Godot.

## Instalación

Para Codex, instala la carpeta completa en `.agents/skills/blender-master` y usa `$blender-master`. Para Claude Code, utiliza `.claude/skills/blender-master` en el proyecto o `~/.claude/skills/blender-master` y llama a `/blender-master`. Proporciona la ruta de Blender, las referencias y una carpeta de salida.

Los ejemplos se ejecutaron con Codex y Blender CLI. La guía de Claude Code describe la instalación; no demuestra una prueba integral de ese cliente. Las guías técnicas completas están en inglés.

[Codex](docs/installation.md) · [Claude Code](docs/claude-code.md) · [Workflow](docs/workflow.md) · [Downloads](docs/downloads.md)

El código y la documentación tienen licencia MIT. Las ilustraciones, los renders y los modelos conservan los derechos separados de su autor; publicarlos no les concede automáticamente la licencia MIT.

[License](LICENSE) · [Media rights](THIRD_PARTY_NOTICES.md)
