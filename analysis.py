import pandas as pd

data = {"city": ["Kyiv", "Lviv", "Odesa"], "sales": [1200, 950, 500]}

df = pd.DataFrame(data)

print("Продажі по містах:")
print("Це середній рівень продажів по трьох містах")

print("Середнє значення:", round(df["sales"].mean(), 2))
print("Максимум:", df["sales"].max())
print("Мінімум:", df["sales"].min())


