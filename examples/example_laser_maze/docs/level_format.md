## Назначение файла

Файл `Assets/StreamingAssets/Levels/level_XX.json` описывает один уровень игры: размер поля, положение и направление излучателя, а также объекты на поле. Один файл соответствует одному уровню. Дизайнер уровней создаёт новый уровень, добавляя файл с очередным номером.

## Поля

| Поле | Тип | Обязательное | Описание |
|---|---|---|---|
| `id` | string | да | Уникальный идентификатор, формат `level_NN` |
| `title` | string | да | Название уровня |
| `order` | integer | да | Порядковый номер, от 1 |
| `grid` | object | да | Размер поля в клетках |
| `grid.width` | integer | да | Ширина поля, 3–20 |
| `grid.height` | integer | да | Высота поля, 3–20 |
| `emitter` | object | да | Излучатель |
| `emitter.x`, `emitter.z` | integer | да | Клетка излучателя |
| `emitter.direction` | enum | да | Направление луча: `north`, `east`, `south`, `west` |
| `objects` | array | да | Объекты на поле |
| `objects[].type` | enum | да | Тип: `mirror`, `splitter`, `receiver`, `wall` |
| `objects[].x`, `objects[].z` | integer | да | Клетка объекта |
| `objects[].angle` | integer | да | Угол поворота, кратен 15, от 0 до 345 |
| `objects[].locked` | boolean | да | `true` — игрок не может повернуть объект |
| `par_moves` | integer | да | Эталонное число поворотов для трёх звёзд |

## JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "level.schema.json",
  "title": "Уровень",
  "type": "object",
  "required": ["id", "title", "order", "grid", "emitter", "objects", "par_moves"],
  "additionalProperties": false,
  "properties": {
    "id": { "type": "string", "pattern": "^level_[0-9]{2}$" },
    "title": { "type": "string", "minLength": 1 },
    "order": { "type": "integer", "minimum": 1 },
    "grid": {
      "type": "object",
      "required": ["width", "height"],
      "additionalProperties": false,
      "properties": {
        "width": { "type": "integer", "minimum": 3, "maximum": 20 },
        "height": { "type": "integer", "minimum": 3, "maximum": 20 }
      }
    },
    "emitter": {
      "type": "object",
      "required": ["x", "z", "direction"],
      "additionalProperties": false,
      "properties": {
        "x": { "type": "integer" },
        "z": { "type": "integer" },
        "direction": { "enum": ["north", "east", "south", "west"] }
      }
    },
    "objects": {
      "type": "array",
      "items": {
        "type": "object",
        "required": ["type", "x", "z", "angle", "locked"],
        "additionalProperties": false,
        "properties": {
          "type": { "enum": ["mirror", "splitter", "receiver", "wall"] },
          "x": { "type": "integer" },
          "z": { "type": "integer" },
          "angle": { "type": "integer", "minimum": 0, "maximum": 345, "multipleOf": 15 },
          "locked": { "type": "boolean" }
        }
      }
    },
    "par_moves": { "type": "integer", "minimum": 0 }
  }
}
```

## Пример

```json
{
  "id": "level_03",
  "title": "Двойной поворот",
  "order": 3,
  "grid": {"width": 7, "height": 7},
  "emitter": {"x": 0, "z": 3, "direction": "east"},
  "objects": [
    {"type": "mirror", "x": 3, "z": 3, "angle": 45, "locked": false},
    {"type": "mirror", "x": 3, "z": 6, "angle": 0, "locked": false},
    {"type": "wall", "x": 5, "z": 3, "angle": 0, "locked": true},
    {"type": "receiver", "x": 6, "z": 6, "angle": 270, "locked": true}
  ],
  "par_moves": 4
}
```
