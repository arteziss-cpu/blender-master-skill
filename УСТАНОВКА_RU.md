# Установка Blender Master Skill в Codex

Актуальная версия указана в [VERSION](VERSION). Установка самого скилла не включает Blender, TRELLIS или настройку прав агента.

1. Распакуйте исходники или откройте проверенный checkout репозитория.
2. В PowerShell из корневой папки выполните:

```powershell
.\install_codex.ps1 -Scope user
```

Для одного проекта:

```powershell
.\install_codex.ps1 -Scope project -ProjectPath 'D:\Projects\MyGame'
```

Папка назначения: `%USERPROFILE%\.agents\skills\blender-master` либо `<проект>\.agents\skills\blender-master`. При ручной установке перенесите туда весь скилл, сохранив `SKILL.md`, `references/` и `scripts/`.

Установщик не заменяет существующую папку без `-Force`. Обновление выполняйте из отдельной папки исходников, предварительно сохранив резервную копию установленной версии. Установщик отклоняет совпадающие или вложенные пути, символические ссылки и junction до перезаписи.

Пути и вызов через `$blender-master` соответствуют [официальной документации OpenAI](https://learn.chatgpt.com/docs/build-skills). Если скилл не появился после изменения файлов, перезапустите Codex.

Для выполнения задач нужен доступ к установленному Blender через терминал либо совместимый Blender MCP. Проверенные примеры созданы через CLI Blender 4.5.17 LTS.

```powershell
python -B .\tests\static_validate.py
blender -b --factory-startup --python-exit-code 1 --python .\tests\blender_smoke_test.py
```

Если Blender отсутствует в PATH, укажите полный путь к `blender.exe` через `&`. Системный Python используется для обычных тестов; скрипты с `bpy` запускаются внутри Blender.

Пример запроса:

```text
$blender-master Сделай модель по моему референсу без TRELLIS.
Сохрани редактируемый .blend, статичный GLB, четыре ракурса и отчёт QA.
```

Для гибридного маршрута TRELLIS устанавливается отдельно. Локальный feedback bridge необязателен и служит для отчётов/разборов; это не мост управления Blender. Его установщик меняет настройки MCP и Hooks, поэтому он вынесен в [отдельную инструкцию](references/skill-feedback-bridge.md).

[Подробная установка](docs/installation.md) · [TRELLIS](docs/trellis.md) · [Решение проблем](docs/troubleshooting.md)

## Claude Code

Скопируйте весь скилл в `<проект>/.claude/skills/blender-master` для одного проекта либо `~/.claude/skills/blender-master` для своей учётной записи. Сохраните вместе `SKILL.md`, `references` и `scripts`. Установщик `install_codex.ps1` предназначен для Codex и не настраивает Claude Code.

Вызовите `/blender-master` и укажите референс, полный путь к Blender и отдельную папку результата:

```text
/blender-master Сделай дерево по этому референсу нативными средствами Blender.
Сохрани .blend, GLB, четыре ракурса и отчёт QA. Проверь изображения,
исправь основные расхождения и проверь GLB повторным импортом.
```

Эти пути и вызов описаны в [официальной документации Claude Code](https://code.claude.com/docs/en/skills). Примеры галереи выполнены через Codex и Blender CLI; отдельный полный запуск из Claude Code здесь не проверен. [Подробная инструкция](docs/claude-code.md) включает установку и гибридный маршрут.
