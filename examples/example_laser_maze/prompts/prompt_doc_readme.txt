Составь README.md для репозитория Unity-игры "Лазерный лабиринт".

Исходные данные (других фактов нет):
Описание: Логическая 3D-игра-головоломка на Unity, в которой игрок поворачивает зеркала и делители, чтобы направить лазерный луч во все приёмники уровня.
Требования:
- Windows 10/11 x64, 8 ГБ ОЗУ, видеокарта с поддержкой DirectX 11
- Unity Hub 3.x
- Unity 6000.0.32f1 с модулем Windows Build Support (IL2CPP)
- Git 2.40 или новее
Быстрый старт:
- git clone https://github.com/<owner>/laser-maze.git
- Открыть папку laser-maze в Unity Hub (Unity 6000.0.32f1)
- Открыть сцену Assets/Scenes/Boot.unity и нажать Play
Структура:
- Assets/Scenes/ - сцены Boot, MainMenu, Game
- Assets/Scripts/Beam/ - LaserEmitter, BeamTracer, BeamRenderer, IBeamInteractable
- Assets/Scripts/Objects/ - Mirror, BeamSplitter, Receiver
- Assets/Scripts/Core/ - GameBootstrap, LevelLoader, LevelData, LevelGoal, SaveService, UndoStack
- Assets/Scripts/UI/ - UIManager, MirrorSelector
- Assets/Prefabs/ - префабы излучателя, зеркала, делителя, стены, приёмника
- Assets/StreamingAssets/Levels/ - JSON-файлы уровней
- docs/ - документация
Документация:
- docs/about.md - об игре
- docs/install.md - установка и запуск
- docs/architecture.md - архитектура
- docs/level_format.md - формат уровней
- docs/guide.md - руководство игрока
- docs/faq.md - частые вопросы
- CHANGELOG.md - журнал изменений
Лицензия: MIT

Структура ответа строго такая, заголовки дословно:
# Лазерный лабиринт
## Требования
## Быстрый старт
## Структура репозитория
## Документация
## Лицензия

Требования:
- Под заголовком первого уровня - описание одним абзацем.
- Быстрый старт - нумерованный список, команды в блоках кода.
- Структуру дай деревом в блоке кода text.
- Документацию оформи списком относительных Markdown-ссылок.
- Без бейджей, эмодзи и разделов, которых нет в структуре. Выведи только Markdown файла.
