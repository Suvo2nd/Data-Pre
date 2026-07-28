#Ask a user to input a number in n. Write a Python program to print a dictionary where the keys are numbers between 1 and 15 (both included) and the values are square of keys. Use for loop to judiciously automate the code.


n = int(input("Enter the last number of the range: "))

d = {} #dictionary

for i in range(1, n+1):
    d[i] = i ** 2

print("\nYour Dictionary Will be:")
print(d)