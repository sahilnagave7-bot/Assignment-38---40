import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("student_performance_ml.csv")

plt.boxplot([df[df["FinalResult"] == 1 ]["AssignmentsCompleted"] ,
             df[df["FinalResult"] == 0 ]["AssignmentsCompleted"]])

plt.title("AssignmentsCompleted VS FinalResult")
plt.xticks([1,2] , ["Fail" , "Pass"])
plt.xlabel("FinalResult")
plt.ylabel("AssignmentsCompleted")
plt.show()

##Students who completed a higher number of assignments are more likely to pass.
#  Most pass students appear at higher assignment values, while fail students are concentrated at lower assignment counts.
#  This suggests a positive relationship between AssignmentsCompleted and FinalResult.
#  Therefore, completing more assignments increases the probability of passing.