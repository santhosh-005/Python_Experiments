import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = pd.read_csv("student_scores.csv")
data["Average"] = np.mean(data[["Math", "Science", "English"]], axis=1)

def assign_grade(avg):
    if avg >= 90:
        return "A+"
    elif avg >= 80:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 50:
        return "D"
    else:
        return "F"

data["Grade"] = data["Average"].apply(assign_grade)
data["Rank"] = data["Average"].rank(ascending=False, method="dense").astype(int)
data = data.sort_values(by="Average", ascending=False)

# Display top 10 students
print("🏆 Top 10 Students:\n")
print(data.head(10)[["Name", "Math", "Science", "English", "Average", "Grade", "Rank"]], "\n")

print("📊 Summary Statistics:\n")
print(data[["Math", "Science", "English", "Average"]].describe(), "\n")

grade_counts = data["Grade"].value_counts()
print("🎓 Grade Distribution:\n", grade_counts, "\n")

# Plot average scores
plt.figure(figsize=(12, 5))
plt.bar(data["Name"], data["Average"], color="skyblue", edgecolor="black")
plt.xticks(rotation=90)
plt.xlabel("Student Name")
plt.ylabel("Average Score")
plt.title("Average Scores of Students")
plt.tight_layout()
plt.show()

plt.figure(figsize=(6, 4))
grade_counts.plot(kind="pie", autopct="%1.1f%%", startangle=90, colors=plt.cm.Pastel1.colors)
plt.title("Grade Distribution")
plt.ylabel("")
plt.show()

# import pandas as pd
# import numpy as np

# data = pd.read_csv("student_scores.csv")

# print("📘 First 5 Students:\n")
# print(data.head(), "\n")

# data["Average"] = np.mean(data[["Math", "Science", "English"]], axis=1)
# top_student = data.loc[data["Average"].idxmax()]

# # Print insights
# print("🏫 Overall Stats:\n")
# print(data.describe(), "\n")

# print("🏆 Top Student:")
# print(top_student)


