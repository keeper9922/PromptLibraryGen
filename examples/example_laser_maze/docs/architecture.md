## Общая схема

```mermaid
flowchart LR
    subgraph Scenes[Сцены]
        Boot --> MainMenu --> Game
    end
    Levels[(StreamingAssets/Levels/*.json)] --> LevelLoader
    Save[(save.json)] <--> SaveService

    Boot --> GameBootstrap --> SaveService
    Game --> LevelLoader --> LevelData
    LevelLoader --> LaserEmitter
    LaserEmitter --> BeamTracer --> IBeamInteractable
    IBeamInteractable --- Mirror
    IBeamInteractable --- BeamSplitter
    IBeamInteractable --- Receiver
    LaserEmitter --> BeamRenderer
    MirrorSelector --> Mirror
    MirrorSelector --> UndoStack
    Receiver --> LevelGoal --> UIManager
    UIManager --> SaveService
```

## Модули

| Модуль | Назначение | Зависит от |
|---|---|---|
| GameBootstrap | Инициализация сервисов при старте | SaveService |
| LevelLoader | Чтение JSON уровня и создание объектов из префабов | LevelData |
| LevelData | Сериализуемая модель уровня | - |
| LaserEmitter | Испускает луч и строит его путь | BeamTracer |
| BeamTracer | Трассировка луча через `Physics.Raycast` и `Vector3.Reflect` с ограничением числа отражений | IBeamInteractable |
| IBeamInteractable | Интерфейс объектов, реагирующих на луч | - |
| Mirror | Плоское зеркало | IBeamInteractable (реализует) |
| BeamSplitter | Делитель луча | IBeamInteractable (реализует) |
| Receiver | Приёмник, сообщает об освещении | IBeamInteractable (реализует) |
| BeamRenderer | Отрисовка пути луча через LineRenderer | LaserEmitter |
| MirrorSelector | Выбор зеркала мышью и поворот клавишами | Mirror, UndoStack |
| UndoStack | История поворотов для Ctrl+Z | [нет данных] |
| LevelGoal | Проверка, что освещены все приёмники | Receiver |
| SaveService | Чтение и запись `save.json` | [нет данных] |
| UIManager | Меню, пауза, экран победы | LevelGoal, SaveService |

## Поток данных

1. Сцена `Boot`: `GameBootstrap` инициализирует сервисы, `SaveService` читает `save.json` из `Application.persistentDataPath`. Затем происходит переход в `MainMenu`.
2. Игрок выбирает уровень, загружается общая сцена `Game`.
3. `LevelLoader` читает JSON-файл из `Assets/StreamingAssets/Levels/`, заполняет `LevelData` и создаёт объекты уровня из префабов.
4. `LaserEmitter` вызывает `BeamTracer`, который строит путь луча; `BeamRenderer` отрисовывает его.
5. Игрок выбирает зеркало через `MirrorSelector` и поворачивает его; поворот записывается в `UndoStack`.
6. После поворота луч пересчитывается: `BeamTracer` проходит объекты `IBeamInteractable`, `Receiver` сообщает об освещении.
7. `LevelGoal` проверяет, что освещены все приёмники, и передаёт победу в `UIManager`.
8. `UIManager` показывает экран победы, `SaveService` записывает прогресс в `save.json`.

## Ограничения и принятые решения

- Одна сцена `Game` для всех уровней: уровень строится из JSON во время выполнения.
- Луч пересчитывается только после поворота зеркала, а не каждый кадр.
- Не более 32 отражений на один луч, чтобы исключить зацикливание.
- Все объекты, реагирующие на луч, реализуют `IBeamInteractable`.
- Зеркала поворачиваются только вокруг вертикальной оси с шагом 15 градусов.
