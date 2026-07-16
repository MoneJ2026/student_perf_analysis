import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ------------------------
# Load Data
# ------------------------

df = pd.read_csv("data/students.csv")

# Create Average Column
df["Average"] = (
    df["Math"]
    + df["Programming"]
    + df["Database"]
) / 3

# Beautiful Style
sns.set_style("whitegrid")

# ======================================
# Chart 1 : Student Average Score
# ======================================

plt.figure(figsize=(8,5))

plt.bar(
    df["Name"],
    df["Average"]
)

plt.title("Student Average Score")

plt.xlabel("Students")

plt.ylabel("Average")

plt.show()

# ======================================
# Chart 2 : Department Performance
# ======================================

plt.figure(figsize=(7,5))

department = df.groupby(
    "Department"
)["Average"].mean().reset_index()

sns.barplot(
    x="Department",
    y="Average",
    data=department
)

plt.title("Department Average Score")

plt.show()

# ======================================
# Chart 3 : Attendance Distribution
# ======================================

plt.figure(figsize=(7,5))

plt.hist(
    df["Attendance"],
    bins=5
)

plt.title("Attendance Distribution")

plt.xlabel("Attendance")

plt.ylabel("Number of Students")

plt.show()

# ======================================
# Chart 4 : Correlation Heatmap
# ======================================

plt.figure(figsize=(7,6))

corr = df[
    [
        "Math",
        "Programming",
        "Database",
        "Attendance",
        "Average"
    ]
].corr()

sns.heatmap(
    corr,
    annot=True,
    cmap="Blues"
)

plt.title("Correlation Heatmap")

plt.show()

# ======================================
# Chart 5 : Programming Scores
# ======================================

plt.figure(figsize=(8,5))

sns.lineplot(
    x="Name",
    y="Programming",
    data=df,
    marker="o"
)

plt.title("Programming Scores")

plt.show()

# ======================================
# Chart 6 : Math vs Database
# ======================================

plt.figure(figsize=(7,5))

sns.scatterplot(
    x="Math",
    y="Database",
    data=df
)

plt.title("Math vs Database")

plt.show()

print("Visualization Completed Successfully!")