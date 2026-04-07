import pandas as pd
import matplotlib.pyplot as plt

#Loadind dataset
df = pd.read_csv("process_data.csv")

#Previewing data
print("First 5 rows:\n", df.head())


avg_time = df["Time_Taken"].mean()
total_tasks = len(df)
rework_count = df["Rework"].value_counts()

print("\nAverage Time Taken:", avg_time)
print("\nRework Distribution:\n", rework_count)


high_error_tasks = df[df["Errors"] > 2]
print("\nTasks with high errors:\n", high_error_tasks)


correlation = df["Time_Taken"].corr(df["Errors"])
print("\nCorrelation between Time and Errors:", correlation)

#Time Taken per Task
plt.figure()
plt.bar(df["Task_ID"], df["Time_Taken"])
plt.xlabel("Task ID")
plt.ylabel("Time Taken (mins)")
plt.title("Time Taken per Task")
plt.show()

#Rework Distribution
df["Rework"].value_counts().plot(kind="pie", autopct='%1.1f%%')
plt.title("Rework Distribution")
plt.ylabel("")
plt.show()

#Errors Distribution
plt.figure()
plt.hist(df["Errors"], bins=5)
plt.xlabel("Errors")
plt.ylabel("Frequency")
plt.title("Error Distribution")
plt.show()