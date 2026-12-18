
import pandas as pd
import matplotlib.pyplot as plt

# Load student dataset
data = pd.read_csv("student_performance.csv")

# Display student details
print("STUDENT PERFORMANCE ANALYSIS")
print(data)

# Calculate average marks
data["Average"] = data[["Maths", "Science", "English"]].mean(axis=1)

# Display average marks
print("\nAverage Marks:")
print(data[["Student", "Average"]])

# Find highest and lowest average
print("\nHighest Average:", data["Average"].max())
print("Lowest Average:", data["Average"].min())

# Calculate class average
print("Class Average:", data["Average"].mean())

# Display bar chart
plt.bar(data["Student"], data["Average"])
plt.xlabel("Students")
plt.ylabel("Average Marks")
plt.title("Student Performance Analysis")
plt.show()
