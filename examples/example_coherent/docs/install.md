## Системные требования

- ОС: Windows 10/11 x64
- ОЗУ: 8 ГБ
- Видеокарта с поддержкой DirectX 11
- Unity Hub 3.x
- Unity 6000.3.18f1. Сборка под Windows на Mono входит в редактор, отдельный модуль IL2CPP не нужен.
- Git 2.40 или новее
- Git LFS 3.x. В LFS хранятся модели, текстуры и аудио.
- Odin Inspector — платный ассет из Asset Store. В репозиторий не входит.

## Получение проекта

1. Установите Unity Hub, затем через него установите Unity 6000.3.18f1.
2. Установите Git LFS и один раз выполните:
   ```bash
   git lfs install
   ```
3. Клонируйте репозиторий:
   ```bash
   git clone https://github.com/keeper9922/jigsawgame.git
   ```
4. В Unity Hub нажмите **Add → Add project from disk** и выберите папку `jigsawgame`.

## Запуск в редакторе

> **Важно:** Odin Inspector не входит в репозиторий и импортируется только на шаге 8. До этого редактор может показывать ошибку компиляции `The type or namespace name 'Sirenix' could not be found` и Missing Script на объектах, которые используют Odin. Подробнее см. раздел «Типичные проблемы».

5. Откройте проект и дождитесь, пока импортируются ассеты и пакеты.
6. Откройте сцену `Assets/_Project/Scenes/MainMenu.unity`.
7. Нажмите **Play**. Системный префаб `Resources/Systems.prefab` (TickSystem, ScoreManager, SpawnManager) создаётся автоматически до загрузки сцены.
8. Импортируйте Odin Inspector через **Package Manager → My Assets**. Он устанавливается в `Assets/Plugins/Sirenix`.

## Сборка

Настройки сборки:

- **Build Profile:** Windows (`Assets/_Project/Settings/Build Profiles/New Windows Profile.asset`), архитектура x86_64
- **Scripting Backend:** Mono
- **Scenes In Build:** MainMenu, IntroLevel, LevelAfter, DeathScene. Сцена Level1 есть в списке, но выключена.
- **Разрешение по умолчанию:** 1024x768, Fullscreen Window
- **Render Pipeline:** URP, ассет `Assets/_Project/Settings/PC_RPAsset.asset`
- **Active Input Handling:** Both (Input System 1.19 и старый Input Manager)

Результат сборки: `Builds/Windows/JigsawGame.exe`

## Типичные проблемы

- **Объекты пропали, материалы розовые.** Git LFS не установлен, и вместо моделей и текстур скачались текстовые указатели. Выполните:
  ```bash
  git lfs install
  git lfs pull
  ```
- **Ошибка компиляции в `Laser.cs`.** В строке 57 файл ссылается на тип `LaserRetract`, которого нет в проекте. Если редактор показывает ошибку компиляции, добавьте этот класс или уберите проверку.
- **Лишние записи в Build Settings.** Там остались выключенные записи на сцены, которых не существует: `Assets/Room1.unity` и `ParticlePack/Scenes/Main Scene`. Удалите их, чтобы не путаться.
- **Missing Script на объектах.** Odin Inspector исключён из репозитория через `.gitignore`. Если он был установлен локально, на объектах, которые его используют, появится Missing Script. Установите Odin из Asset Store.
- **Ошибка компиляции `The type or namespace name 'Sirenix' could not be found`.** Не установлен Odin Inspector. Импортируйте его из Asset Store.
