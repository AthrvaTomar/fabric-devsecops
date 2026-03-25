# Fabric notebook source


# MARKDOWN ********************

# # set practice

# MARKDOWN ********************

# # 1: Write a Python program to check if a set a subset of another set

# CELL ********************

set_one = {1,2,3,4,5,7,6}
set_two = {2,4,7,5}

flag = True
for num in set_two:
    if num not in set_one:
        flag = False


if not flag:
    print(set_two,"is a sub set of ",set_one)
else:
    print(set_two,"is not a sub set of ",set_one)


# MARKDOWN ********************

# # 2. Write a Python program to remove all duplicates from a given list of strings and return a list of unique strings. Use the Python set data type.

# CELL ********************

str_list = ['B', 'y', 't', 'e', 's', 'W', 'a', 'r', 'n', 'i', 'n', 'g']
str_set = set(str_list)
result_list = list(str_set)
print(result_list)

# MARKDOWN ********************

# # 3. Write a Python program to find the union, symmetric difference, and intersection of the two sets. Print the results of each operation.

# CELL ********************

set_one = {1,2,3,4,8,5,6,90,7}
set_two = {32,5,1,654,2,9}

print(set_one.union(set_two))
print(set_one.symmetric_difference(set_two)) #unior - intersection
print(set_one.intersection(set_two))
print(set_one.difference(set_two))

# MARKDOWN ********************

# # 4. Write a Python program to create a symmetric difference

# CELL ********************

set_one = {1,2,3,4,8,5,6,90,7}
set_two = {32,5,1,654,2,9}

print(set_one.union(set_two).difference(set_one.intersection(set_two)))


# MARKDOWN ********************

# # 5: program to count number of vowels using sets in given string


# CELL ********************

example_str = "ByteiisWarning"
vowel_set = {"a","e","i","o","u"}
str_vowels = []

for char in example_str:
    if char.lower() in vowel_set:
        str_vowels.append(char)

print(len(str_vowels), "and the vowels are :",set(str_vowels) )
