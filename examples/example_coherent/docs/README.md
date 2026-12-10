# JigsawGame

3D-головоломка от первого лица на Unity, в которой игрок с ограниченным запасом энергии переносит предметы и направляет лазерные лучи через отражатели к приёмникам, чтобы открыть путь к следующему уровню.

## Требования

- Windows 10/11 x64, 8 ГБ ОЗУ, видеокарта с поддержкой DirectX 11
- Unity Hub 3.x
- Unity 6000.3.18f1 (сборка под Windows на Mono входит в редактор, отдельный модуль IL2CPP не нужен)
- Git 2.40 или новее и Git LFS 3.x (модели, текстуры и аудио хранятся в LFS)
- Odin Inspector (платный ассет из Asset Store), в репозиторий не входит

## Быстрый старт

1. Установите Git LFS и выполните:
   ```
   git lfs install
   ```
2. Клонируйте репозиторий:
   ```
   git clone https://github.com/keeper9922/jigsawgame.git
   ```
3. Откройте папку `jigsawgame` в Unity Hub (Unity 6000.3.18f1).
4. Импортируйте Odin Inspector из Asset Store (в репозиторий не входит).
5. Откройте сцену `Assets/_Project/Scenes/MainMenu.unity` и нажмите Play.

## Структура репозитория

```text
jigsawgame/
├── Assets/
│   ├── _Project/
│   │   ├── Scenes/              # MainMenu, IntroLevel, LevelAfter, DeathScene, Level1
│   │   ├── Scripts/
│   │   │   ├── Runtime/
│   │   │   │   ├── Core/        # загрузка систем, тик, счёт, появление игрока, смена уровней, ввод (JigsawGame.Runtime)
│   │   │   │   ├── Player/      # контроллер от первого лица, камера, энергия, взаимодействие и бросок
│   │   │   │   ├── Interaction/ # ICarryable, IInspectable, IInteractable, InteractionSettings
│   │   │   │   ├── Gameplay/    # лазеры, зарядники энергии, кнопки, двери, переносимые объекты
│   │   │   │   └── UI/          # HUD энергии и броска, подсказки, Game Over, мониторы внутри мира
│   │   │   └── Tests/           # тестовые объекты для сцен (JigsawGame.Testing)
│   │   ├── Prefabs/             # игрок, системы, лазеры, интерактивные объекты, UI
│   │   └── Data/                # ScriptableObject с настройками взаимодействия
│   ├── Resources/
│   │   └── Systems.prefab       # глобальные системы, создаются автоматически при запуске
│   └── JigSawInputActions.inputactions  # схема управления (Input System)
└── Documentation/               # документация, в том числе карта зависимостей скриптов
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

MIT
