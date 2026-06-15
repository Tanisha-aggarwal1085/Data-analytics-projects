import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load CSV file
data = pd.read_csv("data.csv")

# Display dataset
print("Dataset:")
print(data)

# Average marks
print("\nAverage Marks:")
print(data[["Maths", "Science", "English"]].mean())

# Maximum marks
print("\nMaximum Marks:")
print(data[["Maths", "Science", "English"]].max())

# Minimum marks
print("\nMinimum Marks:")
print(data[["Maths", "Science", "English"]].min())

# ---------------- BAR CHART ----------------
data.plot(x="Name", y=["Maths", "Science", "English"], kind="bar")

plt.title("Student Marks Comparison")
plt.ylabel("Marks")
plt.xlabel("Students")
plt.tight_layout()
plt.show()

# ---------------- SCATTER PLOT ----------------
plt.scatter(data["Maths"], data["Science"])

plt.title("Maths vs Science")
plt.xlabel("Maths")
plt.ylabel("Science")
plt.show()

# ---------------- HEATMAP ----------------
sns.heatmap(data[["Maths", "Science", "English"]].corr(),
            annot=True,
            cmap="coolwarm")

plt.title("Correlation Heatmap")
plt.show()