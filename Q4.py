#4. Write a Python program to write a csv file using for loop to store the marks you had obtained in the B.Tech semesters. Ask the user for input.


import csv
# Get the marks for each semester from the user
marks = []
for i in range(1, 9):
    sem_marks = []
    sem_marks.append(f"Semester {i}")  # Add the semester number to the list
    for j in range(1, 6):
        mark = int(input(f"Enter the mark for subject {j} in Semester {i}: "))
        sem_marks.append(mark)  # Add the mark to the list
    marks.append(sem_marks)  # Add the semester marks to the main list

# Write the marks to a CSV file
filename = "marks.csv"
with open(filename, mode='w', newline='') as file:
    writer = csv.writer(file, delimiter=',')
    writer.writerows(marks)

print(f"Successfully written the marks to the file {filename}.")