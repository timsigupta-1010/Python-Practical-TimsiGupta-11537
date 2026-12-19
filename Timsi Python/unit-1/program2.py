
# Unit 1 - Question 1.3
# Immutable Student Gradebook Analytics

students = []

n = int(input("Enter number of students: "))

for i in range(n):
    print("\nStudent", i + 1)

    roll = int(input("Enter roll number: "))
    name = input("Enter name: ")

    marks = []
    for j in range(4):
        m = float(input("Enter marks: "))
        marks.append(m)

    students.append((roll, name, tuple(marks)))

# Convert into nested tuple
students = tuple(students)

print("\n--- STUDENT REPORT ---")

results = []
subject_total = [0] * 4
passed = 0

for roll, name, marks in students:
    total = sum(marks)
    percentage = total / 4

    if percentage >= 90:
        grade = "A"
    elif percentage >= 75:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "F"

    if all(m >= 40 for m in marks):
        passed += 1

    for j in range(4):
        subject_total[j] += marks[j]

    results.append((name, total, percentage, grade))

    print(roll, name, total, percentage, grade)

# Topper and lowest scorer
topper = max(results, key=lambda x: x[2])
lowest = min(results, key=lambda x: x[2])

print("\nTopper:", topper[0])
print("Lowest scorer:", lowest[0])

# Subject averages
print("\nSubject-wise averages:")
for i in range(4):
    print("Subject", i + 1, ":", subject_total[i] / n)

print("Students passing all subjects:", passed)

# Ranking
ranking = sorted(results, key=lambda x: x[2], reverse=True)

print("\n--- RANKING ---")
for rank, student in enumerate(ranking, 1):
    print(rank, student[0], student[2])

ranked_names = tuple(s[0] for s in ranking)
print("Ranked tuple:", ranked_names)

