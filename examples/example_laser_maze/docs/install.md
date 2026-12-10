## Системные требования

- Windows 10/11 x64, 8 ГБ ОЗУ, видеокарта с поддержкой DirectX 11
- Unity Hub 3.x
- Unity `6000.0.32f1` с модулем Windows Build Support (IL2CPP)
- Git 2.40 или новее

Целевая платформа сборки: Windows 10/11 x64.

## Получение проекта

1. Установите Unity Hub и через него Unity `6000.0.32f1` с модулем Windows Build Support (IL2CPP).
2. Клонируйте репозиторий:

   ```bash
   git clone https://github.com/<owner>/laser-maze.git
   ```

## Запуск в редакторе

1. В Unity Hub нажмите **Add → Add project from disk** и выберите папку `laser-maze`.
2. Откройте проект и дождитесь импорта ассетов и пакетов.
3. Откройте сцену `Assets/Scenes/Boot.unity`.
4. Нажмите **Play**.

## Сборка

Настройки сборки:

1. Build Profile — Windows, архитектура x86_64.
2. Scripting Backend — IL2CPP.
3. Scenes In Build — `Boot`, `MainMenu`, `Game`.
4. Разрешение по умолчанию — 1920x1080, Fullscreen Window.

Результат сборки: `Builds/Windows/LaserMaze.exe`.

## Типичные проблемы

| Проблема | Решение |
|---|---|
| Розовые материалы после открытия проекта | В **Project Settings → Graphics** не назначен URP Asset. Назначьте `Assets/Settings/URP-Default.asset`. |
| Ошибки Input System при первом запуске | Согласитесь на перезапуск редактора с новым бэкендом ввода. |
