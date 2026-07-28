# Python program to create and read CSV files
# using different delimiters

import csv

# -----------------------------
# 1. Create a CSV file
# -----------------------------

data = [
    ["Name", "Age", "City"],
    ["Rahul", 21, "Kolkata"],
    ["Anita", 22, "Delhi"],
    ["Rohit", 20, "Mumbai"]
]

# Create a comma-separated CSV file
with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(data)

print("students.csv file created successfully.\n")

# -----------------------------
# 2. Read the CSV file
# -----------------------------

print("Reading comma-separated CSV file:\n")

with open("students.csv", "r") as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)

# -----------------------------
# 3. Create and Read Tab Delimited File
# -----------------------------

with open("students_tab.txt", "w", newline="") as file:
    writer = csv.writer(file, delimiter="\t")
    writer.writerows(data)

print("\nReading tab-delimited file:\n")

with open("students_tab.txt", "r") as file:
    reader = csv.reader(file, delimiter="\t")

    for row in reader:
        print(row)

# -----------------------------
# 4. Create and Read Colon Delimited File
# -----------------------------

with open("students_colon.txt", "w", newline="") as file:
    writer = csv.writer(file, delimiter=":")
    writer.writerows(data)

print("\nReading colon-delimited file:\n")

with open("students_colon.txt", "r") as file:
    reader = csv.reader(file, delimiter=":")

    for row in reader:
        print(row)

# -----------------------------
# 5. Create and Read Semicolon Delimited File
# -----------------------------

with open("students_semicolon.txt", "w", newline="") as file:
    writer = csv.writer(file, delimiter=";")
    writer.writerows(data)

print("\nReading semicolon-delimited file:\n")

with open("students_semicolon.txt", "r") as file:
    reader = csv.reader(file, delimiter=";")

    for row in reader:
        print(row)