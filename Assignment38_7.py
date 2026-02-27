import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("student_performance_ml.csv")

passed = df[df["FinalResult"] == 1]
failed = df[df["FinalResult"] == 0]

plt.scatter(passed["StudyHours"] , passed["PreviousScore"] , color = "green" , label = "Pass" )
plt.scatter(failed["StudyHours"] , failed["PreviousScore"] , color = "red"   , label = "Fail")

plt.title(" Study Hours VS Previous Score")
plt.xlabel("StudyHours")
plt.ylabel("PreviousScore")
plt.legend()
plt.show()