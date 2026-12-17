```csharp
using UnityEngine;

namespace JigsawGame.Gameplay.Lasers
{
    /// <summary>
    /// Контракт для объектов, которые реагируют на попадание лазерного луча
    /// и могут изменить его дальнейший путь (например, отразить или перенаправить).
    /// </summary>
    public interface ILaserInteractable
    {
        /// <summary>
        /// Обрабатывает попадание луча в объект и задаёт параметры следующего участка луча.
        /// </summary>
        /// <param name="position">
        /// Точка, из которой продолжится луч. Объект может переопределить её,
        /// например перенести луч к своему выходу.
        /// </param>
        /// <param name="direction">
        /// Направление следующего участка луча. Объект может изменить его, например отразить.
        /// </param>
        /// <param name="hit">Данные о попадании луча в коллайдер этого объекта.</param>
        /// <returns>
        /// <c>true</c>, если луч должен продолжиться с новыми позицией и направлением;
        /// <c>false</c>, если луч на этом объекте обрывается.
        /// </returns>
        bool ProcessLaser(ref Vector3 position, ref Vector3 direction, RaycastHit hit);
    }
/// <summary>
/// Лазерный излучатель. Каждый кадр рассчитывает путь луча с учётом объектов,
/// реализующих <see cref="ILaserInteractable"/>, отображает его через <see cref="LineRenderer"/>
/// и ставит маркер конечной точки, по которому <c>LaserReceiver</c> определяет попадание.
/// </summary>
/// <remarks>
/// Требует компонент <see cref="LineRenderer"/> на том же объекте.
/// Луч испускается из позиции объекта в направлении его оси <c>forward</c>.
/// </remarks>
public class Laser : MonoBehaviour
{
    /// <summary>
    /// Префаб маркера конца луча. При старте заменяется созданным экземпляром,
    /// который затем перемещается в последнюю точку луча. Маркер должен иметь
    /// триггер-коллайдер с тегом <c>LaserEndPoint</c>, чтобы его распознавал <c>LaserReceiver</c>.
    /// </summary>
    public Transform endPoint;
    /// <summary>
    /// Маска слоёв, с которыми сталкивается луч при трассировке.
    /// Объекты на слоях вне маски луч проходит насквозь.
    /// </summary>
    public LayerMask laserIgnoreMask;
    /// <summary>
    /// Ограничение на число участков луча (отражений и перенаправлений).
    /// Защищает от бесконечных циклов между зеркалами и задаёт размер буфера точек пути.
    /// </summary>
    public int maxReflections = 10;
    /// <summary>
    /// Максимальная длина одного участка луча, в мировых единицах.
    /// </summary>
    public float maxDistance = 1000f;

    private LineRenderer _lr;
    private Vector3[] _positions;
    private Vector3 _finalPos; // считаем последнюю точку
    private int _currentPositions;
    
    // Start is called once before the first execution of Update after the MonoBehaviour is created
    /// <summary>
    /// Получает <see cref="LineRenderer"/>, выделяет буфер точек пути
    /// и создаёт экземпляр маркера конца луча.
    /// </summary>
    private void Start()
    {
        _lr = GetComponent<LineRenderer>();
        _positions = new Vector3[maxReflections+1]; // +1 для начальной точки
        endPoint = Instantiate(endPoint, transform.position, Quaternion.identity);
    }

    // Update is called once per frame
    /// <summary>
    /// Пересчитывает и перерисовывает луч каждый кадр. Выполняется в <c>LateUpdate</c>,
    /// чтобы учесть перемещения излучателя и отражающих объектов, сделанные в <c>Update</c>.
    /// </summary>
    private void LateUpdate()
    {
        _lr.SetPosition(0, transform.position);
        CalculateLaserPath();
        UpdateLineRenderer();
        UpdateEndPoint();
    }

    /// <summary>
    /// Трассирует луч от излучателя и заполняет буфер точек пути.
    /// На каждом попадании передаёт управление <see cref="ILaserInteractable"/>,
    /// который решает, куда и продолжать ли луч. Если объект не взаимодействует
    /// с лазером, луч на нём останавливается.
    /// </summary>
    private void CalculateLaserPath()
    {
        _currentPositions = 1;
        var currentPosition = transform.position;
        var currentDirection = transform.forward;
        for (var i = 1; i < maxReflections; i++)
        {
            if (Physics.Raycast(currentPosition, currentDirection, out var hit, maxDistance, laserIgnoreMask))
            {
                _positions[_currentPositions] = hit.point;
                _currentPositions++;
                /*if (hit.collider.CompareTag("Reflect"))
                {
                    currentDirection = Vector3.Reflect(currentDirection, hit.normal);
                    currentPosition = hit.point + currentDirection * 0.001f; // избегаем самопересечения
                }

                if (hit.collider.CompareTag("Retract"))
                {
                    if (hit.collider.TryGetComponent(out LaserRetract retract))
                    {
                        retract.StartLaser();
                    }
                }*/
                if (hit.collider.TryGetComponent(out ILaserInteractable laserInteractable))
                {
                    var shouldContinue = laserInteractable.ProcessLaser(ref currentPosition, ref currentDirection, hit);
                    currentPosition += currentDirection * 0.001f;
                    if (!shouldContinue) break;
                }
                else break;
            }
            else
            {
                _positions[_currentPositions] = currentDirection * maxDistance;
                break;
            }
        }
    }
    /// <summary>
    /// Передаёт рассчитанные точки пути в <see cref="LineRenderer"/>.
    /// Нулевая точка (позиция излучателя) задаётся отдельно в <see cref="LateUpdate"/>.
    /// </summary>
    private void UpdateLineRenderer()
    {
        _lr.positionCount = _currentPositions;
        for (var i = 1; i < _currentPositions; i++)
            _lr.SetPosition(i, _positions[i]);
    }
    /// <summary>
    /// Перемещает маркер конца луча в последнюю точку пути, чтобы приёмники
    /// могли обнаружить попадание. Если луч ни во что не попал, маркер
    /// уносится на максимальную дальность вдоль направления излучателя.
    /// </summary>
    private void UpdateEndPoint()
    {
        if (_currentPositions > 1)
        {
            endPoint.position = _positions[_currentPositions-1];
            return; 
        }
        endPoint.position = transform.forward * maxDistance;
    }
}
}
```
