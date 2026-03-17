class Beam:
    """ Базовый класс для всех типов балок. """

    def __init__(self, L: float, E: float, I: float) -> None:
        self.L = L  # Длина балки (m)
        self.E = E * 1e9  # Модуль упругости (GPa -> Pa)
        self.I = I  # Момент инерции сечения (m^4)
        self.EIx = self.E * self.I  # Изгибная жесткость (N*m^2)

    def calculate_reactions(self, loads: list) -> dict:
        """ Метод для вычисления реакций опор. Должен быть переопределен. """
        raise NotImplementedError("Метод calculate_reactions должен быть реализован в подклассе.")


# --- Типы балок ---

class SimplySupportedBeam(Beam):
    """ Шарнирно-опертая балка (статически определимая) """

    def calculate_reactions(self, loads: list) -> dict:
        from .loads import PointLoad

        Ra, Rb = 0.0, 0.0
        L = self.L

        for load in loads:
            if isinstance(load, PointLoad):
                Ra += load.P * (L - load.a) / L
                Rb += load.P * load.a / L

        return {"RA": Ra, "RB": Rb}


class FixedFixedBeam(Beam):
    """ Балка с двумя защемлениями (статически неопределимая) """

    def calculate_reactions(self, loads: list) -> dict:
        from .loads import PointLoad

        Ma, Mb, Ra, sum_P = 0.0, 0.0, 0.0, 0.0
        L = self.L

        for load in loads:
            if isinstance(load, PointLoad):
                a = load.a
                P = load.P
                sum_P += P

                Ma += P * a * (L - a) ** 2 / L ** 2
                Mb += P * a ** 2 * (L - a) / L ** 2
                Ra += P * (L - a) ** 2 * (L + 2 * a) / L ** 3

        Rb = sum_P - Ra
        return {"MA": Ma, "MB": Mb, "RA": Ra, "RB": Rb}


class CantileverBeam(Beam):
    """ Консольная балка (защемление слева, свободный край справа) """

    def calculate_reactions(self, loads: list) -> dict:
        from .loads import PointLoad

        Ra, Ma = 0.0, 0.0

        for load in loads:
            if isinstance(load, PointLoad):
                Ra += load.P
                Ma += load.P * load.a  # Момент в заделке, уравновешивающий силу

        return {"RA": Ra, "MA": Ma}