import pulp

model = pulp.LpProblem("Drink_Production", pulp.LpMaximize)

lemonade = pulp.LpVariable("Lemonade", lowBound=0, cat="Integer")
juice = pulp.LpVariable("Fruit_Juice", lowBound=0, cat="Integer")

model += lemonade + juice

model += 2 * lemonade + 1 * juice <= 100

model += lemonade <= 50

model += lemonade <= 30

model += 2 * juice <= 40


model.solve()

print("Статус:", pulp.LpStatus[model.status])
print("Кількість лимонаду:", lemonade.value())
print("Кількість фруктового соку:", juice.value())
print("Загальна кількість продуктів:", lemonade.value() + juice.value())
