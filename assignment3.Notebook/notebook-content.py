# Fabric notebook source


# MARKDOWN ********************

# # Dictionary practice

# MARKDOWN ********************

# 1: Write a Python program group Similar items to Dictionary Values List
# Input: test list[4,6, 6, 4, 2, 2, 4, 8, 5, 8]
# Expected: (+: [4, 4, 4], 6: [6, 6], 2: [2,2], 8: [8, 8], 5: [5])

# CELL ********************

test_list = [4,6,6,4,2,2,4,8,5,8]

exp_dict = {}
for val in test_list:
    if val not in exp_dict:
        exp_dict[val] = [val]
    else:
        exp_dict[val].append(val)

print(exp_dict)

# MARKDOWN ********************

# 2: Write a Python program convert List of Dictionaries to List of Lists
# 
# Input: [{'Gfg': 125, 'best': 10), ('Gfg': 51, 'best': 7)]
# 
# Expected: [['Gfg', 'best'], [123, 10], [51,7]]

# CELL ********************

list_of_dict = [{"Gfg":125,"best":10},{"Gfg":15,"best":100}]
list_of_lists = []
for record in list_of_dict:
    temp_list = [key for key in record.keys()]
    temp_list_two = [val for val in record.values()]
    if temp_list not in list_of_lists:
        list_of_lists.append(temp_list)
    list_of_lists.append(temp_list_two)

print(list_of_lists)

# MARKDOWN ********************

# 3: Write a Python program to print all distinct values in a dictionary.
# Original List: [('V': 'S001'), ('V': 'S002'), ('VI': 'S001'), ('VI': 'S005'), ('VII': 'S005'), ('V': 'S009'), ('VIII': 'S007'}]
# Unique Values: {'S009', 'S002', 'S007', 'S005', 'S001')


# CELL ********************

org_list = [
    {"v":"s001"},
    {"v":"s002"},
    {"vi":"s001"},
    {"vi":"s005"},
    {"vii":"s005"},
    {"v":"s009"},
    {"viii":"s007"}
]
val_set = set()
for record in org_list:
    val_set.add(list(record.items())[0][1])

print(val_set)

# MARKDOWN ********************

# 4: Write a Python program to find the highest 3 values of corresponding keys in a dictionary.
# my_dict={'a': 500, 'b': 5874, 'c': 560, 'd': 400, 'e': 5874, 'f: 20}
# Expected: ['b', 'e', 'c']

# CELL ********************

my_dict= {'a': 500, 'b': 5874, 'c': 560, 'd': 400, 'e': 5874, 'f': 20}
dict_to_list = list(my_dict.items())
num_list = []
for record in dict_to_list:
    num_list.append(record[1])
num_list.sort(reverse=True)
ordered_list = []
for val in num_list:
    for record in dict_to_list:
        if val == record[1] and record not in ordered_list:
            ordered_list.append(record)
print(ordered_list)

result = []
for val in range(3):
    result.append(ordered_list[val][0])

print(result)

# MARKDOWN ********************

# 5: Write a Python program to combine values in a list of dictionaries.
# 
# Input: item list = [{'item': 'item 1', 'amount': 400}, {'item': 'item2', 'amount': 300}, {'item': 'item1', 'amount': 750}]
# 
# Expected: ({'item1': 1150, 'item2': 300})

# CELL ********************

item_list = [{'item': 'item1', 'amount': 400}, {'item': 'item2', 'amount': 300}, {'item': 'item1', 'amount': 750}]
final_dict = {}
for record in item_list:
    if record['item'] not in final_dict:
        final_dict[record['item']] = record['amount']
    else:
        final_dict[record['item']] += record['amount']

print(final_dict)

# MARKDOWN ********************

# 6: Write a Python program to sort a list alphabetically in a dictionary.
# Input: num = {'n1': [2, 3, 1], 'n2': [5, 1, 2], 'n3': [3, 2, 4]}
# Expected: {'n1': [1, 2, 3], 'n2': [1, 2, 5], 'ns': [2, 3, 4]}

# CELL ********************

num_dict = {'n1': [2, 3, 1], 'n2': [5, 1, 2], 'n3': [3, 2, 4]}

for record in num_dict:
    num_dict[record].sort()
print(num_dict)

# MARKDOWN ********************

# 7: Write a Python program to count the number of items in a dictionary value that is a list.
# Input: dict={'Alex': ['subj1', 'subje', 'subjs'], 'David': ['subj 1', 'subj2']}
# Expected: 5

# CELL ********************

input_dict={'Alex': ['subj1', 'subje', 'subjs'], 'David': ['subj 1', 'subj2']}
answer = 0
# key_list = [key for key in input_dict.keys]
for record in input_dict:
    if type(input_dict[record]) == list:
        answer+=len(input_dict[record])
print(answer)

# MARKDOWN ********************

# 8: Write a Python program remove duplicate values across Dictionary Values
# Input: {'first': [1, 4, 5, 6], 'sec': [1, 8, 9], 'third': [10, 22, 4], 'fourth': [5, 11]}
# Expected: ('first': [6], 'sec': [8, 9], 'third': [10], 'fourth': [11])

# CELL ********************

dict_one= {'first': [1, 4, 5, 6], 'sec': [1, 8, 9], 'third': [10, 22, 4], 'fourth': [5, 11]}

num_list = []
for key in dict_one:
        num_list.extend(dict_one[key])

print(num_list)

filtered_list = []
for item in num_list:
        if num_list.count(item) == 1:
                filtered_list.append(item)

print(set(filtered_list))

for key in dict_one:
        dict_one[key] = (set(dict_one.get(key)).intersection(set(filtered_list)))

print(dict_one)

# MARKDOWN ********************

# 9: a Python program counting the frequencies in a list using dictionary in Python
# Input:[ 1, 1, 1, 5, 5, 3, 1, 3, 3, 1, 4, 4, 4, 2, 2, 2, 2]
# Expected: 1:5

# CELL ********************

test_list = [ 1, 1, 1, 5, 5, 3, 1, 3, 3, 1, 4, 4, 4, 2, 2, 2, 2]

exp_dict = {}
for val in test_list:
    if val not in exp_dict:
        exp_dict[val] = 1
    else:
        exp_dict[val]+=1

print(exp_dict)
