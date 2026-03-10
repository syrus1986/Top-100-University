# Import Pandas Library--
import pandas as pd

#Import csv file--
df = pd.read_csv(r"C:\Users\USER\Downloads\Python\top_100_universities_dataset.csv")

print("Preview of dataset:")
#Display  the first 5 rows 
print(df.head())

# Basic info about the dataset
print(df.info())

#Dispaly the last 5 rows
print(df.tail)

#Summary statistics
print(df.describe())

# 1. Top 10 universities by total students
top_students = df.sort_values(by="Total_Students", ascending=False).head(10)
print(top_students[["Position", "University_Name", "Total_Students"]])

# 2. Average number of programs offered by university type
avg_programs = df.groupby("University_Type")["Programs_Offered"].mean()
print(avg_programs)

# 3. Universities established before year 1300
old_universities = df[df["Established_Year"] < 1300]
print(old_universities[["University_Name", "Established_Year"]])

# 4. Count of universities per location
location_counts = df["Location"].value_counts()
print(location_counts)

#save the result in python
with open("report.txt", "w") as f:
    f.write("Top 10 Universities by Students:\n")
    f.write(top_students.to_string())
    f.write("\n\nAverage Programs Offered by University Type:\n")
    f.write(avg_programs.to_string())
    f.write("\n\nOld Universities:\n")
    f.write(old_universities.to_string())
    f.write("\n\nLocation Counts:\n")
    f.write(location_counts.to_string())

#Export to csv for structed report
top_students.to_csv("top_students.csv", index=False)
avg_programs.to_csv("avg_programs.csv")
old_universities.to_csv("old_universities.csv")
location_counts.to_csv("location-counts.csv")

#install Visual library
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("C:\Users\USER\Downloads\Python\top_100_universities_dataset.csv")

# Plot: Top 10 universities by student population
top_students = df.sort_values(by="Total_Students", ascending=False).head(10)
plt.figure(figsize=(12,6))
sns.barplot(x="Total_Students", y="University_Name", data=top_students, palette="viridis")
plt.title("Top 10 Universities by Student Population")
plt.show()

# Plot: Distribution of programs offered
plt.figure(figsize=(10,6))
sns.histplot(df["Programs_Offered"], bins=20, kde=True, color="blue")
plt.title("Distribution of Programs Offered")
plt.xlabel("Programs Offered")
plt.ylabel("Number of Universities")
plt.show()

# Plot: Average campus area by university type
avg_area = df.groupby("University_Type")["Campus_Area_Acres"].mean().reset_index()
plt.figure(figsize=(8,6))
sns.barplot(x="University_Type", y="Campus_Area_Acres", data=avg_area, palette="magma")
plt.title("Average Campus Area by University Type")
plt.show()



