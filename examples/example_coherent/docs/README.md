# JigsawGame

JigsawGame — 3D-головоломка от первого лица на Unity. У игрока ограниченный запас энергии. Он переносит предметы и направляет лазерные лучи через отражатели к приёмникам, чтобы открыть путь на следующий уровень.

## Требования

- Windows 10/11 x64, 8 ГБ ОЗУ, видеокарта с поддержкой DirectX 11
- Unity Hub 3.x
- Unity 6000.3.18f1. Сборка под Windows на Mono входит в редактор, отдельный модуль IL2CPP не нужен.
- Git 2.40 или новее и Git LFS 3.x. В LFS хранятся модели, текстуры и аудио.
- Odin Inspector — платный ассет из Asset Store, в репозиторий не входит

## Быстрый старт

1. Установите Git LFS и выполните:

   ```bash
   git lfs install
   ```

2. Клонируйте репозиторий:

   ```bash
   git clone https://github.com/keeper9922/jigsawgame.git
   ```

3. Откройте папку `jigsawgame` в Unity Hub с версией редактора Unity 6000.3.18f1.
4. Импортируйте Odin Inspector из Asset Store (в репозиторий он не входит).
5. Откройте сцену `Assets/_Project/Scenes/MainMenu.unity` и нажмите Play.

## Структура репозитория

```text
jigsawgame/
├── Assets/
│   ├── _Project/
│   │   ├── Scenes/                  # Сцены MainMenu, IntroLevel, LevelAfter, DeathScene, Level1
│   │   ├── Scripts/
│   │   │   ├── Runtime/
│   │   │   │   ├── Core/            # Загрузка систем, тик, счёт, появление игрока, смена уровней, ввод (сборка JigsawGame.Runtime)
│   │   │   │   ├── Player/          # Контроллер от первого лица, камера, энергия, взаимодействие с предметами и бросок
│   │   │   │   ├── Interaction/     # Интерфейсы ICarryable, IInspectable, IInteractable и InteractionSettings
│   │   │   │   ├── Gameplay/        # Лазеры, зарядники энергии, кнопки, двери, переносимые объекты
│   │   │   │   └── UI/              # HUD энергии и броска, подсказки, экран Game Over, мониторы внутри мира
│   │   │   └── Tests/               # Тестовые объекты для сцен (сборка JigsawGame.Testing)
│   │   ├── Prefabs/                 # Игрок, системы, лазеры, интерактивные объекты, UI
│   │   └── Data/                    # ScriptableObject с настройками взаимодействия
│   ├── Resources/
│   │   └── Systems.prefab           # Глобальные системы, создаются автоматически при запуске
│   └── JigSawInputActions.inputactions  # Схема управления (Input System)
├── Documentation/                   # Документация, в том числе карта зависимостей скриптов
└── CHANGELOG.md                     # Журнал изменений
```

## Документация

- [Об игре](Documentation/about.md)
- [Установка и запуск](Documentation/install.md)
- [Архитектура](Documentation/architecture.md)
- [Настройки взаимодействия](Documentation/data_schema.md)
- [Руководство игрока](Documentation/guide.md)
- [Частые вопросы](Documentation/faq.md)
- [Карта зависимостей скриптов](Documentation/script-dependencies.html)
- [Журнал изменений](CHANGELOG.md)

## Лицензия

Проект распространяется по лицензии MIT.
