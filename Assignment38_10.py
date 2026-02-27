import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("student_performance_ml.csv")

plt.boxplot([df[df["FinalResult"] == 0]["SleepHours"] ,
            df[df["FinalResult"] == 1]["SleepHours"]])

plt.xticks([1,2] , ["Fail" , "Pass"])
plt.title("SleepHours VS FinalResult")
plt.xlabel("Final Result")
plt.ylabel("Sleep Hours")
plt.show()

##The boxplot compares SleepHours between Pass and Fail students.
#  Although pass students may show slightly higher or more consistent sleep hours,
#  there is significant overlap between both groups. This indicates that sleep alone does not guarantee success.
#  Therefore, while proper sleep may help performance, it does not ensure passing the exam.