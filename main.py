from beamcalc.beam import SimplySupportedBeam, CantileverBeam, FixedFixedBeam
from beamcalc.loads import PointLoad
import numpy as np
import matplotlib.pyplot as plt

# 1. Задаем параметры
L = 10.0
x_points = np.linspace(0, L, 500) # Используем больше точек для плавного графика

# 2. Создаем балку (E = 200 ГПа, I = 0.0001 м^4)
beam = SimplySupportedBeam(L=L, E=200, I=0.0001)

# 3. Создаем нагрузки (две нагрузки --> проверка суперпозиции)
load1 = PointLoad(P=10, a=4.0)  # 10 кН на отметке 4 м
load2 = PointLoad(P=15, a=7.0)  # 15 кН на отметке 7 м
loads = [load1, load2]

# 4. Рассчитываем реакции опор
reactions = beam.calculate_reactions(loads)
print(f"Реакции опор: {reactions}")

# 5. Вычисляем и суммируем прогиб (суперпозиция)
total_y_values = np.zeros_like(x_points)

for load in loads:
    y_from_load = load.get_deflection_equation(beam, reactions, x_points)
    total_y_values += y_from_load

# 6. Визуализация
plt.figure(figsize=(10, 6))

y_mm = total_y_values * 1000 # Переводим в мм (прогиб в отрицательных координатах по оси Y)

plt.plot(x_points, y_mm, color='blue', linewidth=2)
plt.fill_between(x_points, 0, y_mm, color='blue', alpha=0.1) # Закрашиваем область прогиба
# plt.axhline(0, color='black', linewidth=1.5)  # Рисуем саму недеформированную балку

plt.title(f"Прогиб балки ({type(beam).__name__})")
plt.xlabel("Координата x (м)")
plt.ylabel("Прогиб y (мм)")
plt.grid(True, linestyle='--', alpha=0.7)

# Сохраняем и показываем
plt.savefig('assets/deflection.png')

# Вывод результатов
f_max = np.max(np.abs(y_mm))
print(f"Максимальный прогиб: {f_max:.2f} мм")