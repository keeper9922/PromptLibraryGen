## Назначение файла

Файл `Assets/_Project/Data/Interaction Settings.asset` хранит настройки взаимодействия игрока с объектами (InteractionSettings). В нём задаются:

- дистанция, на которой `InteractionScanner` замечает объект;
- положение предмета в руках при переноске и осмотре;
- дистанция, после которой предмет выпадает из рук;
- слой Unity для переносимого предмета;
- параметры заряда и силы броска (клавиша Q).

Значения влияют на ощущение управления во всех уровнях, поэтому меняйте их осторожно. Перечислений в файле нет.

## Поля

| Поле | Тип | Обязательное | Описание |
|---|---|---|---|
| `interactionDistance` | number | Нет | Дистанция, на которой `InteractionScanner` замечает объект, в метрах. Не меньше 0. По умолчанию `3`. |
| `minDistanceModifier` | number | Нет | Множитель к `holdDistance` для ближайшего положения переносимого предмета. Не меньше 0. По умолчанию `0.7`. |
| `maxDistanceModifier` | number | Нет | Множитель к `holdDistance` для дальнего положения предмета. Не меньше `minDistanceModifier`. По умолчанию `1.5`. |
| `maxCarryDistance` | number | Нет | Если предмет оказался дальше этой дистанции от игрока, он выпадает из рук, в метрах. Не меньше 0. По умолчанию `6`. |
| `holdDistance` | number | Нет | Расстояние от камеры до предмета при переноске и осмотре, в метрах. Не меньше 0. По умолчанию `1`. |
| `carryLayer` | integer | Нет | Слой Unity, на который переводится переносимый предмет. От 0 до 31. По умолчанию `12`. |
| `maxThrowingHoldTime` | number | Нет | Сколько секунд держать Q, чтобы набрать полную силу броска. Не меньше 0. По умолчанию `1`. |
| `maxThrowPower` | number | Нет | Сила броска (импульс) при полном заряде. Не меньше 0. По умолчанию `200`. |

Правило «`maxDistanceModifier` не меньше `minDistanceModifier`» связывает два поля. В JSON Schema draft 2020-12 такое сравнение не записать, поэтому схема ниже его не проверяет. Следите за ним вручную.

## JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "InteractionSettings.schema.json",
  "title": "InteractionSettings",
  "description": "Настройки взаимодействия игрока с объектами (Assets/_Project/Data/Interaction Settings.asset).",
  "type": "object",
  "properties": {
    "interactionDistance": {
      "type": "number",
      "minimum": 0,
      "default": 3,
      "description": "Дистанция, на которой InteractionScanner замечает объект, в метрах."
    },
    "minDistanceModifier": {
      "type": "number",
      "minimum": 0,
      "default": 0.7,
      "description": "Множитель к holdDistance для ближайшего положения переносимого предмета."
    },
    "maxDistanceModifier": {
      "type": "number",
      "minimum": 0,
      "default": 1.5,
      "description": "Множитель к holdDistance для дальнего положения предмета. Должен быть не меньше minDistanceModifier (схемой не проверяется)."
    },
    "maxCarryDistance": {
      "type": "number",
      "minimum": 0,
      "default": 6,
      "description": "Если предмет оказался дальше от игрока, он выпадает из рук, в метрах."
    },
    "holdDistance": {
      "type": "number",
      "minimum": 0,
      "default": 1,
      "description": "Расстояние от камеры до предмета при переноске и осмотре, в метрах."
    },
    "carryLayer": {
      "type": "integer",
      "minimum": 0,
      "maximum": 31,
      "default": 12,
      "description": "Слой Unity, на который переводится переносимый предмет."
    },
    "maxThrowingHoldTime": {
      "type": "number",
      "minimum": 0,
      "default": 1,
      "description": "Сколько секунд держать Q, чтобы набрать полную силу броска."
    },
    "maxThrowPower": {
      "type": "number",
      "minimum": 0,
      "default": 200,
      "description": "Сила броска при полном заряде (импульс)."
    }
  },
  "additionalProperties": false
}
```

## Пример

```json
{
  "interactionDistance": 3,
  "minDistanceModifier": 0.7,
  "maxDistanceModifier": 1.5,
  "maxCarryDistance": 6,
  "holdDistance": 1,
  "carryLayer": 12,
  "maxThrowingHoldTime": 1,
  "maxThrowPower": 200
}
```
