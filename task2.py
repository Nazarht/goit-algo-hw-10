import matplotlib.pyplot as plt
import numpy as np
import scipy.integrate as spi
import math


# Визначення функції та межі інтегрування
def f(x):
    return x**2


def is_inside_area(a, b):
    return f(a) >= b


# test points
x_test = [0, 1, 2]
y_test = [0, 1, 4]

a_test = 1.8
b_test = 1.8

print(is_inside_area(a_test, b_test))

a = 0  # Нижня межа
b = 2  # Верхня межа

# Створення діапазону значень для x
x = np.linspace(-0.5, 2.5, 400)
y = f(x)

areas = []
for i in range(10):
    # генерація випадкових точок
    amount_of_points = 5000
    random_points = [
        np.random.uniform(a, b, amount_of_points),
        np.random.uniform(0, max(y) + 0.1, amount_of_points),
    ]

    # розділення точок на внутрішні та зовнішні
    random_points_inside = [[], []]
    random_points_outside = [[], []]

    for point in zip(random_points[0], random_points[1]):
        if is_inside_area(point[0], point[1]):
            random_points_inside[0].append(point[0])
            random_points_inside[1].append(point[1])
        else:
            random_points_outside[0].append(point[0])
            random_points_outside[1].append(point[1])

    area = (len(random_points_inside[0]) / len(random_points[0])) * ((b - a) * max(y))
    areas.append(area)

area = sum(areas) / len(areas)
real_area = spi.quad(f, a, b)[0]

# Створення графіка
fig, ax = plt.subplots()

# Малювання функції
ax.plot(x, y, "r", linewidth=2)

# ax.scatter(random_points[0], random_points[1], color='blue', s=10)
ax.scatter(random_points_inside[0], random_points_inside[1], color="green", s=1)
ax.scatter(random_points_outside[0], random_points_outside[1], color="red", s=1)
# Заповнення області під кривою
ix = np.linspace(a, b)
iy = f(ix)
ax.fill_between(ix, iy, color="gray", alpha=0.3)

# Налаштування графіка
ax.set_xlim([x[0], x[-1]])
ax.set_ylim([0, max(y) + 0.1])
ax.set_xlabel("x")
ax.set_ylabel("f(x)")

# Додавання меж інтегрування та назви графіка
ax.axvline(x=a, color="gray", linestyle="--")
ax.axvline(x=b, color="gray", linestyle="--")
ax.set_title(
    "Графік інтегрування f(x) = x^2 від "
    + str(a)
    + " до "
    + str(b)
    + "\nArea: "
    + str(area)
    + " Real area: "
    + str(real_area)
)
plt.grid()
plt.show()
