import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("school_data.csv")

print(df)
# # Q1. Which district has the highest and lowest number of schools?
highest = df.loc[df["No of Schools - Total"].idxmax()]
lowest = df.loc[df["No of Schools - Total"].idxmin()]

print("Highest:", highest["District"], highest["No of Schools - Total"])
print("Lowest:", lowest["District"], lowest["No of Schools - Total"])

# Q2. Which district has the highest total student enrollment?
highest_students = df.loc[df["No of Students - Total"].idxmax()]

print(highest_students["District"])
print(highest_students["No of Students - Total"])

# Q3. Compare boys and girls across districts. Which district has the largest gender difference?
df["Gender Difference"] = abs(
    df["No of Students - Boys"] -
    df["No of Students - Girls"]
)

result = df.loc[df["Gender Difference"].idxmax()]

print(result["District"])
print(result["Gender Difference"])

# Q4. Which district has the highest Class X pass percentage?
col_x = " PASS PERCENTAGE IN CLASS X - \n(Before Compt.) - 2023-24"

result = df.loc[df[col_x].idxmax()]

print(result["District"])
print(result[col_x])

# Q5. Which district has the highest Class XII pass percentage?
col_xii = "PASS PERCENTAGE IN CLASS XII - (Before Compt.) - 2023-24"

result = df.loc[df[col_xii].idxmax()]

print(result["District"])
print(result[col_xii])

# Q6. Compare Class X and Class XII pass percentages across districts.
df["XII-X Pass Difference"] = df[col_xii] - df[col_x]

print(df[[
    "District",
    col_x,
    col_xii,
    "XII-X Pass Difference"
]])

# Q7. Does the number of schools appear to be related to Class X pass percentage?
correlation = df["No of Schools - Total"].corr(df[col_x])

print("Correlation:", correlation)

# Q8. Does total student enrollment appear to be related to Class X pass percentage?
correlation = df["No of Students - Total"].corr(df[col_x])

print("Correlation:", correlation)

# Q9. Calculate students per school. Which district has the highest value, and does it appear related to academic performance?
df["Students per School"] = (
    df["No of Students - Total"] /
    df["No of Schools - Total"]
)

result = df.loc[df["Students per School"].idxmax()]

print(result["District"])
print(result["Students per School"])

# Q10. Based on at least three visualizations, identify three important observations about the education system represented by this dataset.
import matplotlib.pyplot as plt

plt.figure(figsize=(12,6))
plt.bar(df["District"], df["No of Students - Total"])
plt.xticks(rotation=90)
plt.xlabel("District")
plt.ylabel("Total Students")
plt.title("Total Student Enrollment by District")
plt.show()