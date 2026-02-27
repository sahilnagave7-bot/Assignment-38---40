import pandas as pd

df = pd.read_csv("student_performance_ml.csv")

print(df.groupby("FinalResult")["StudyHours"].mean())

print(df.groupby("FinalResult")["Attendance"].mean())

# Higher StudyHours appear to slightly increase the chances of passing,
#  as students who study more tend to perform better.
#  However, Attendance has a stronger impact on FinalResult.
#  From the feature importance analysis, Attendance contributes the most to prediction,
#  indicating that students with higher attendance are more likely to pass.
#  Therefore, while StudyHours help, Attendance plays a more significant role in determining the final outcome.