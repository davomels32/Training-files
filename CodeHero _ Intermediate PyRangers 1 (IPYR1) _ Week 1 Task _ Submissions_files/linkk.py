import pandas as pd

# Load sample data
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'Diana', 'Ethan', 'Ivan'],
    'Age': [25, 30, 22, 35, 28, 90],
    'Department': ['HR', 'IT', 'Finance', 'Marketing', 'IT', 'MD'],
    'Salary': [50000, 60000, 55000, 65000, 6200, 100000]
}

df = pd.DataFrame(data)

# Inspect the data
print("DataFrame:\n", df)
#print("\nSummary Statistics:\n", df.describe())
#print("\nData Types:\n", df.dtypes)
