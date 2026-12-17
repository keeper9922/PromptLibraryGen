## Общая схема

```mermaid
flowchart LR
    subgraph Scenes["Сцены (порядок — список сцен сборки)"]
        MainMenu["MainMenu"]
        IntroLevel["IntroLevel"]
        LevelAfter["LevelAfter"]
        DeathScene["DeathScene"]
        Level1["Level1 (исключён из сборки)"]
    end

    subgraph Data["Источники данных"]
        SystemsPrefab[("Resources/Systems.prefab")]
        InteractionSettingsAsset[("Interaction Settings.asset")]
        InputActions[("JigSawInputActions.inputactions")]
    end

    subgraph Core["Core"]
        SystemsBootstrap["SystemsBootstrap"]
        TickSystem["TickSystem"]
        ScoreManager["ScoreManager"]
        SpawnManager["SpawnManager"]
        LevelLoader["LevelLoader"]
        MenuManager["MenuManager"]
    end

    subgraph Player["Player"]
        FPC["FirstPersonController"]
        CameraRotation["CameraRotation"]
        Energy["Energy"]
        EnergyCosts["EnergyDrain / SprintEnergyCost /<br/>CarryEnergyCost / PlayerDeath"]
    end

    subgraph Interaction["Player/Interaction + Interaction"]
        Interactor["Interactor"]
        Scanner["InteractionScanner"]
        States["IdleState / CarryState / InspectState"]
        Contracts["ICarryable / IInspectable / IInteractable"]
        InteractionSettings["InteractionSettings"]
    end

    subgraph Gameplay["Gameplay"]
        Laser["Laser"]
        ILaser["ILaserInteractable"]
        LaserMods["LaserReflect / LaserRedirect"]
        LaserReceiver["LaserReceiver"]
        Chargers["EnergyCharger и наследники"]
        Grabbable["GrabbableObject"]
        Puzzles["PhysicsButton / LaserDoorController /<br/>CarryPointCheckbox"]
    end

    subgraph UI["UI"]
        UIManager["UIManager"]
        HudViews["EnergyHudView / ThrowPowerView"]
        GameOverUI["GameOverUI"]
        Monitor["MonitorScreen ⇄ MonitorGraphicRaycaster"]
    end

    %% Сцены
    MainMenu --> MenuManager
    MenuManager -->|"по индексу сцены"| IntroLevel
    IntroLevel -->|"LevelLoader: buildIndex + 1"| LevelAfter
    DeathScene --> GameOverUI

    %% Core
    SystemsBootstrap -->|"до первой сцены, DontDestroyOnLoad"| SystemsPrefab
    SystemsPrefab --> ScoreManager
    SpawnManager --> ScoreManager
    SpawnManager --> Energy
    LevelLoader --> SpawnManager
    LevelLoader --> ScoreManager

    %% Player
    FPC --> InputActions
    CameraRotation --> InputActions
    CameraRotation --> FPC
    EnergyCosts --> Energy
    EnergyCosts --> FPC
    EnergyCosts --> Interactor
    EnergyCosts --> SpawnManager
    EnergyCosts --> ScoreManager
    EnergyCosts -.->|"Depleted"| DeathScene

    %% Interaction
    Interactor --> Scanner
    Interactor --> States
    Interactor --> InteractionSettings
    InteractionSettings -.-> InteractionSettingsAsset
    States --> Contracts
    Scanner --> Contracts
    Scanner --> UIManager

    %% Gameplay
    Laser --> ILaser
    LaserMods -.->|"реализуют"| ILaser
    Laser -.->|"триггер LaserEndPoint"| LaserReceiver
    LaserReceiver -.->|"UnityEvent (инспектор)"| Puzzles
    Grabbable -.->|"реализует"| Contracts
    Chargers --> Energy
    Chargers --> TickSystem
    Chargers --> Contracts

    %% UI
    HudViews --> Energy
    HudViews --> EnergyCosts
    HudViews --> Interactor
    GameOverUI --> ScoreManager
```

Сплошная стрелка показывает зависимость в коде, пунктирная — связь через событие, интерфейс, триггер или инспектор. Сцена Level1 из сборки исключена, поэтому связей у неё нет.

## Модули

| Модуль | Назначение | Зависит от |
|---|---|---|
| SystemsBootstrap (Core) | До загрузки первой сцены создаёт `Resources/Systems.prefab` и помечает его `DontDestroyOnLoad` | — (в коде зависимостей нет) |
| TickSystem (Core) | Глобальный тик: `OnTick` раз в 0,2 с, `OnTick5` раз в 1 с | — |
| ScoreManager (Core) | Синглтон счёта уровня и общего счёта, начисляет бонус за оставшуюся энергию | — |
| SpawnManager (Core) | Синглтон, создаёт игрока на Spawnpoint и завершает уровень | ScoreManager, Spawnpoint, Energy |
| LevelLoader (Core) | Переход между сценами с анимацией, следующая сцена — `buildIndex + 1` | SpawnManager, ScoreManager |
| MenuManager (сцена MainMenu) | Запускает уровень по индексу сцены | [нет данных] |
| FirstPersonController (Player) | Движение, прыжок и спринт от первого лица | JigSawInputActions, SingletonCharacter |
| CameraRotation (Player) | Обзор мышью и наклон камеры | JigSawInputActions, FirstPersonController, SingletonCharacter |
| Energy (Player/Energy) | Запас энергии игрока, события `Changed` и `Depleted` | — |
| EnergyDrain, SprintEnergyCost, CarryEnergyCost, PlayerDeath (Player/Energy) | Расход энергии и смерть при её обнулении | Energy, FirstPersonController, Interactor, SpawnManager, ScoreManager |
| Interactor (Player/Interaction) | Машина состояний взаимодействия | InteractionContext, InteractionScanner, IInteractionState, InteractionSettings |
| IdleState, CarryState, InspectState (Player/Interaction/States) | Состояния «свободен», «несёт объект», «осматривает объект» | InteractionContext, ICarryable, IInspectable, IInteractable, ThrowCharger, TrajectoryPredictor |
| InteractionScanner (Player/Interaction) | Луч из камеры находит объект под прицелом и показывает подсказку | IInteractable, UIManager, OnHoverInfo |
| ICarryable, IInspectable, IInteractable, InteractionSettings (Interaction) | Контракты объектов и ScriptableObject с настройками | — |
| Laser (Gameplay/Lasers) | Строит луч через `Physics.Raycast` с ограничением числа отражений и рисует его LineRenderer'ом; объявляет `ILaserInteractable` | [нет данных] |
| LaserReflect, LaserRedirect (Gameplay/Lasers) | Отражают и перенаправляют луч | ILaserInteractable (реализуют) |
| LaserReceiver (Gameplay/Lasers) | Срабатывает от триггера на точке попадания луча (тег `LaserEndPoint`) и вызывает UnityEvent | Двери (связь через инспектор) |
| EnergyCharger и наследники (Gameplay/Chargers) | Зарядка энергии: мгновенная, постепенная и интерактивная | Energy, TickSystem, IInteractable |
| GrabbableObject (Gameplay/Puzzles) | Переносимый объект | ICarryable (реализует) |
| PhysicsButton, LaserDoorController, CarryPointCheckbox (Gameplay/Puzzles) | Физические кнопки, двери и точки установки объектов | [нет данных] |
| UIManager, EnergyHudView, ThrowPowerView, GameOverUI (UI) | Подсказки, HUD энергии, шкала силы броска, экран счёта | Energy, EnergyDrain, Interactor, ScoreManager |
| MonitorScreen, MonitorGraphicRaycaster (UI/Diegetic) | UI на мониторах внутри мира, клики обрабатываются лучами из камеры | Друг от друга |

Сборка: весь код собран в `JigsawGame.Runtime` (пакеты Input System, Cinemachine, TextMeshPro, UGUI, URP). Версия Unity — 6000.3.18f1.

## Поток данных

1. **Инициализация.** До загрузки первой сцены SystemsBootstrap создаёт `Resources/Systems.prefab` и помечает его `DontDestroyOnLoad`. На этом префабе живёт ScoreManager, поэтому счёт сохраняется между сценами (только в памяти).
2. **Меню.** В сцене MainMenu MenuManager загружает уровень по индексу сцены. Первым уровнем по описанию идёт IntroLevel.
3. **Появление игрока.** SpawnManager создаёт игрока на Spawnpoint. FirstPersonController и CameraRotation читают ввод по схеме `JigSawInputActions.inputactions`.
4. **Энергия.** TickSystem раз в 0,2 с вызывает `OnTick`. По тику EnergyDrain уменьшает Energy, а SprintEnergyCost и CarryEnergyCost добавляют расход, пока игрок бежит или несёт объект. Событие `Energy.Changed` обновляет EnergyHudView.
5. **Взаимодействие.** InteractionScanner пускает луч из камеры, находит `IInteractable` под прицелом и через UIManager показывает подсказку. Interactor с параметрами из `Interaction Settings.asset` переключает состояния: IdleState → CarryState (`ICarryable`, например GrabbableObject) или InspectState (`IInspectable`). Бросок из CarryState идёт через ThrowCharger и TrajectoryPredictor, силу броска показывает ThrowPowerView.
6. **Подзарядка.** Через `IInteractable` и тик TickSystem EnergyCharger и его наследники пополняют Energy (мгновенно, постепенно или по взаимодействию).
7. **Лазерная головоломка.** В `LateUpdate` каждого кадра Laser пересчитывает луч (не больше 10 отражений, дальность до 1000). Объекты с `ILaserInteractable` (LaserReflect, LaserRedirect) меняют его путь. Игрок переносит объекты и ставит их на CarryPointCheckbox, нажимает PhysicsButton. Когда точка попадания с тегом `LaserEndPoint` входит в триггер LaserReceiver, тот вызывает UnityEvent, а LaserDoorController открывает дверь.
8. **Завершение уровня.** SpawnManager завершает уровень, ScoreManager записывает счёт уровня, начисляет бонус за оставшуюся энергию и добавляет итог к общему счёту. Что именно запускает завершение (триггер, зона, событие): [нет данных].
9. **Переход.** LevelLoader проигрывает анимацию перехода и загружает сцену `buildIndex + 1`, то есть LevelAfter.
10. **Победа.** Условие окончательной победы и экран после LevelAfter: [нет данных].
11. **Ветка поражения.** Если энергия обнулилась, Energy вызывает `Depleted`, PlayerDeath обрабатывает смерть, загружается DeathScene, и GameOverUI показывает счёт из ScoreManager.

## Ограничения и принятые решения

- **Каждый уровень — отдельная сцена.** Следующая сцена загружается по `buildIndex + 1`, поэтому порядок уровней задаёт только список сцен сборки (`Assets/_Project/Scenes`). Новый уровень нужно вставить в список на правильную позицию. Level1 сейчас из сборки исключён.
- **Глобальные системы в единственном экземпляре.** Их создаёт SystemsBootstrap до загрузки сцены. Дублировать эти системы в сценах нельзя.
- **Хранение только в памяти.** Счёт и энергия не пишутся на диск, сервера и базы данных нет. После перезапуска игры прогресс теряется.
- **Лазер.** Луч пересчитывается каждый кадр в `LateUpdate`, на один луч приходится не больше `maxReflections = 10` отражений, дальность `maxDistance = 1000`.
- **Расширение лазерной механики.** Объект, меняющий путь луча, должен реализовать `ILaserInteractable`. Приёмник срабатывает по триггеру с тегом `LaserEndPoint`, его связь с дверьми настраивается в инспекторе через UnityEvent.
- **Контракты взаимодействия.** Игрок работает с объектами только через `ICarryable`, `IInspectable` и `IInteractable`. Новый интерактивный объект должен реализовать один из этих интерфейсов.
- **Периодическая логика.** Зарядку и расход энергии считает тик TickSystem (0,2 с), а не `Update`. Новую периодическую логику стоит подписывать на `OnTick` или `OnTick5`.
- **Одна сборка.** Весь игровой код лежит в `JigsawGame.Runtime` и использует Input System, Cinemachine, TextMeshPro, UGUI и URP.
- **Настройки и ввод.** Параметры взаимодействия хранятся в `Assets/_Project/Data/Interaction Settings.asset`, схема ввода — в `Assets/JigSawInputActions.inputactions`.
