## Общая схема

```mermaid
flowchart LR
    subgraph Сцены
        MainMenu --> IntroLevel --> LevelAfter
        IntroLevel --> DeathScene
        LevelAfter --> DeathScene
    end

    subgraph Core
        SystemsBootstrap --> Systems[Resources/Systems.prefab]
        Systems --> TickSystem
        Systems --> ScoreManager
        Systems --> SpawnManager
        SpawnManager --> ScoreManager
        LevelLoader --> SpawnManager
        LevelLoader --> ScoreManager
    end

    subgraph Player
        FirstPersonController --> JigSawInputActions
        CameraRotation --> FirstPersonController
        Interactor --> InteractionScanner
        Interactor --> States[IdleState / CarryState / InspectState]
        Interactor --> InteractionSettings
        EnergyCosts[EnergyDrain / SprintEnergyCost / CarryEnergyCost / PlayerDeath] --> Energy
    end

    subgraph Gameplay
        Laser --> ILaserInteractable
        LaserReflect --> ILaserInteractable
        LaserRedirect --> ILaserInteractable
        Laser -.LaserEndPoint.-> LaserReceiver
        LaserReceiver --> LaserDoorController
        EnergyCharger --> Energy
        EnergyCharger --> TickSystem
        GrabbableObject --> ICarryable
    end

    subgraph UI
        EnergyHudView --> Energy
        GameOverUI --> ScoreManager
        ThrowPowerView --> Interactor
        InteractionScanner --> UIManager
    end

    SpawnManager --> Energy
    States --> ICarryable
    InteractionSettings --- Data[(Interaction Settings.asset)]
    LevelLoader --> LevelAfter
```

## Модули

| Модуль | Назначение | Зависит от |
|---|---|---|
| SystemsBootstrap (Core) | До загрузки первой сцены создаёт `Resources/Systems.prefab` и помечает его DontDestroyOnLoad | нет зависимостей в коде |
| TickSystem (Core) | Глобальный тик раз в 0,2 с (OnTick) и раз в 1 с (OnTick5) | нет |
| ScoreManager (Core) | Синглтон счёта уровня и общего счёта, бонус за оставшуюся энергию | нет |
| SpawnManager (Core) | Синглтон, создаёт игрока на Spawnpoint и завершает уровень | ScoreManager, Spawnpoint, Energy |
| LevelLoader (Core) | Переход между сценами с анимацией | SpawnManager, ScoreManager |
| FirstPersonController (Player) | Движение, прыжок и спринт от первого лица | JigSawInputActions, SingletonCharacter |
| CameraRotation (Player) | Обзор мышью и наклон камеры | JigSawInputActions, FirstPersonController, SingletonCharacter |
| Energy (Player/Energy) | Запас энергии игрока, события Changed и Depleted | нет |
| EnergyDrain, SprintEnergyCost, CarryEnergyCost, PlayerDeath (Player/Energy) | Расход энергии и смерть при обнулении | Energy, FirstPersonController, Interactor, SpawnManager, ScoreManager |
| Interactor (Player/Interaction) | Машина состояний взаимодействия | InteractionContext, InteractionScanner, IInteractionState, InteractionSettings |
| IdleState, CarryState, InspectState (Player/Interaction/States) | Состояния: свободен, несёт объект, осматривает объект | InteractionContext, ICarryable, IInspectable, IInteractable, ThrowCharger, TrajectoryPredictor |
| InteractionScanner (Player/Interaction) | Луч из камеры ищет объект под прицелом и показывает подсказку | IInteractable, UIManager, OnHoverInfo |
| ICarryable, IInspectable, IInteractable, InteractionSettings (Interaction) | Контракты объектов и ScriptableObject с настройками | нет |
| Laser (Gameplay/Lasers) | Луч через Physics.Raycast с ограничением числа отражений, отрисовка LineRenderer; объявляет ILaserInteractable | [нет данных] |
| LaserReflect, LaserRedirect (Gameplay/Lasers) | Отражение и перенаправление луча | реализуют ILaserInteractable |
| LaserReceiver (Gameplay/Lasers) | Триггер на точку попадания луча (тег LaserEndPoint), вызывает UnityEvent | связан с дверьми через инспектор |
| EnergyCharger и наследники (Gameplay/Chargers) | Мгновенная, постепенная и интерактивная зарядка энергии | Energy, TickSystem, IInteractable |
| GrabbableObject, PhysicsButton, LaserDoorController, CarryPointCheckbox (Gameplay/Puzzles) | Переносимые объекты, физические кнопки, двери и точки установки | GrabbableObject реализует ICarryable |
| UIManager, EnergyHudView, ThrowPowerView, GameOverUI (UI) | Подсказки, HUD энергии, шкала силы броска, экран счёта | Energy, EnergyDrain, Interactor, ScoreManager |
| MonitorScreen, MonitorGraphicRaycaster (UI/Diegetic) | UI на мониторах внутри мира, клики через лучи из камеры | друг от друга |

## Поток данных

1. При запуске, до загрузки первой сцены, SystemsBootstrap создаёт префаб Systems (TickSystem, ScoreManager, SpawnManager), который живёт между сценами.
2. В сцене MainMenu MenuManager запускает уровень по индексу сцены.
3. SpawnManager создаёт игрока на Spawnpoint. Energy задаёт запас энергии; EnergyDrain, SprintEnergyCost и CarryEnergyCost списывают её по тику TickSystem.
4. InteractionScanner находит объект под прицелом, UIManager показывает подсказку. Interactor переключает IdleState, CarryState и InspectState по настройкам из `Interaction Settings.asset`.
5. Laser каждый кадр в LateUpdate строит путь луча; LaserReflect и LaserRedirect меняют его направление. Точка попадания с тегом LaserEndPoint срабатывает в LaserReceiver, тот через UnityEvent открывает LaserDoorController.
6. EnergyCharger пополняет Energy. Если энергия обнулилась, PlayerDeath переводит игрока в DeathScene, где GameOverUI показывает счёт из ScoreManager.
7. На выходе с уровня SpawnManager завершает уровень, ScoreManager начисляет бонус за оставшуюся энергию, LevelLoader загружает следующую сцену (buildIndex + 1).

Счёт и энергия хранятся только в памяти; сохранений на диск, сервера и базы данных нет.

## Ограничения и принятые решения

- Каждый уровень - отдельная сцена, переход на следующую по buildIndex + 1.
- Глобальные системы существуют в единственном экземпляре и создаются SystemsBootstrap до загрузки сцены.
- Луч лазера пересчитывается каждый кадр в LateUpdate.
- Не более maxReflections = 10 отражений на луч, дальность maxDistance = 1000.
- Объекты, меняющие путь луча, реализуют ILaserInteractable; приёмники срабатывают по триггеру с тегом LaserEndPoint.
- Игрок взаимодействует с объектами только через ICarryable, IInspectable и IInteractable.
- Периодическая логика (зарядка, расход энергии) идёт через тик TickSystem (0,2 с), а не через Update.
- Весь игровой код - одна сборка JigsawGame.Runtime (Input System, Cinemachine, TextMeshPro, UGUI, URP).
