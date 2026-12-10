Составь README.md для репозитория Unity-игры «JigsawGame».

Исходные данные (других фактов нет):
Описание: 3D-головоломка от первого лица на Unity, в которой игрок с ограниченным запасом энергии переносит предметы и направляет лазерные лучи через отражатели к приёмникам, чтобы открыть путь к следующему уровню.
Требования:
- Windows 10/11 x64, 8 ГБ ОЗУ, видеокарта с поддержкой DirectX 11
- Unity Hub 3.x
- Unity 6000.3.18f1 (сборка под Windows на Mono входит в редактор, отдельный модуль IL2CPP не нужен)
- Git 2.40 или новее и Git LFS 3.x (модели, текстуры и аудио хранятся в LFS)
- Odin Inspector (платный ассет из Asset Store), в репозиторий не входит
Быстрый старт:
- Установить Git LFS и выполнить git lfs install
- git clone https://github.com/keeper9922/jigsawgame.git
- Открыть папку jigsawgame в Unity Hub (Unity 6000.3.18f1)
- Импортировать Odin Inspector из Asset Store (в репозиторий не входит)
- Открыть сцену Assets/_Project/Scenes/MainMenu.unity и нажать Play
Структура:
- Assets/_Project/Scenes/ - сцены MainMenu, IntroLevel, LevelAfter, DeathScene, Level1
- Assets/_Project/Scripts/Runtime/Core/ - загрузка систем, тик, счёт, появление игрока, смена уровней, ввод (сборка JigsawGame.Runtime)
- Assets/_Project/Scripts/Runtime/Player/ - контроллер от первого лица, камера, энергия, взаимодействие с предметами и бросок
- Assets/_Project/Scripts/Runtime/Interaction/ - интерфейсы ICarryable, IInspectable, IInteractable и InteractionSettings
- Assets/_Project/Scripts/Runtime/Gameplay/ - лазеры, зарядники энергии, кнопки, двери, переносимые объекты
- Assets/_Project/Scripts/Runtime/UI/ - HUD энергии и броска, подсказки, экран Game Over, мониторы внутри мира
- Assets/_Project/Scripts/Tests/ - тестовые объекты для сцен (сборка JigsawGame.Testing)
- Assets/_Project/Prefabs/ - игрок, системы, лазеры, интерактивные объекты, UI
- Assets/_Project/Data/ - ScriptableObject с настройками взаимодействия
- Assets/Resources/Systems.prefab - глобальные системы, создаются автоматически при запуске
- Assets/JigSawInputActions.inputactions - схема управления (Input System)
- Documentation/ - документация, в том числе карта зависимостей скриптов
Документация:
- Documentation/about.md - об игре
- Documentation/install.md - установка и запуск
- Documentation/architecture.md - архитектура
- Documentation/data_schema.md - настройки взаимодействия
- Documentation/guide.md - руководство игрока
- Documentation/faq.md - частые вопросы
- Documentation/script-dependencies.html - карта зависимостей скриптов
- CHANGELOG.md - журнал изменений
Лицензия: MIT

Структура ответа строго такая, заголовки дословно:
# JigsawGame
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
