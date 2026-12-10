## Системные требования

- Платформа: Windows 10/11 x64.
- Windows 10/11 x64, 8 ГБ ОЗУ, видеокарта с поддержкой DirectX 11.
- Unity Hub 3.x.
- Unity `6000.3.18f1` (сборка под Windows на Mono входит в редактор, отдельный модуль IL2CPP не нужен).
- Git 2.40 или новее и Git LFS 3.x (модели, текстуры и аудио хранятся в LFS).
- Odin Inspector (платный ассет из Asset Store), в репозиторий не входит.

## Получение проекта

Исходный код: `https://github.com/keeper9922/jigsawgame.git`

1. Установить Unity Hub и через него Unity `6000.3.18f1`.
2. Установить Git LFS и один раз выполнить:
   ```
   git lfs install
   ```
3. Клонировать репозиторий:
   ```
   git clone https://github.com/keeper9922/jigsawgame.git
   ```

## Запуск в редакторе

4. В Unity Hub нажать Add → Add project from disk и выбрать папку `jigsawgame`.
5. Открыть проект и дождаться импорта ассетов и пакетов.
6. Открыть сцену `Assets/_Project/Scenes/MainMenu.unity`.
7. Нажать Play. Системный префаб `Resources/Systems.prefab` (TickSystem, ScoreManager, SpawnManager) создаётся автоматически до загрузки сцены.
8. Импортировать Odin Inspector через Package Manager → My Assets (ставится в `Assets/Plugins/Sirenix`).

## Сборка

Настройки сборки:
- Build Profile - Windows (`Assets/_Project/Settings/Build Profiles/New Windows Profile.asset`), архитектура x86_64.
- Scripting Backend - Mono.
- Scenes In Build - MainMenu, IntroLevel, LevelAfter, DeathScene (Level1 в списке, но выключена).
- Разрешение по умолчанию - 1024x768, Fullscreen Window.
- Render Pipeline - URP, ассет `Assets/_Project/Settings/PC_RPAsset.asset`.
- Active Input Handling - Both (Input System 1.19 и старый Input Manager).

Результат сборки: `Builds/Windows/JigsawGame.exe`.

## Типичные проблемы

- **Объекты пропадают, материалы розовые.** Без Git LFS вместо моделей и текстур скачиваются текстовые указатели. Выполнить `git lfs install` и `git lfs pull`.
- **Ошибка компиляции в `Laser.cs` (строка 57).** Скрипт ссылается на тип `LaserRetract`, которого нет в проекте. Добавить этот класс или убрать проверку.
- **Лишние записи в Build Settings.** Остались выключенные записи на несуществующие сцены `Assets/Room1.unity` и `ParticlePack/Scenes/Main Scene`. Удалить их, чтобы не путали.
- **Missing Script на объектах.** Odin Inspector исключён из репозитория (`.gitignore`). Установить Odin из Asset Store.
- **«The type or namespace name 'Sirenix' could not be found».** Не установлен Odin Inspector; импортировать его из Asset Store.
