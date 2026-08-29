# Analyze the marks of students in different subjects using NumPy and convert the final results into a Pandas DataFrame. Given Dataset marks = np.array([     [85, 80, 90],     [70, 75, 65],     [92, 88, 95],     [60, 72, 68],     [78, 82, 80] ]) Columns: Python | SQL | Machine Learning
import numpy as np
import pandas as pd

marks = np.array([
    [85, 90, 78],
    [70, 75, 80],
    [92, 88, 95],
    [60, 65, 70]
])

# 1. Total marks of each student
total = np.sum(marks, axis=1)

# 2. Average marks of each student
average = np.mean(marks, axis=1)

# 3. Average marks in each subject
subject_average = np.mean(marks, axis=0)

# 4. Highest score in each subject
highest = np.max(marks, axis=0)

# 5. Lowest score in each subject
lowest = np.min(marks, axis=0)

# 6. Students having average above 80
students_above_80 = np.where(average > 80)

# 7. Pass/Fail
status = np.where(average >= 40, "Pass", "Fail")

# 8. Highest-performing student index
highest_student = np.argmax(average)

# 9. Standard deviation of each subject
std = np.std(marks, axis=0)

# 10. DataFrame
df = pd.DataFrame({
    "Subject1": marks[:, 0],
    "Subject2": marks[:, 1],
    "Subject3": marks[:, 2],
    "Total": total,
    "Average": average,
    "Status": status
})

print("Total:", total)
print("Average:", average)
print("Subject Average:", subject_average)
print("Highest:", highest)
print("Lowest:", lowest)
print("Students above 80:", students_above_80)
print("Status:", status)
print("Highest student index:", highest_student)
print("Standard Deviation:", std)
print("\nFinal DataFrame:")
print(df)