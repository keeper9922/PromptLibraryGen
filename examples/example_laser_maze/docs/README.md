# Лазерный лабиринт

Логическая 3D-игра-головоломка на Unity, в которой игрок поворачивает зеркала и делители, чтобы направить лазерный луч во все приёмники уровня.

## Требования

- Windows 10/11 x64, 8 ГБ ОЗУ, видеокарта с поддержкой DirectX 11
- Unity Hub 3.x
- Unity 6000.0.32f1 с модулем Windows Build Support (IL2CPP)
- Git 2.40 или новее

## Быстрый старт

1. Клонируйте репозиторий:

   ```bash
   git clone https://github.com/<owner>/laser-maze.git
   ```

2. Откройте папку `laser-maze` в Unity Hub (Unity 6000.0.32f1).
3. Откройте сцену `Assets/Scenes/Boot.unity` и нажмите **Play**.

## Структура репозитория

```text
laser-maze/
├── Assets/
│   ├── Scenes/                  # сцены Boot, MainMenu, Game
│   ├── Scripts/
│   │   ├── Beam/                # LaserEmitter, BeamTracer, BeamRenderer, IBeamInteractable
│   │   ├── Objects/             # Mirror, BeamSplitter, Receiver
│   │   ├── Core/                # GameBootstrap, LevelLoader, LevelData, LevelGoal, SaveService, UndoStack
│   │   └── UI/                  # UIManager, MirrorSelector
│   ├── Prefabs/                 # префабы излучателя, зеркала, делителя, стены, приёмника
│   └── StreamingAssets/
│       └── Levels/              # JSON-файлы уровней
└── docs/                        # документация
```

## Документация

- [Об игре](docs/about.md)
- [Установка и запуск](docs/install.md)
- [Архитектура](docs/architecture.md)
- [Формат уровней](docs/level_format.md)
- [Руководство игрока](docs/guide.md)
- [Частые вопросы](docs/faq.md)
- [Журнал изменений](CHANGELOG.md)

## Лицензия

MIT
