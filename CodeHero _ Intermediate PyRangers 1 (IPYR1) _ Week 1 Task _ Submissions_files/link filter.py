import pandas as pd

# Sample employee data
data = {
    'Department': ['HR', 'IT', 'Finance', 'IT', 'Marketing', 'HR', 'Finance'],
    'Salary': [50000, 60000, 55000, 62000, 70000, 52000, 58000]
}
df = pd.DataFrame(data)
print("DataFrame \n", df)

# Filter employees earning above 55000
high_earners = df[df['Salary'] > 55000]
print("Employees with salary > 55000:\n", high_earners)

# Sort by salary
sorted_df = df.sort_values(by='Salary', ascending=False)
print("\nSorted by salary:\n", sorted_df)

# Average salary per department
dept_avg = df.groupby('Department')['Salary'].mean()
print("\nAverage salary by department:\n", dept_avg)
 
 
'''
import pandas as pd
import matplotlib.pyplot as plt

# Sample sales data
data = {
    'Product': ['A', 'B', 'C', 'D', 'E'],
    'Units_Sold': [150, 200, 300, 250, 180]
}
df = pd.DataFrame(data)

# Plotting a bar chart
df.plot(x='Product', y='Units_Sold', kind='bar', color='orange', figsize=(8,5))
plt.title('Units Sold per Product')
plt.xlabel('Product')
plt.ylabel('Units Sold')
plt.tight_layout()
plt.show()
'''