
import requests
import matplotlib.pyplot as plt

# Step 1: Connect to our student API
url = "http://127.0.0.1:5000/students"

# Step 2: Fetch student data
response = requests.get(url, timeout=10)
response.raise_for_status()

students = response.json()

# Step 3: Extract names and scores
names = [student["name"] for student in students]
scores = [student["score"] for student in students]

# Step 4: Calculate average
if not scores:
    raise ValueError("No student scores received from API")

average = sum(scores) / len(scores)

print("Student Names:", names)
print("Student Scores:", scores)
print("Average Score:", average)

# Step 5: Create bar chart
plt.bar(names, scores, label="Student Scores")

# Step 6: Show average line
plt.axhline(
    y=average,
    color="red",
    linestyle="--",
    label=f"Average = {average}"
)

# Step 7: Add chart details
plt.title("Student Test Scores")
plt.xlabel("Student Names")
plt.ylabel("Marks")
plt.legend()
plt.grid(axis="y")

# Step 8: Save and display chart
plt.savefig("student_scores.png")
print("Chart saved successfully as student_scores.png")

plt.show()
