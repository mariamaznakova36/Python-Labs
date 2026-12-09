salary = 5000  # Ежемесячная зарплата
spend = 6000  # Траты за первый месяц
months = 10  # Количество месяцев
increase = 0.03  # Ежемесячный рост цен

total_spend = 0
current_spend = spend
for month in range(months):
    total_spend += current_spend
    current_spend *= 1 + increase

required_capital = total_spend - months * salary
print("Подушка безопасности, чтобы протянуть", months, "месяцев без долгов:", round(required_capital))
