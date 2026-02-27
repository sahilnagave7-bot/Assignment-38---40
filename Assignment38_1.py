import pandas as pd

df = pd.read_csv("student_performance_ml.csv")

print("\nFirst 5 records are : " , df.head())

print("\nLast 5 records are : " , df.tail())

print("\nTotal rows and columns : " , df.shape)

print("\nList of columns names : " , list(df.columns))

print("\nDatatype of each columns : ", df.dtypes)