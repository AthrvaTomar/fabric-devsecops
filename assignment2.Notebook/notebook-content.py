# Fabric notebook source


# MARKDOWN ********************

# # Python set usecases 

# MARKDOWN ********************

# # Q1. You're developing a program to analyze customer data for a retail store. Write a Python program to find the unique set of cities where the customers reside.

# CELL ********************

customer_data = [
    ("John Doe", "New York"),
    ("Jane Smith", "Los Angeles"),
    ("Emily Davis", "Chicago"),
    ("Michael Brown", "Houston"),
    ("David Anderson", "San Diego"),
    ("Sarah Thomas", "Dallas"),
    ("James Taylor", "San Jose"),
    ("John Doe", "New York"),  
    ("Emily Davis", "Chicago") 
]

city_list = []
for records in customer_data:
    city_list.append(records[1])
city_set = set(city_list)
print(city_set)

# MARKDOWN ********************

# # Q2. You're building a program to manage course enrollments for a university. Write a Python program to find the set of unique courses taken by a group of students.

# CELL ********************

enrollment_data = [
    ("Alice Johnson", "Mathematics"),
    ("Bob Smith", "Physics"),
    ("Charlie Brown", "Chemistry"),
    ("David Wilson", "Biology"),
    ("Eve Davis", "Computer Science"),
    ("Frank Garcia", "Mathematics"),
    ("Grace Lee", "Physics"),
    ("Hannah Martinez", "Chemistry"),
    ("Ivy Anderson", "Biology"),
    ("Jack Thomas", "Computer Science"),
    ("Alice Johnson", "Mathematics"),
    ("Eve Davis", "Computer Science")
]

subject_list = []
for student_data in enrollment_data:
    subject_list.append(student_data[1])
subject_set = set(subject_list)
print(subject_set)

# MARKDOWN ********************

# # Q3. You're designing a program to analyze product reviews. Write a Python program to find the set of unique positive words used in the reviews.

# CELL ********************

reviews_data = [
    ("This product is amazing and works perfectly.", "positive"),
    ("Excellent quality and fantastic performance.", "positive"),
    ("Very satisfied with this purchase, highly recommend.", "positive"),
    ("Outstanding value for the price, superb.", "positive"),
    ("Great product, exceeded my expectations.", "positive"),
    ("Not satisfied with the product, poor quality.", "negative"),
    ("Terrible experience, would not recommend.", "negative"),
    ("The product stopped working after a week.", "negative"),
    ("Disappointed with the performance.", "negative"),
    ("Not worth the price, very low quality, not my best purchase .", "negative")
]
positive_list = []
negaitive_list = []
for review in reviews_data:
    if review[1] == "positive":
        positive_list.append(review[0].lower().split())
    else:
        negaitive_list.append(review[0].lower().split())
positive_set = set()
negaitive_set = set()
for word_list in positive_list:
    for word in word_list:
        positive_set.add(word)
for word_list in negaitive_list:
    for word in word_list:
        negaitive_set.add(word)

print(positive_set)
print(negaitive_set)

print(positive_set.difference(negaitive_set))

# MARKDOWN ********************

# # Q4. You're developing a program to analyze social media Interactions. Write a Python program to find the set of unique users who liked or commented on a particular post.

# CELL ********************

interactions_data = [
    ("post1", "user1", "like"),
    ("post1", "user1", "like"),
    ("post2", "user2", "comment"),
    ("post1", "user3", "share"),
    ("post4", "user4", "comment"),
    ("post3", "user5", "like"),
    ("post2", "user1", "comment"),
    ("post1", "user2", "like"),
    ("post4", "user6", "share"),
    ("post2", "user7", "like"),
    ("post3", "user8", "comment"),
    ("post1", "user3", "share"),
    ("post2", "user4", "comment")
]
post_user_dict = {}
for record in interactions_data:
    if record[2] in ["like","comment"]:
        if record[0] not in post_user_dict:
            post_user_dict[record[0]] = [record[1]]
        else:
            post_user_dict[record[0]].append(record[1])

for post_val in post_user_dict:
    temp_val_to_set = set(post_user_dict[post_val])
    post_user_dict[post_val] = temp_val_to_set
print(post_user_dict)

# MARKDOWN ********************

# # Q5. You're designing a program to manage user preferences. Write a Python program to find the set of unique preferences across all users.

# CELL ********************

preferences_data = [
    ("user1", "apple"),
    ("user2", "banana"),
    ("user3", "apple"),
    ("user4", "orange"),
    ("user5", "banana"),
    ("user6", "grape"),
    ("user7", "apple"),
    ("user8", "orange"),
    ("user9", "banana"),
    ("user10", "mango"),
    ("user1", "orange"),
    ("user2", "apple")
]
prefrence_set = set()
for user_record in preferences_data:
    prefrence_set.add(user_record[1])
print(prefrence_set)

# MARKDOWN ********************

# # Q6. You're building a program to analyze customer purchase patterns. Write a Python program to find the set of unique products frequently purchased together in a given set of transactions.

# CELL ********************

transactions_data = [
    ("tran1", ["milk", "bread", "butter"]),
    ("tran2", ["bread", "butter", "jam"]),
    ("tran3", ["milk", "bread"]),
    ("tran4", ["butter", "jam"]),
    ("tran5", ["milk", "bread", "butter", "jam"]),
    ("tran6", ["bread", "butter"]),
    ("tran7", ["milk", "jam"]),
    ("tran8", ["bread", "butter", "milk"]),
    ("tran9", ["jam", "butter"])
]

# found all items 
# made sublist  future comparisition ie list of list 
item_list = []
sub_list = []
for record in transactions_data:
    for item in record[1]:
       item_list.append(item)
    sub_list.append(record[1])
    
# found unique items 
item_set = set(item_list)
print(sub_list)
print(item_set)

# make a combination of 2 items from the unique set of items 
final_dict = {}
for item_one in item_set:
    flag = True
    for item_two in item_set:
        temp_tuple = (item_one,item_two)
        count = 0
        # check if that combination present in list of list ie sublist
        # and saved the number of occurences in a dictionary
        for sub_part in sub_list:
            if temp_tuple[0] in sub_part and temp_tuple[1] in sub_part:
                if temp_tuple not in final_dict:
                    final_dict[temp_tuple] = 1
                else:
                    final_dict[temp_tuple]+=1

# removed the same value tuple ie (item1 , item1)
new_dict = final_dict.copy()
for key in final_dict:
    if key[0] == key[1]:
        del new_dict[key]

print(list(new_dict.items()))

# getting the list of number of occurences and finding the highest value
repeat_list = []
for record in new_dict.items():
    repeat_list.append(record[1])
max_repeat = max(repeat_list)

# printed max repeated order
for record in new_dict.items():
    if record[1] == max_repeat:
        print(record[0])

# MARKDOWN ********************

# # Q7. You're developing a program to analyze sensor data from IoT devices. Write a Python program to find the set of unique sensor types present in the data.

# CELL ********************

sensor_data = [
    ("device1", "temperature"),
    ("device2", "humidity"),
    ("device3", "pressure"),
    ("device4", "temperature"),
    ("device5", "humidity"),
    ("device6", "light"),
    ("device7", "temperature"),
    ("device8", "pressure"),
    ("device9", "humidity"),
    ("device10", "light"),
    ("device1", "pressure"),
    ("device2", "temperature")
]

sensor_list = []
for entry in sensor_data:
    sensor_list.append(entry[1])

sensor_set = set(sensor_list)
print(sensor_set)

# MARKDOWN ********************

# # Q8. You're developing a program to manage access control for a system Write a Python program to find the set of unique users who have both read and write permissions.

# CELL ********************

access_control_data = [
    ("user1", "read"),
    ("user2", "write"),
    ("user3", "read"),
    ("user4", "write"),
    ("user5", "read"),
    ("user1", "write"),
    ("user2", "read"),
    ("user6", "write"),
    ("user7", "read"),
    ("user8", "write"),
    ("user3", "write"),
    ("user4", "read")
]
user_set = set()
for user_access in access_control_data:
    user_set.add(user_access[0])   

final_list = []
for user in user_set:
    temp_tuple_one = (user,"read")
    temp_tuple_two = (user,"write")
    if temp_tuple_one in access_control_data and temp_tuple_two in access_control_data:
        final_list.append(user)

print(final_list)

# MARKDOWN ********************

# # Q9. You're working on a program to manage product categories. Write a Python program to find the set of unique categories that belong to both electronics and clothing departments.

# CELL ********************

product_categories_data = [
    ("product1", "electronics"),
    ("product2", "clothing"),
    ("product3", "electronics"),
    ("product4", "clothing"),
    ("product5", "electronics"),
    ("product1", "clothing"),
    ("product2", "electronics"),
    ("product6", "clothing"),
    ("product7", "electronics"),
    ("product8", "clothing"),
    ("product4", "electronics"),
    ("product1", "clothing")
]

product_set = set()
for record in product_categories_data:
    product_set.add(record[0])   

final_list = []
for product in product_set:
    temp_tuple_one = (product,"clothing")
    temp_tuple_two = (product,"electronics")
    if temp_tuple_one in product_categories_data and temp_tuple_two in product_categories_data:
        final_list.append(product)

print(final_list)

# MARKDOWN ********************

# # Q10. You're building a program to analyze user preferences. Write a Python program to find the set of unique preferences that are exclusive to each user and not shared with any other user.

# CELL ********************

user_preferences_data = [
    ("user1", "apple"),
    ("user2", "banana"),
    ("user3", "cherry"),
    ("user4", "date"),
    ("user5", "elderberry"),
    ("user6", "date"),
    ("user7", "grape"),
    ("user8", "cherry"),
    ("user9", "kiwi"),
    ("user10", "lemon")
]

first_occur_list = []
second_occur_list = []
for record in user_preferences_data:
    if record[1] not in first_occur_list:
        first_occur_list.append(record[1])
    else:
        second_occur_list.append(record[1])

first_occur_set = set(first_occur_list)
second_occur_set = set(second_occur_list)

print(first_occur_set.difference(second_occur_set))

# MARKDOWN ********************

# # Q11. You're developing a program to manage employee skills. Write a Python program to find the set of unique skills that are possessed by employees across multiple departments.

# CELL ********************

employee_skills_data = [
    ("emp1", "dept1", "Python"),
    ("emp2", "dept2", "Java"),
    ("emp3", "dept1", "SQL"),
    ("emp5", "dept2", "Python"),
    ("emp6", "dept3", "C++"),
    ("emp7", "dept1", "Java"),
    ("emp9", "dept3", "Python"),
    ("emp10", "dept3", "Java")
]

skill_list = []
dept_list = []
sub_list = []
for emp in employee_skills_data:
    skill_list.append(emp[2])
    dept_list.append(emp[1])
    temp_tuple = (emp[1],emp[2])
    sub_list.append(temp_tuple)

skill_set = set(skill_list)
dept_set = set(dept_list)

final_list = []
for skill in skill_set:
    flag = True
    for dept in dept_set:
        temp_tuple = (dept,skill)
        if temp_tuple not in sub_list:
            flag = False
    if flag:
        final_list.append(skill)
print(final_list)

# MARKDOWN ********************

# # Q12. You're developing a program to analyze student performance in exams. Write a Python program to find the set of unique topics that at least 80% of the students scored above 80% in.

# CELL ********************

exam_scores_data = [
    ("student1", "Math", 85),
    ("student2", "Math", 90),
    ("student3", "Math", 78),
    ("student4", "Math", 88),
    ("student5", "Math", 92),
    ("student1", "Science", 80),
    ("student2", "Science", 82),
    ("student3", "Science", 85),
    ("student4", "Science", 79),
    ("student5", "Science", 81),
    ("student1", "History", 75),
    ("student2", "History", 78),
    ("student3", "History", 90),
    ("student4", "History", 85),
    ("student5", "History", 87)
]
subject_marks_dict = {}
for student_data in exam_scores_data:
    if student_data[1] not in subject_marks_dict:
        subject_marks_dict[student_data[1]] = [student_data[2]]
    else:
        subject_marks_dict[student_data[1]].append(student_data[2])
# print(subject_marks_dict)

final_subject_list = []
for item in subject_marks_dict.items():
    count = 0
    for num in item[1]:
        if num >= 80:
            count+=1
    if len(item[1])*.8 <= count:
        final_subject_list.append(item[0])

print(final_subject_list)
    

# MARKDOWN ********************

# # Q13. You're building a program to manage product inventory. Write a Python program to find the set of unique products that are out of stock in all warehouses.

# CELL ********************

inventory_data = [
    ("warehouse1", "product1", 0),
    ("warehouse1", "product2", 10),
    ("warehouse1", "product3", 0),
    ("warehouse2", "product1", 0),
    ("warehouse2", "product2", 5),
    ("warehouse2", "product3", 0),
    ("warehouse3", "product1", 0),
    ("warehouse3", "product2", 8),
    ("warehouse3", "product3", 0),
    ("warehouse4", "product1", 0),
    ("warehouse4", "product2", 0),
    ("warehouse4", "product3", 0)
]
out_of_stock_product = set()
warehouse_set = set()
for product in inventory_data:
    warehouse_set.add(product[0])
    if product[2] == 0:
        out_of_stock_product.add(product[1])

print(product_set)
print(warehouse_set)
final_list = []
for product in product_set:
    flag = True
    for warehouse in warehouse_set:
        temp_tuple = (warehouse,product,0)
        if temp_tuple not in inventory_data:
            flag = False
    if flag:
        final_list.append(product)
print(final_list)

# MARKDOWN ********************

# # Q14. You're working on a program to manage employee training records. Write a Python program to find the set of unique training modules that have been completed by all employees.

# CELL ********************

training_records_data = [
    ("employee1", "module1"),
    ("employee1", "module2"),
    ("employee1", "module3"),
    ("employee2", "module1"),
    ("employee2", "module2"),
    ("employee2", "module3"),
    ("employee3", "module1"),
    ("employee3", "module3"),
    ("employee4", "module1"),
    ("employee4", "module2"),
    ("employee4", "module3")
]

emp_set = set([emp_name[0] for emp_name in training_records_data])
course_set = set([course[1] for course in training_records_data])

print(emp_set)
print(course_set)

final_list = []
for course in course_set:
    flag = True
    for emp in emp_set:
        temp_tuple = (emp,course)
        if temp_tuple not in training_records_data:
            flag = False
    if flag:
        final_list.append(course)
print(final_list)

# MARKDOWN ********************

# # Q15. You're developing a program to analyze website traffic patterns. Write a Python program to find the set of unique pages that were visited by users who spent more than 5 minutes on the website.

# CELL ********************

traffic_data = [
    ("user1", "page1", 6),
    ("user2", "page2", 4),
    ("user3", "page3", 7),
    ("user4", "page1", 8),
    ("user5", "page2", 3),
    ("user6", "page3", 9),
    ("user7", "page1", 10),
    ("user8", "page2", 2),
    ("user9", "page3", 6),
    ("user10", "page1", 5),
    ("user11", "page2", 7),
    ("user12", "page3", 8)
]

page_set = set([page[1] for page in traffic_data])
time_set = set([time[2] for time in traffic_data])
sub_list = [(record[1],record[2]) for record in traffic_data]

final_list = []
for page in page_set:
    flag = True
    for time in time_set:
        temp_tuple = (page,time)
        if temp_tuple not in sub_list:
            flag = False
    if flag:
        final_list.append(page)

print(final_list)
