import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

SEED = 67

random.seed(SEED)
np.random.seed(SEED)

CITIES = ["Київ", "Львів", "Ужгород", "Харків", "Запоріжжя"]
NUM_RECORDS = 1_000

start_date = datetime(2023, 1, 1)
end_date   = datetime(2024, 12, 31)
date_range = (end_date - start_date).days

data = {
    "order_id":   range(1, NUM_RECORDS + 1),
    "order_date": [
        (start_date + timedelta(days=random.randint(0, date_range))).strftime("%Y-%m-%d")
        for _ in range(NUM_RECORDS)
    ],
    "city":  [random.choice(CITIES) for _ in range(NUM_RECORDS)],
    "total": [round(random.uniform(50, 2000), 2) for _ in range(NUM_RECORDS)],
}

df = pd.DataFrame(data)

print("---- Початковий датасет (перші 5 рядків) ----")
print(df.head())
print(f"\nТипи даних:\n{df.dtypes}\n")

df["order_date"] = pd.to_datetime(df["order_date"])

print("---- Після перетворення order_date ----")
print(f"Тип order_date: {df['order_date'].dtype}\n")

SELECTED_CITIES = ["Київ", "Львів"]

df_filtered = df[df["city"].isin(SELECTED_CITIES)].copy()

print(f"---- Фільтрація: лише {SELECTED_CITIES} ----")
print(f"Рядків до фільтрації:  {len(df)}")
print(f"Рядків після фільтрації: {len(df_filtered)}\n")

df_filtered["month"] = df_filtered["order_date"].dt.to_period("M")

monthly_avg = (
    df_filtered
    .groupby("month")["total"]
    .mean()
    .reset_index()
    .rename(columns={"total": "avg_total"})
    .sort_values("month")
)

print("---- Середнє total по місяцях ----")
print(monthly_avg.to_string(index=False))
print()

best_row = monthly_avg.loc[monthly_avg["avg_total"].idxmax()]

print("----Результат----")
print(f"Місяць з максимальним середнім total: {best_row['month']}")
print(f"Середнє значення: {best_row['avg_total']:.2f}")