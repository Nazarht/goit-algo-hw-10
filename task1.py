import pulp

# Ініціалізація моделі
model = pulp.LpProblem("Maximize Output", pulp.LpMaximize)

Lemonade = pulp.LpVariable("Lemonade", lowBound=0, cat="Integer")  # Кількість Лимонаду
Fruit_Juice = pulp.LpVariable(
    "Fruit_Juice", lowBound=0, cat="Integer"
)  # Кількість Фруктового соку

# Функція цілі (Максимізація прибутку)
model += Lemonade + Fruit_Juice, "Output"

# Обмеження
model += 2 * Lemonade + 1 * Fruit_Juice <= 100  # Обмеження на кількість води
model += Lemonade <= 50  # Обмеження на кількість цукру
model += Lemonade <= 30  # Обмеження на кількість лимонного соку
model += 2 * Fruit_Juice <= 40  # Обмеження на кількість фруктового пюре

# Розв'язання моделі
model.solve()

# Вивід результатів
print("Виробляти лимонад:", Lemonade.varValue)
print("Виробляти фруктовий сік:", Fruit_Juice.varValue)
