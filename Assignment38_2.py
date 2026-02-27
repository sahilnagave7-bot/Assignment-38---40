import pandas as pd

df = pd.read_csv("student_performance_ml.csv")

print("\nTotal number of students are : " , len(df))

print("Student Passed : " , df[df["FinalResult"] == 1].shape[0])

print("Students Failed:", df[df["FinalResult"] == 0].shape[0])