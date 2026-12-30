# Правила для GitHub Copilot в VS Code

Личные инструкции, скилл бэклога и правила подтверждения команд для Windows и WSL.

Страница с кнопками копирования: https://yarotanko.github.io/copilot-rules/

## WSL

Copilot работает внутри Linux и читает `~/.copilot` в WSL, а не папку Windows.

| Файл | Куда положить |
|---|---|
| [copilot-instructions.md](copilot-instructions.md) | `~/.copilot/copilot-instructions.md` |
| [skills/backlog/SKILL.md](skills/backlog/SKILL.md) | `~/.copilot/skills/backlog/SKILL.md` |
| [hooks/command_guard.py](hooks/command_guard.py) | `~/.copilot/hooks/command_guard.py` |
| [hooks/command-guard.json](hooks/command-guard.json) | `~/.copilot/hooks/command-guard.json` |

Нужен `python3`. Без него hook отклоняет все команды терминала.

## Windows

| Файл | Куда положить |
|---|---|
| [copilot-instructions.md](copilot-instructions.md) | `%USERPROFILE%\.copilot\copilot-instructions.md` |
| [skills/backlog/SKILL.md](skills/backlog/SKILL.md) | `%USERPROFILE%\.copilot\skills\backlog\SKILL.md` |
| [settings-fragment.json](settings-fragment.json) | добавить ключи в User Settings (JSON) |

Страница читает эти же файлы, поэтому правка файла в репозитории обновляет и её.

Правила подтверждения не заменяют песочницу и политики компании.
