import pandas as pd

# Create a Series with the departments in the college
departments = pd.Series(['Computer Science', 'Electronics', 'Mechanical', 'Civil', 'Chemical'],
                        name='Department')
print("Series of departments:\n", departments)

# Create a DataFrame with the department details
data = {'Department': departments,
        'HOD': ['Dr. A', 'Dr. B', 'Dr. C', 'Dr. D', 'Dr. E'],
        'Student Strength': [100, 80, 70, 60, 50],
        'CR': ['Alice', 'Bob', 'Charlie', 'Dave', 'Eve']}
df = pd.DataFrame(data)
print("\nDataFrame of department details:\n", df)