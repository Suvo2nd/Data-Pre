#Write a Python program to create two dictionaries and print a third dictionary by taking the union of their keys


from collections import defaultdict


d1 = {"a": 1, "b": 2, "c": 3}
d2 = {"b": 4, "c": 5, "d": 6}


new_dict = defaultdict(list)

for key, value in d1.items():
    new_dict[key].append(value)


for key, value in d2.items():
    new_dict[key].append(value)


result = dict(new_dict)
print(result)