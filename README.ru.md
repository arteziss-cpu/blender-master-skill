# Blender Master Skill

[English](README.md) · [Русский](README.ru.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md)

**Создание и доработка 3D-моделей в Blender с Codex и Claude Code.**

[English](README.md) · [Установка](УСТАНОВКА_RU.md) · [Claude Code](docs/claude-code.md) · [Все сравнения](docs/showcase.md) · [Скачать модели](docs/downloads.md)

Скилл объединяет методики моделирования, специализированные справочники и Python-инструменты. Он помогает строить геометрию, оформлять материалы и мелкие детали, сравнивать ракурсы, проверять сетку и экспортировать GLB.

## Два способа работы

**Blender с нуля.** Агент строит модель средствами Blender по исходным референсам: сетки, сечения, кривые, скульптинг, процедурные детали. Затем создаёт материалы и проверяет результат.

**TRELLIS + Blender.** Отдельный генератор создаёт начальную объёмную основу по изображению. Затем агент обрабатывает её в Blender: сохраняет удачные формы, исправляет дефекты, восстанавливает поверхности и детали. TRELLIS необязателен; генератор, Blender и веса не входят в скилл.

## Результаты и вращение 360°

![Шесть примеров: Blender с нуля и TRELLIS + Blender](docs/media/reviewed/all_six_360.gif)

Во всех сравнениях: **слева ваш референс, в центре Blender с нуля, справа TRELLIS + Blender**. Вращаются настоящие экспортированные модели, а не промежуточные сгенерированные рисунки. Автор просмотрел эту подборку и разрешил публикацию 7 декабря 2026 года.

### Сундук

![Сундук: референс и две 3D-версии](docs/media/reviewed/chest_comparison.png)

[Вращение 360°](docs/media/reviewed/chest_comparison_360.gif) · [Скачать GLB и исходники Blender](docs/downloads.md#chest)

### Бочка

![Бочка: референс и две 3D-версии](docs/media/reviewed/barrel_comparison.png)

[Вращение 360°](docs/media/reviewed/barrel_comparison_360.gif) · [Скачать GLB и исходники Blender](docs/downloads.md#barrel)

### Кристалл

![Кристалл: референс и две 3D-версии](docs/media/reviewed/crystal_comparison.png)

[Вращение 360°](docs/media/reviewed/crystal_comparison_360.gif) · [Скачать GLB и исходники Blender](docs/downloads.md#crystal)

### Дракончик «Рубин»

![Дракончик «Рубин»: референс и две 3D-версии](docs/media/reviewed/rubin_comparison.png)

[Вращение 360°](docs/media/reviewed/rubin_comparison_360.gif) · [Скачать GLB и исходники Blender](docs/downloads.md#rubin)

### Кибергерой

![Кибергерой: референс и две 3D-версии](docs/media/reviewed/cyber_hero_comparison.png)

[Вращение 360°](docs/media/reviewed/cyber_hero_comparison_360.gif) · [Скачать GLB и исходники Blender](docs/downloads.md#cyber-hero)

### Кибертень

![Кибертень: референс и две 3D-версии](docs/media/reviewed/cyber_shadow_comparison.png)

[Вращение 360°](docs/media/reviewed/cyber_shadow_comparison_360.gif) · [Скачать GLB и исходники Blender](docs/downloads.md#cyber-shadow)

## Что изменилось в скилле

В версии 1.4.5 мелкие детали учитываются до блокинга: источник, размер, плотность, направление, покрытие, метод реализации и сохранение в экспорте. Чешуя, древесные волокна, швы и светящиеся прожилки проверяются крупным планом и после повторного импорта GLB. Отдельно проверяются симметрия парных частей, наличие обоих крыльев и их крепление. Асимметричный хвост или поза сохраняются.

Это прототипы с оставшимися отличиями. У Рубина требуют работы морда и распределение чешуи, у гибридных моделей — неровности сетки и запечённые блики, у нативных — упрощённые фактуры и орнамент. Технический PASS не подтверждает точное сходство или готовность для игры. Риг, LOD, коллизии и проверка Godot в этих тестах не выполнены. Подробности — в [галерее](docs/showcase.md).

## Codex и Claude Code

Для Codex установите папку скилла в `.agents/skills/blender-master`, укажите путь к Blender и используйте `$blender-master`. Для Claude Code — `.claude/skills/blender-master` в проекте либо `~/.claude/skills/blender-master`, вызов `/blender-master`. Примеры выполнены через Codex и Blender CLI; инструкция Claude Code описывает установку и не выдаётся за проведённый тест этого клиента.

Просите сначала разобрать пропорции, цвета, парные элементы и мелкие детали, затем выполнить моделирование, критику и исправления, экспорт, повторный импорт и вращение. [Установка](УСТАНОВКА_RU.md) · [Claude Code](docs/claude-code.md) · [Принцип работы](docs/workflow.md).

Код и документация распространяются под MIT. Рисунки, рендеры и модели принадлежат автору и имеют отдельные условия; публикация не превращает их в MIT-библиотеку ассетов. [Условия](THIRD_PARTY_NOTICES.md).
