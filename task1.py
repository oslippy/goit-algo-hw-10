from pulp import LpMaximize, LpProblem, LpVariable, LpStatus

model = LpProblem("Production_Optimization", LpMaximize)

lemonade = LpVariable("Lemonade", lowBound=0, cat="Integer")
fruit_juice = LpVariable("Fruit_Juice", lowBound=0, cat="Integer")

model += lemonade + fruit_juice, "Total_Products"

model += 2 * lemonade + 1 * fruit_juice <= 100, "Water_Constraint"
model += 1 * lemonade <= 50, "Sugar_Constraint"
model += 1 * lemonade <= 30, "Lemon_Juice_Constraint"
model += 2 * fruit_juice <= 40, "Fruit_Puree_Constraint"

status = model.solve()

if model.status == 1:
    result_text = f"""{"=" * 60}
РЕЗУЛЬТАТИ ОПТИМІЗАЦІЇ ВИРОБНИЦТВА
{"=" * 60}

Статус розв'язання: {LpStatus[model.status]}
Максимальна загальна кількість продуктів: {model.objective.value()}

Оптимальний план виробництва:
  - Лимонад: {lemonade.varValue} од.
  - Фруктовий сік: {fruit_juice.varValue} од.

Перевірка використання ресурсів:
  - Вода: {2 * lemonade.varValue + 1 * fruit_juice.varValue} / 100 од.
  - Цукор: {1 * lemonade.varValue} / 50 од.
  - Лимонний сік: {1 * lemonade.varValue} / 30 од.
  - Фруктове пюре: {2 * fruit_juice.varValue} / 40 од.
{"=" * 60}"""
else:
    result_text = f"""{"=" * 60}
РЕЗУЛЬТАТИ ОПТИМІЗАЦІЇ ВИРОБНИЦТВА
{"=" * 60}

Статус розв'язання: {LpStatus[model.status]}
Не вдалося знайти оптимальне рішення!
{"=" * 60}"""

print(result_text)
