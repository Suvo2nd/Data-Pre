#3. Write a Python program to create a .csv file in your systems. Read the file with the csv package. Read files delimited by tab, colon, semicolon or any other standard delimiters.


import csv
import re
# create a CSV file with some data
filename = "example.csv"
with open(filename, 'w', newline='') as file:
    writer = csv.writer(file, delimiter=',')
    writer.writerow(["Name", "Age", "City","Math"])
    writer.writerow(["Alice", 25, "New York",85])
    writer.writerow(["Bob", 30, "San Francisco", 95])
    writer.writerow(["Charlie", 35, "London",65])
    writer.writerow(["Som", 23, "Kolkata",91])

# read the file with different delimiters
delimiters = [',', '\t', ':', ';']  # list of possible delimiters

for delimiter in delimiters:
    with open(filename, 'r') as file:
        reader = csv.reader(file, delimiter=delimiter)
        print(f"Reading file with delimiter '{delimiter}':")
        for row in reader:
            text = ','.join([i for i in row])
            #print(text)
            print(re.sub("[,]", f"'{delimiter}'", text))
        print()  # add a blank line between outputs

        