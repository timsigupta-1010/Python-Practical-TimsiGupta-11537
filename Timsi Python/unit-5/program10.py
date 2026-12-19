
# Unit 5 - Question 5.2
# Student Performance Report

import pandas as pd
import matplotlib.pyplot as plt

# Student dataset: 20 students and 5 subjects
data = {
    "Name": [
        "A","B","C","D","E","F","G","H","I","J",
        "K","L","M","N","O","P","Q","R","S","T"
    ],
    "Python": [85,70,90,60,75,80,55,95,65,88,72,81,69,92,76,84,58,79,87,66],
    "Java": [78,65,88,55,80,75,60,92,70,85,68,82,73,90,77,86,59,74,89,67],
    "Math": [90,75,85,65,70,88,55,95,72,80,76,84,68,91,79,87,60,73,86,69],
    "AI": [82,72,91,62,78,85,58,94,68,89,74,83,71,90,80,86,57,77,88,65],
    "DBMS": [88,68,86,58,75,82,52,93,66,84,70,80,72,89,78,85,56,76,87,64]
}

df = pd.DataFrame(data)

subjects = ["Python", "Java", "Math", "AI", "DBMS"]

# Calculate total and percentage
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 5

# Grade calculation
def grade(p):
    if p >= 90:
        return "A"
    elif p >= 75:
        return "B"
    elif p >= 60:
        return "C"
    elif p >= 40:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(grade)

print("--- STUDENT REPORT ---")
print(df)

# Subject averages
averages = df[subjects].mean()

print("\nSubject Averages:")
print(averages)

# Grade distribution
grades = df["Grade"].value_counts().reindex(
    ["A", "B", "C", "D", "F"], fill_value=0
)

# 1. Bar Chart
plt.figure(figsize=(8, 5))
bars = plt.bar(averages.index, averages.values, label="Average Marks")

plt.bar_label(bars, fmt="%.1f")
plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.legend()
plt.grid(axis="y")
plt.savefig("bar_chart.png", dpi=300)
plt.show()

# 2. Pie Chart
plt.figure(figsize=(7, 7))

plt.pie(
    grades.values,
    labels=grades.index,
    autopct="%1.1f%%",
    explode=[0.1, 0, 0, 0, 0],
    startangle=90
)

plt.title("Grade Distribution")
plt.savefig("pie_chart.png", dpi=300)
plt.show()

# 3. Histogram
plt.figure(figsize=(8, 5))

plt.hist(
    df["Percentage"],
    bins=6,
    edgecolor="black",
    label="Students"
)

plt.title("Student Percentage Distribution")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.legend()
plt.grid(axis="y")
plt.savefig("histogram.png", dpi=300)
plt.show()

# Save report
df.to_csv("student_report.csv", index=False)

print("\nAll charts and student report saved successfully")
