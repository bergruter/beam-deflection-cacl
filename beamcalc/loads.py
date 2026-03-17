import numpy as np
from .utils import macaulay


class Load:
    """ Базовый класс для всех нагрузок. """

    def get_deflection_equation(self, beam, reactions: dict, x_array: np.ndarray) -> np.ndarray:
        raise NotImplementedError("Метод get_deflection_equation должен быть реализован в подклассе.")


class PointLoad(Load):
    """ Сосредоточенная сила P в точке a. """

    def __init__(self, P: float, a: float) -> None:
        self.P = P * 1e3  # Перевод kN -> N
        self.a = a  # Координата приложения силы (m)

    def get_deflection_equation(self, beam, reactions: dict, x_array: np.ndarray) -> np.ndarray:
        from .beam import SimplySupportedBeam, FixedFixedBeam, CantileverBeam

        P = self.P
        a = self.a
        L = beam.L
        EIx = beam.EIx

        if isinstance(beam, SimplySupportedBeam):
            Ra = reactions.get('RA', 0.0)

            # Константа интегрирования C1 (из условия y(L) = 0)
            C1 = (P * (L - a) ** 3 / 6 - Ra * L ** 3 / 6) / L

            # Массив прогибов
            y_array = (1 / EIx) * (
                    Ra * (x_array ** 3) / 6
                    - P * macaulay(x_array, a, 3) / 6
                    + C1 * x_array
            )
            return y_array

        elif isinstance(beam, FixedFixedBeam):
            Ma = reactions.get('MA', 0.0)
            Ra = reactions.get('RA', 0.0)

            # Для защемления с двух сторон C1 = 0 и C2 = 0
            y_array = (1 / EIx) * (
                    Ra * (x_array ** 3) / 6
                    - Ma * (x_array ** 2) / 2
                    - P * macaulay(x_array, a, 3) / 6
            )
            return y_array

        elif isinstance(beam, CantileverBeam):
            Ma = reactions.get('MA', 0.0)
            Ra = reactions.get('RA', 0.0)

            # Для консоли (жесткая заделка при x=0) C1 = 0 и C2 = 0
            y_array = (1 / EIx) * (
                    Ra * (x_array ** 3) / 6
                    - Ma * (x_array ** 2) / 2
                    - P * macaulay(x_array, a, 3) / 6
            )
            return y_array

        else:
            print(f"Ошибка: не реализована формула прогиба для {type(beam).__name__}.")
            return np.zeros_like(x_array)