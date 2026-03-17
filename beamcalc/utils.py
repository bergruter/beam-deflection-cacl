import numpy as np


def macaulay(x: float | np.ndarray, a: float, n: int) -> float | np.ndarray:
    """
    Реализация функции Макколея для расчета прогибов.

    <x - a>^n = (x - a)^n, если x >= a
    <x - a>^n = 0, если x < a

    Параметры:
        x: Текущая координата или массив координат (для построения графика).
        a: Координата приложения нагрузки.
        n: Степень (обычно 0, 1, 2 или 3).
    """
    if n == 0:
        # Для нулевой степени: 1 если x >= a, иначе 0
        return np.where(x >= a, 1.0, 0.0)

    return np.maximum(0, x - a) ** n