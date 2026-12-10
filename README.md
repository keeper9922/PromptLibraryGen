# Библиотека шаблонов промптов для документации игры "Лазерный лабиринт"

Параметризованные шаблоны промптов для генерации технической документации
десктопной 3D-игры-головоломки на Unity (отражение и направление лазерного луча).

- **Тип программы:** десктопное приложение (игра для Windows), Unity 6, C#.
- **Аудитория документации:** разработчики, сопровождающие проект, и игроки.
- **Плейсхолдеры:** `{VARIABLE_NAME}`.

## Структура

```text
PromptLibraryGen/
├── README.md               # документация библиотеки
├── CHANGELOG.md            # журнал изменений
├── registry.yaml           # манифест (реестр шаблонов)
├── promptlib.py            # сборка промптов и тестирование
├── requirements.txt
├── templates/              # шаблоны doc_*.yaml
├── tests/                  # тестовые сценарии test_doc_*.yaml и RESULTS.md
└── examples/
    └── example_laser_maze/
        ├── params.yaml     # параметры проекта
        ├── prompts/        # собранные промпты
        └── docs/           # документация, полученная по промптам
```

## Шаблоны

| ID | Назначение | Результат |
|---|---|---|
| doc_info | раздел "Об игре" | docs/about.md |
| doc_install | установка и запуск Unity-проекта | docs/install.md |
| doc_architecture | архитектура, mermaid-схема, таблица модулей | docs/architecture.md |
| doc_data_schema | формат JSON-файла уровня и JSON Schema | docs/level_format.md |
| doc_gui_guide | руководство игрока | docs/guide.md |
| doc_code_comments | XML-комментарии к C#-скрипту | docs/BeamTracer.md |
| doc_readme | README.md репозитория игры | docs/README.md |
| doc_faq | FAQ для игроков | docs/faq.md |
| doc_changelog | CHANGELOG.md по `git log --oneline` | docs/CHANGELOG.md |

## Формат шаблона

Каждый шаблон содержит метаданные (`id`, `version`, `description`, `author`,
`tags`), рекомендуемые параметры модели (`model.temperature`,
`model.max_tokens`), описание параметров (`params`) и тело промпта
(`template.role`, `template.content`).

Поля параметра: `name`, `description`, `type` (`string`, `text`, `list`,
`integer`, `boolean`, `enum`), `required`, `default`, `example`,
`options`, `format` (regex), `constraints` (`min_length`, `max_length`,
`min_items`, `min`, `max`). Скрипт проверяет значения по этим полям до
подстановки.

## Использование

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

python promptlib.py list                       # список шаблонов
python promptlib.py show doc_info              # параметры шаблона
python promptlib.py render doc_info examples/example_laser_maze/params.yaml -o prompt.txt
python promptlib.py render-all examples/example_laser_maze/params.yaml examples/example_laser_maze/prompts
python promptlib.py test --report tests/RESULTS.md
```

Текст из `prompt.txt` вставляется в веб-интерфейс любой языковой модели,
подключение к API не требуется. Ответ модели сохраняется в файл, указанный
в `output_file` тестового сценария.

## Тестирование

Тестовый сценарий `tests/test_<id>.yaml` задаёт файл параметров, файл
ответа модели и ожидания `expect`:

- `headings` - обязательные заголовки (соответствие формату);
- `code_blocks`, `count` - обязательные блоки кода и точное число элементов;
- `must_contain` - факты из исходных данных (полнота);
- `must_not_contain` - то, чего нет в данных (отсутствие галлюцинаций);
- `max_words` - ограничение объёма.

`promptlib.py test` проверяет подстановку (нет незаполненных
плейсхолдеров, параметры валидны) и метрики ответа, а затем формирует
таблицу [tests/RESULTS.md](tests/RESULTS.md). Тест считается
регрессионным: после изменения шаблона ответ генерируется заново, и
таблица показывает, сохранились ли структура и полнота. Содержимое
сверяется без учёта регистра.

Документация в `examples/example_laser_maze/docs` получена по промптам из
`prompts/` моделью Claude (Opus 5.5).

## Версионирование

Шаблоны и библиотека версионируются по SemVer. MAJOR меняется при удалении
плейсхолдеров или смене формата вывода, MINOR - при новых плейсхолдерах и
инструкциях, PATCH - при исправлении формулировок. Версия шаблона в
`registry.yaml` должна совпадать с версией в файле шаблона и в тесте, иначе
скрипт сообщит об ошибке.

## Ограничения

- Шаблоны рассчитаны на документацию на русском языке.
- Модель может ошибаться, поэтому ответ проверяется тестовым сценарием и
  вычитывается вручную. Проверки по подстрокам не заменяют проверку смысла.
