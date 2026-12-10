```csharp
using System.Collections.Generic;
using UnityEngine;

/// <summary>
/// Трассировка лазерного луча по уровню. Вызывается излучателем после каждого
/// поворота зеркала; найденные точки излома передаются на отрисовку.
/// </summary>
public static class BeamTracer
{
    /// <summary>
    /// Предельное число отражений одного луча. Защищает от бесконечного
    /// зацикливания луча между зеркалами.
    /// </summary>
    public const int MaxBounces = 32;

    /// <summary>
    /// Максимальная длина одного отрезка луча в мировых единицах. Если на этом
    /// расстоянии препятствий нет, луч считается ушедшим за пределы уровня.
    /// </summary>
    public const float MaxDistance = 100f;

    /// <summary>
    /// Строит ломаную пути луча от излучателя с учётом отражений от объектов,
    /// реагирующих на луч.
    /// </summary>
    /// <param name="origin">Точка, из которой выходит луч.</param>
    /// <param name="direction">Начальное направление луча (нормализованный вектор).</param>
    /// <param name="mask">Слои, с которыми может столкнуться луч.</param>
    /// <param name="hits">Список, в который добавляются все объекты, затронутые лучом,
    /// например для проверки освещённости приёмников.</param>
    /// <returns>Точки ломаной луча: начало, точки попаданий и конечная точка.</returns>
    public static List<Vector3> Trace(Vector3 origin, Vector3 direction, LayerMask mask, List<IBeamInteractable> hits)
    {
        var points = new List<Vector3> { origin };
        for (int i = 0; i < MaxBounces; i++)
        {
            if (!Physics.Raycast(origin, direction, out RaycastHit hit, MaxDistance, mask))
            {
                points.Add(origin + direction * MaxDistance);
                break;
            }
            points.Add(hit.point);
            var target = hit.collider.GetComponent<IBeamInteractable>();
            if (target == null)
                break;
            hits.Add(target);
            if (!target.TryReflect(direction, hit.normal, out Vector3 reflected))
                break;
            origin = hit.point + reflected * 0.001f;
            direction = reflected;
        }
        return points;
    }

    /// <summary>
    /// Вычисляет направление луча после отражения от поверхности по закону
    /// «угол падения равен углу отражения».
    /// </summary>
    /// <param name="direction">Направление падающего луча.</param>
    /// <param name="normal">Нормаль к отражающей поверхности в точке попадания.</param>
    /// <returns>Нормализованное направление отражённого луча.</returns>
    public static Vector3 Reflect(Vector3 direction, Vector3 normal)
    {
        return Vector3.Reflect(direction, normal).normalized;
    }
}
```
