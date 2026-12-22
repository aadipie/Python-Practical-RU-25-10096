# Name: Aditya Kumar
# ERP: RU-25-10096
# Unit: 5
# Question Number: 5.2

import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path

BASE = Path(__file__).resolve().parent
students = [
    ("Aarav",82,76,91,88,79), ("Diya",91,85,89,94,90),
    ("Kabir",65,72,68,70,74), ("Meera",55,61,58,64,60),
    ("Ishaan",42,48,45,51,39), ("Riya",96,92,95,98,94),
    ("Vivaan",74,79,71,76,80), ("Sara",88,90,93,86,91),
    ("Arjun",35,44,40,38,42), ("Nisha",69,65,73,71,68),
    ("Dev",78,82,75,80,77), ("Tara",93,89,96,91,95),
    ("Om",58,54,62,59,56), ("Anaya",84,87,81,89,85),
    ("Reyansh",47,52,49,45,50), ("Ira",72,68,75,73,70),
    ("Aditya",61,66,64,60,63), ("Myra",90,94,88,92,96),
    ("Kian",51,57,53,55,58), ("Aditi",80,78,84,82,86),
]
columns = ["Student","Python","Maths","Science","English","Computer"]
df = pd.DataFrame(students, columns=columns)
subjects = columns[1:]
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / (len(subjects) * 100) * 100

def grade(percent):
    if percent >= 90: return "A"
    if percent >= 80: return "B"
    if percent >= 70: return "C"
    if percent >= 60: return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(grade)
averages = df[subjects].mean()
grade_counts = df["Grade"].value_counts().reindex(["A","B","C","D","F"], fill_value=0)

print("SUBJECT AVERAGES")
print(averages.round(2))
print("\nSTUDENT RESULTS")
print(df.to_string(index=False))
print("\nGRADE DISTRIBUTION")
print(grade_counts)

# 1. Grouped/colored bar chart: average subject marks, with labels.
fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.bar(subjects, averages.values, label="Average marks")
ax.bar_label(bars, fmt="%.1f", padding=3)
ax.set(title="Average Marks by Subject", ylabel="Average marks", ylim=(0, 110))
ax.grid(axis="y", linestyle="--", alpha=0.5)
ax.legend()
fig.tight_layout()
fig.savefig(BASE / "subject_averages.png", dpi=300)
plt.close(fig)

# 2. Pie chart: percentage grade distribution with largest slice exploded.
fig, ax = plt.subplots(figsize=(7, 6))
largest = int(grade_counts.to_numpy().argmax())
explode = [0.10 if i == largest else 0 for i in range(len(grade_counts))]
ax.pie(grade_counts.values, labels=grade_counts.index, autopct="%1.1f%%",
       explode=explode, startangle=90)
ax.set_title("Grade Distribution")
ax.legend(grade_counts.index, title="Grades", loc="best")
fig.tight_layout()
fig.savefig(BASE / "grade_distribution.png", dpi=300)
plt.close(fig)

# 3. Histogram: overall percentage distribution.
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, edgecolor="black", label="Students")
ax.set(title="Distribution of Overall Percentages",
       xlabel="Overall percentage", ylabel="Number of students")
ax.grid(axis="y", linestyle="--", alpha=0.5)
ax.legend()
fig.tight_layout()
fig.savefig(BASE / "percentage_histogram.png", dpi=300)
plt.close(fig)

df.to_csv(BASE / "student_performance.csv", index=False)
print("\nSaved three 300-DPI chart images and student_performance.csv")
