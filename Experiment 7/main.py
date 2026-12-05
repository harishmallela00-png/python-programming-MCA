"""Experiment 7: Data Analysis using NumPy and Pandas.
Install dependencies with: pip install -r ../requirements.txt
"""
import numpy as np
import pandas as pd
from pathlib import Path

# 1. Creating NumPy arrays
arr = np.array([10, 20, 30, 40, 50])
print("Array:", arr)

# 2. Mathematical operations
print("Add 5:", arr + 5)
print("Multiply by 2:", arr * 2)

# 3. Statistical functions
print("Mean:", np.mean(arr), "Median:", np.median(arr), "Std:", np.std(arr))

# 4-5. Matrix addition and multiplication
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])
print("Matrix addition:\n", A + B)
print("Matrix multiplication:\n", np.matmul(A, B))

# 6. Pandas Series
series = pd.Series([80, 90, 85], index=["Maths", "Python", "DBMS"])
print("Series:\n", series)

# 7. Creating DataFrame
students = pd.DataFrame({"Name": ["Asha", "Ravi", "Kiran"], "Marks": [85, 72, 91], "Dept": ["MCA", "MCA", "MCA"]})
print("DataFrame:\n", students)

# 8-15. CSV read, head/tail, info, sorting, filtering, missing values, groupby, export
folder = Path(__file__).parent
csv_path = folder / "students.csv"
students.to_csv(csv_path, index=False)
data = pd.read_csv(csv_path)
print("First records:\n", data.head())
print("Last records:\n", data.tail())
print("Description:\n", data.describe(include="all"))
print("Sorted:\n", data.sort_values("Marks", ascending=False))
print("Filtered:\n", data[data["Marks"] >= 80])

with_missing = data.copy()
with_missing.loc[1, "Marks"] = np.nan
print("Missing values:\n", with_missing.isna().sum())
with_missing["Marks"] = with_missing["Marks"].fillna(with_missing["Marks"].mean())
print("After filling missing values:\n", with_missing)
print("Group by department:\n", data.groupby("Dept")["Marks"].mean())
output_path = folder / "student_analysis_output.csv"
data.to_csv(output_path, index=False)
print("Exported:", output_path.name)
