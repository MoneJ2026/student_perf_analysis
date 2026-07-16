import numpy as np
import pandas as pd


# 1. Read CSV file

df = pd.read_csv(
    "data/students.csv"
)


# 2. Show first rows

print("FIRST DATA")
print(df.head())


# 3. Check information

print("\nDATA INFORMATION")
print(df.info())


# 4. Statistical summary

print("\nSTATISTICS")
print(df.describe())


# 5. Check missing values

print("\nMISSING VALUES")
print(df.isnull().sum())


# 6. Create Average column

df["Average"] = (

    df["Math"]
    +
    df["Programming"]
    +
    df["Database"]

) / 3


print("\nSTUDENT AVERAGE")
print(
    df[["Name","Average"]]
)


# 7. Ranking students

ranking = df.sort_values(
    by="Average",
    ascending=False
)


print("\nSTUDENT RANKING")
print(
    ranking[["Name","Average"]]
)


# 8. Department average

department = df.groupby(
    "Department"
)["Average"].mean()


print("\nDEPARTMENT PERFORMANCE")
print(department)


# 9. NumPy calculation

scores = np.array(
    df["Average"]
)


print("\nOVERALL AVERAGE")

print(
    np.mean(scores)
)


print("\nHIGHEST SCORE")

print(
    np.max(scores)
)


print("\nLOWEST SCORE")

print(
    np.min(scores)
)