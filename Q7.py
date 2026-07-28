#Write a Python program to create a panda DataFrame with the marks obtained by you and your friends in 5 different subjects. Specify the names of the subjects as column headings and the indices as the roll numbers. Arrange the columns in an order of your choice for both of the dataframes.



import pandas as pd

# Create a dictionary of marks data
marks_data = {'Maths': [85, 95, 80, 90, 75],
              'Physics': [80, 90, 85, 95, 70],
              'Chemistry': [90, 92, 81, 88, 73],
              'English': [75, 85, 70, 80, 65],
              'History': [70, 80, 75, 85, 60]}

# Create a pandas DataFrame from the marks data dictionary
df_marks = pd.DataFrame(marks_data, index=['Roll1', 'Roll2', 'Roll3', 'Roll4', 'Roll5'])

# Rearrange the columns in an order of your choice
df_marks = df_marks[['Maths', 'Physics', 'Chemistry', 'History', 'English']]

# Print the DataFrame
print(df_marks)