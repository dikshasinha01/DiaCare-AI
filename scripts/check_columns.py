import pandas as pd

df = pd.read_csv("dataset/pred_food.csv")

print(df["Suitable for Diabetes"].value_counts(dropna=False))