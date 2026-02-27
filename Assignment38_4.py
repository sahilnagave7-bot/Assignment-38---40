import pandas as pd

df = pd.read_csv("student_performance_ml.csv")

print("Distribution  : " , df["FinalResult"].value_counts())

percentage = df["FinalResult"].value_counts(normalize=True)*100

print("Pass percentage : " , percentage[1])

print("Fail percentage : " , percentage[0])

## The dataset contains 60% Pass students and 40% Fail students.
#  Since both classes have a comparable number of samples,
#  the dataset is reasonably balanced and does not show severe class imbalance.