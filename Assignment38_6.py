import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("student_performance_ml.csv")

plt.hist(df["StudyHours"], bins = 10 , color = "skyblue" , edgecolor = "black")
plt.title("Histogram of Study Hours")
plt.xlabel("Study Hours")
plt.ylabel("Number of Students")
plt.show()

## The histogram shows the distribution of StudyHours among students.
#  Most students appear to study within a moderate range of hours,
#  while fewer students study extremely low or extremely high hours.
#  The distribution helps identify whether study time is evenly spread or concentrated around certain values.
#  It also helps understand whether higher study hours are common among students.