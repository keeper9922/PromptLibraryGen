```csharp
using UnityEngine;

namespace JigsawGame.Gameplay.Lasers
{
    /// <summary>
    /// Контракт объекта, который может изменить путь лазерного луча при попадании
    /// (отражатель, перенаправитель и т. п.).
    /// </summary>
    public interface ILaserInteractable
    {
        /// <summary>
        /// Обрабатывает попадание луча: может сдвинуть точку, из которой луч пойдёт дальше,
        /// и изменить его направление.
        /// </summary>
        /// <param name="position">Текущая точка луча; объект может заменить её новой точкой выхода.</param>
        /// <param name="direction">Текущее направление луча; объект может заменить его новым направлением.</param>
        /// <param name="hit">Данные о попадании луча в этот объект: точка, нормаль, коллайдер.</param>
        /// <returns><c>true</c>, если луч должен продолжиться дальше; <c>false</c>, если он на этом объекте заканчивается.</returns>
        bool ProcessLaser(ref Vector3 position, ref Vector3 direction, RaycastHit hit);
    }
/// <summary>
/// Лазерный излучатель: каждый кадр строит путь луча с отражениями, рисует его
/// и ставит в конец луча точку, по которой приёмники узнают о попадании.
/// </summary>
public class Laser : MonoBehaviour
{
    /// <summary>
    /// Объект в конце луча (тег LaserEndPoint); по нему LaserReceiver определяет попадание.
    /// При старте заменяется своей копией в сцене.
    /// </summary>
    public Transform endPoint;
    /// <summary>
    /// Слои, с которыми луч сталкивается при трассировке.
    /// </summary>
    public LayerMask laserIgnoreMask;
    /// <summary>
    /// Предел числа точек пути луча: защищает от бесконечных отражений между объектами.
    /// </summary>
    public int maxReflections = 10;
    /// <summary>
    /// Максимальная длина одного отрезка луча, в метрах.
    /// </summary>
    public float maxDistance = 1000f;

    private LineRenderer _lr;
    private Vector3[] _positions;
    private Vector3 _finalPos; // считаем последнюю точку
    private int _currentPositions;
    
    // Start is called once before the first execution of Update after the MonoBehaviour is created
    /// <summary>
    /// Получает LineRenderer, выделяет буфер точек пути и создаёт экземпляр конечной точки луча.
    /// </summary>
    private void Start()
    {
        _lr = GetComponent<LineRenderer>();
        _positions = new Vector3[maxReflections+1]; // +1 для начальной точки
        endPoint = Instantiate(endPoint, transform.position, Quaternion.identity);
    }

    // Update is called once per frame
    /// <summary>
    /// Пересчитывает луч после того, как все объекты сдвинулись за кадр,
    /// чтобы луч не отставал от перенесённых или повёрнутых предметов.
    /// </summary>
    private void LateUpdate()
    {
        _lr.SetPosition(0, transform.position);
        CalculateLaserPath();
        UpdateLineRenderer();
        UpdateEndPoint();
    }

    /// <summary>
    /// Трассирует луч от излучателя и заполняет буфер точек. На каждом попадании
    /// передаёт управление объекту с <see cref="ILaserInteractable"/>; любой другой объект луч останавливает.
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
    /// Передаёт рассчитанные точки пути в LineRenderer, чтобы луч был виден в сцене.
    /// </summary>
    private void UpdateLineRenderer()
    {
        _lr.positionCount = _currentPositions;
        for (var i = 1; i < _currentPositions; i++)
            _lr.SetPosition(i, _positions[i]);
    }
    /// <summary>
    /// Переносит конечную точку в последнее попадание луча, а если попаданий не было, отправляет её вдаль по направлению излучателя.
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
