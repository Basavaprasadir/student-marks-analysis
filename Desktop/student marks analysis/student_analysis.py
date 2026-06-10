import pandas as pd

df = pd.read_csv("students.csv")

print(df)

df["Average"] = (df["Maths"] + df["Science"] + df["English"]) / 3

print("\nAverage Marks:")
print(df[["Name", "Average"]])

top_student = df.loc[df["Average"].idxmax()]

print("\nTop Student:")
print(top_student)