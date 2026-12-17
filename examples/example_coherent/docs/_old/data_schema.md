## Назначение файла

`Assets/_Project/Data/Interaction Settings.asset` хранит настройки взаимодействия игрока с предметами (InteractionSettings): на каком расстоянии замечается объект, где предмет держится в руках, когда он выпадает и насколько сильным может быть бросок. Меняя эти значения, дизайнер уровней настраивает ощущение от переноски и броска без правки кода.

## Поля

| Поле                | Тип     | Обязательное | Описание                                                                                                  |
|---------------------|---------|--------------|-----------------------------------------------------------------------------------------------------------|
| interactionDistance | number  | да           | Дистанция, на которой InteractionScanner замечает объект, в метрах; не меньше 0, по умолчанию 3           |
| minDistanceModifier | number  | да           | Множитель к holdDistance для ближайшего положения переносимого предмета; не меньше 0, по умолчанию 0.7    |
| maxDistanceModifier | number  | да           | Множитель к holdDistance для дальнего положения предмета; не меньше minDistanceModifier, по умолчанию 1.5 |
| maxCarryDistance    | number  | да           | Если предмет оказался дальше от игрока, он выпадает из рук, в метрах; не меньше 0, по умолчанию 6         |
| holdDistance        | number  | да           | Расстояние от камеры до предмета при переноске и осмотре, в метрах; не меньше 0, по умолчанию 1           |
| carryLayer          | integer | да           | Слой Unity, на который переводится переносимый предмет; от 0 до 31, по умолчанию 12                       |
| maxThrowingHoldTime | number  | да           | Сколько секунд держать Q, чтобы набрать полную силу броска; не меньше 0, по умолчанию 1                   |
| maxThrowPower       | number  | да           | Сила броска при полном заряде (импульс); не меньше 0, по умолчанию 200                                    |

Перечислений нет. Условие "maxDistanceModifier не меньше minDistanceModifier" сравнивает два поля и в JSON Schema не выражается: его проверяет сам дизайнер.

## JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "InteractionSettings",
  "description": "Настройки взаимодействия игрока с предметами",
  "type": "object",
  "properties": {
    "interactionDistance": {"type": "number", "minimum": 0, "default": 3},
    "minDistanceModifier": {"type": "number", "minimum": 0, "default": 0.7},
    "maxDistanceModifier": {"type": "number", "minimum": 0, "default": 1.5},
    "maxCarryDistance": {"type": "number", "minimum": 0, "default": 6},
    "holdDistance": {"type": "number", "minimum": 0, "default": 1},
    "carryLayer": {"type": "integer", "minimum": 0, "maximum": 31, "default": 12},
    "maxThrowingHoldTime": {"type": "number", "minimum": 0, "default": 1},
    "maxThrowPower": {"type": "number", "minimum": 0, "default": 200}
  },
  "required": [
    "interactionDistance", "minDistanceModifier", "maxDistanceModifier",
    "maxCarryDistance", "holdDistance", "carryLayer",
    "maxThrowingHoldTime", "maxThrowPower"
  ],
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
