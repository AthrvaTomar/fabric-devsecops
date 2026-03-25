# Fabric notebook source


# MARKDOWN ********************

# # Dictinary use cases

# MARKDOWN ********************

# Q1. You're developing a program to manage student records. Write a Python program to store student information such as name, age, and grade in a dictionary.
# student_records = {
# 'Alice': {'age': 18, 'grade': 'A'},
# 'Bob': {'age': 17, 'grade': 'B'},
# 'Charlie': {'age': 16, 'grade': 'A-'}
# }

# CELL ********************

student_records_list = [
    ['Alice', 18, 'A'],
    ['Bob', 17, 'B'],
    ['Charlie', 16, 'A-']
]

student_dict = {}
for student in student_records_list:
    record_dict = {"age":student[1],"grade":student[2]}
    student_dict[student[0]] = record_dict

print(student_dict)

# MARKDOWN ********************

# Q2. You're designing a program to manage project tasks and timelines. Write a Python program to store project details such as name, start date, end date, and task assignments in a dictionary. Include functionality to track task progress and completion status.
# project_management = {
# 'Project A': {'start_date': '2024-01-01', 'end_date': '2024-06-30', 'tasks' {'Task 1': {'assignee': 'Alice', 'status': 'Completed'), 'Task 2': {'assignee': 'Bob', 'status': 'In Progress'), 'Task 3': {'assignee': 'Charlie', 'status': 'Pending'}}}.
# 'Project B': {'start_date': '2024-02-15', 'end_date': '2024-08-31', 'tasks': {'Task 1'. {'assignee': 'Alice', 'status': 'In Progress'), 'Task 2': {'assignee': 'David', 'status': 'Pending'}, 'Task s': {'assignee': 'Eve', 'status': 'Completed'}}}
# }

# CELL ********************

def add_project():
    project_name = input("project name :")
    start_date = input("start date :")
    end_date = input("end date :")
    tasks = add_task()
    temp_list = [project_name,start_date,end_date,tasks]
    project_management.append(temp_list)
    # pass

def add_task():
    flag = True
    return_list = []
    while flag:
        task_name = input("task name :")
        assigned_by = input("assigned by :")
        status = input("status :") 
        add_more = input("do you want to add more :")
        if add_more in "Yy":
            pass
        else:
            flag = False
        temp_list = [task_name,assigned_by,status]
        return_list.append(temp_list)
    return return_list
    # pass

project_management = [
    ['Project A', '2024-01-01', '2024-06-30', [
        ['Task 1', 'Alice', 'Completed'],
        ['Task 2', 'Bob', 'In Progress'],
        ['Task 3', 'Charlie', 'Pending']
    ]],
    ['Project B', '2024-02-15', '2024-08-31', [
        ['Task 1', 'Alice', 'In Progress'],
        ['Task 2', 'David', 'Pending'],
        ['Task 3', 'Eve', 'Completed']
    ]]
]

add_project()

project_dict = {}
for project in project_management:
    task_dict = {"assignee":project[3][0][1],"status":project[3][0][2]}
    all_task_dict = {project[3][0][0]:task_dict}
    info_dict = {"Start date":project[1],"end date":project[2],"tasks":all_task_dict}
    project_dict[project[0]] = info_dict

for dic in list(project_dict.items()):
    print(dic)

# MARKDOWN ********************

# Q3. You're developing a program to manage employee details. Write a Python program that allows users to add new employees to the system. Each employee has a unique employee ID and includes attributes such as department and salary

# CELL ********************

def add_emp():
    flag = True
    return_list = []
    while flag:
        emp_name = input("emp name :")
        emp_dept = input("emp_dept :")
        emp_salary = input("emp_salary :")
        add_more = input("do you want to add more :")
        if add_more in "Yy":
            pass
        else:
            flag = False
        temp_list = [emp_name,emp_dept,emp_salary]
        return_list.append(temp_list)
    return return_list

emp_list_of_lists = add_emp()
# print(emp_list_of_lists)
for emp in emp_list_of_lists:
    print(emp)

# MARKDOWN ********************

# Q4 Write a Python program to update the quantity of a specific product in the inventory based on incoming shipments. Include functionality to add new products to the inventory as well.

# CELL ********************

def add_item(product_dict):
    flag = True
    while flag:
        item_name = input("item name :")
        item_quantity = int(input("item prise :"))
        add_more = input("do you want to add more :")
        if add_more in "Yy":
            pass
        else:
            flag = False
        product_dict[item_name] = item_quantity
    return product_dict
def update_quantity(record_dict,name,quantity):
    record_dict[name] += quantity
    return record_dict

product_dict = {"abc":10}

add_item(product_dict)
print("before update: ",product_dict)

print(update_quantity(product_dict,"abc",34))
        

# MARKDOWN ********************

# Q5. You're designing a system to analyze student performance in exams. Write a Python program to calculate the average score of students in a particular subject based on their exam results stored in a dictionary.

# CELL ********************

exam_results = {
    'Alice': {'Math': 85, 'Science': 90},
    'Bob': {'Math': 78, 'Science': 82},
    'Charlie': {'Math': 92, 'Science': 87},
    'David': {'Math': 88, 'Science': 91},
    'Eve': {'Math': 95, 'Science': 89}
}

mark_dict = {}

for exam in exam_results:
    for subject in list(exam_results[exam].items()):
        if subject[0] in mark_dict:
            mark_dict[subject[0]] += subject[1]
        else:
            mark_dict[subject[0]] = subject[1]

for marks in mark_dict:
    mark_dict[marks] /= len(exam_results)

print(mark_dict)


# MARKDOWN ********************

# Q6. You're building a program to manage customer accounts in a bank. Write a Python program to allow customers to deposit or withdraw money from their accounts. Ensure that the balance is updated accordingly, and transaction history is recorded.

# CELL ********************

# account : balance
account_detail = {123456 : 500000}

action = input("debit/credit :")
amount = int(input())

if action == "debit":
    if list(account_detail.values())[0] > amount:
        account_detail[123456] -= amount
    else:
        print("insufficient balance")
    print("currnt balance: ",list(account_detail.values())[0])
elif action == "credit":
    account_detail[123456] += amount
    print("currnt balance: ",list(account_detail.values())[0])


# MARKDOWN ********************

# Q7. You're building a program to manage customer orders in an e- commerce platform. Write a Python program to provide a detailed view of an order, including the list of items purchased, their quantities, and the total amount.

# CELL ********************

flag = True
final_list = []
while flag:
    product_dict = {}
    product = input("product name:")
    quantity = int(input("quantity) :"))
    price = int(input("price :"))
    product_dict["name"] = product
    product_dict["quantity"] = quantity
    product_dict["price"] = price
    final_list.append(product_dict)
    add_more = input("do you wish to add more (y/n) :")
    if add_more != "y":
        flag=False

sum = 0
for record in final_list:
    sum += record["price"]*record["quantity"]

print(final_list)
print("total cost is :",sum)

# MARKDOWN ********************

# Q8. You're developing a program to manage product details in an online store. Write a Python program to allow users to search for products by their attributes such as name, category, or price range. Return a list of products matching the search criteria.

# CELL ********************

product_dict = {
    "name1": {"category":"ct1", "price":123},
    "name2": {"category":"ct2", "price":222},
    "name3": {"category":"ct3", "price":323},
    "name4": {"category":"ct1", "price":424},
    "name5": {"category":"ct2", "price":525},
    "name6": {"category":"ct3", "price":626},
    "name7": {"category":"ct4", "price":727},
}

choice = int(input("1 for search by name, 2 for search by category, 3 for search by price range"))

answer_list = []
if choice == 1:
    word = input("enter the word :")
    for name in product_dict:
        if name == word:
            answer_list.append(name)

elif choice == 2:
    word = input("enter the word :")
    for name in product_dict:
        if product_dict[name]["category"] == word:
            answer_list.append(name)

elif choice == 3:
    start = int(input("enter start of range :"))
    end = int(input("enter end of range :"))
    for name in product_dict:
        if start<product_dict[name]["price"]<end:
            answer_list.append(name)

print(answer_list)

# MARKDOWN ********************

# Q9. You're building a program to manage customer orders in an e- commerce platform. Write a Python program to retrieve the total number of orders placed by each customer. Utilize built-in dictionary functions to efficiently aggregate order data.

# CELL ********************

list_of_dict_of_orders = [
    {"order_id": "order1", "cust_id": 1, "order_list": ["apple", "mango", "banana", "lichi"]},
    {"order_id": "order2", "cust_id": 2, "order_list": ["apple", "mango"]},
    {"order_id": "order3", "cust_id": 4, "order_list": ["apple", "mango", "banana", "lichi", "orange"]},
    {"order_id": "order4", "cust_id": 4, "order_list": ["apple", "mango", "lichi"]},
    {"order_id": "order5", "cust_id": 1, "order_list": ["apple", "mango", "banana", "lichi"]},
    {"order_id": "order6", "cust_id": 2, "order_list": ["apple", "mango", "banana", "lichi", "watermelon"]},
    {"order_id": "order7", "cust_id": 3, "order_list": ["mango", "banana", "lichi"]}
]

temp_dict = {}
for log in list_of_dict_of_orders:
    if log["cust_id"] not in temp_dict:
        temp_dict[log["cust_id"]]=len(log["order_list"])
    else:
        temp_dict[log["cust_id"]]+=len(log["order_list"])

print(temp_dict)

# MARKDOWN ********************

# Q10. You're working on a program to analyze sales data. Write a Python program to calculate the total revenue generated from sales and determine the best-selling product based on the quantity sold using built-in dictionary functions.
# Additionally, provide functionality to calculate the total profit margin by considering the cost price of each product.

# CELL ********************

sales_data = [
    {"product_id": 1, "product_name": "Laptop", "quantity_sold": 5, "sale_price": 1000, "cost_price": 800},
    {"product_id": 2, "product_name": "Smartphone", "quantity_sold": 10, "sale_price": 500, "cost_price": 300},
    {"product_id": 3, "product_name": "Tablet", "quantity_sold": 7, "sale_price": 300, "cost_price": 200},
    {"product_id": 4, "product_name": "Headphones", "quantity_sold": 15, "sale_price": 100, "cost_price": 50},
    {"product_id": 5, "product_name": "Smartwatch", "quantity_sold": 8, "sale_price": 200, "cost_price": 150},
    {"product_id": 6, "product_name": "Camera", "quantity_sold": 3, "sale_price": 700, "cost_price": 500},
    {"product_id": 7, "product_name": "Printer", "quantity_sold": 4, "sale_price": 150, "cost_price": 100},
    {"product_id": 8, "product_name": "Monitor", "quantity_sold": 6, "sale_price": 250, "cost_price": 180},
    {"product_id": 9, "product_name": "Keyboard", "quantity_sold": 12, "sale_price": 50, "cost_price": 30},
    {"product_id": 10, "product_name": "Mouse", "quantity_sold": 20, "sale_price": 25, "cost_price": 15}
]

def total_sales(sales_data):
    sum = 0
    for log in sales_data:
        sum += log["sale_price"]
    return sum

print(total_sales(sales_data))

def best_selling(sales_data):
    quantity_list = []
    for log in sales_data:
        quantity_list.append(log["quantity_sold"])
    max_val = max(quantity_list)
    for log in sales_data:
        if max_val == log["quantity_sold"]:
            return log["product_id"]

print(best_selling(sales_data))

def margin(sales_data):
    profit_list = []
    for log in sales_data:
        profit = log["quantity_sold"]*(log["sale_price"]-log["cost_price"])
        profit_list.append(profit)
    sum = 0
    for num in profit_list:
        sum += num
    
    return sum

print(margin(sales_data))

# MARKDOWN ********************

# Q11. You're developing a program to manage product details in an online store. Write a Python program to allow users to search for products by their attributes such as name, category, or price range using built-in dictionary functions. Return a list of products matching the search criteria sorted by their prices in ascending order.

# CELL ********************

product_dict = {
    "name1": {"category":"ct1", "price":123},
    "name2": {"category":"ct2", "price":622},
    "name3": {"category":"ct3", "price":723},
    "name4": {"category":"ct1", "price":424},
    "name5": {"category":"ct2", "price":525},
    "name6": {"category":"ct3", "price":226},
    "name7": {"category":"ct4", "price":327},
}

choice = int(input("1 for search by name, 2 for search by category, 3 for search by price range"))

answer_list = []
if choice == 1:
    word = input("enter the word :")
    for name in product_dict:
        if name == word:
            answer_list.append((name,product_dict[name]["price"]))

elif choice == 2:
    word = input("enter the word :")
    for name in product_dict:
        if product_dict[name]["category"] == word:
            answer_list.append((name,product_dict[name]["price"]))

elif choice == 3:
    start = int(input("enter start of range :"))
    end = int(input("enter end of range :"))
    for name in product_dict:
        if start<product_dict[name]["price"]<end:
            answer_list.append((name,product_dict[name]["price"]))

answer_list = sorted(answer_list,key = lambda index: index[1])
print(answer_list)

# MARKDOWN ********************

# Q12. You're building a program to manage customer orders in an e- commerce platform. Write a Python program to provide a detailed view of an order, including the list of items purchased, their quantities, and the total amount. Additionally, include functionality to calculate the total discount applied to the order using built-in dictionary functions.

# CELL ********************

orders = [
    {
        "order_id": 1,
        "customer_name": "Alice",
        "items": [
            {"item_name": "Laptop", "quantity": 1, "price": 1000, "discount": 50},
            {"item_name": "Mouse", "quantity": 2, "price": 50, "discount": 5}
        ]
    },
    {
        "order_id": 2,
        "customer_name": "Bob",
        "items": [
            {"item_name": "Smartphone", "quantity": 1, "price": 600, "discount": 70},
            {"item_name": "Headphones", "quantity": 1, "price": 100, "discount": 10}
        ]
    },
    {
        "order_id": 3,
        "customer_name": "Charlie",
        "items": [
            {"item_name": "Tablet", "quantity": 2, "price": 300, "discount": 30},
            {"item_name": "Charger", "quantity": 3, "price": 20, "discount": 2}
        ]
    }
]

individual_payment = []
for log in orders:
    total_price = 0
    for item in log["items"]:
        total_price += (item["quantity"]*item["price"])*(item["discount"]/100)
    individual_payment.append({"customer_name":log["customer_name"], "total price":total_price})
print(individual_payment)

total_sales = 0
for record in individual_payment:
    total_sales += record["total price"]

print(total_sales)

# MARKDOWN ********************

# Q13. You're developing a program to manage student records for a university. Write a Python program that allows administrators to perform various operations such as adding new students, updating their details, and removing students from the system. Additionally, provide functionality to retrieve the student with the highest GPA.

# CELL ********************

student_data = []

def add_student():
    std_id = input("id :")
    std_name = input("name :")
    std_gpa = input("GPA :")
    student_data.append({"std_id":std_id,"std_name":std_name,"std_gpa":std_gpa})

def update_student():
    std_id = input("id :")
    std_name = input("New name :")
    std_gpa = input("New GPA :")
    temp_flag = True
    for log in student_data:
        if std_id == log["std_id"]:
            log["std_gpa"] = std_gpa
            log["std_name"] = std_name
            temp_flag = False
    if temp_flag:
        print("no student with given id")

def remove_student():
    std_id = input("id :")
    temp_flag = True
    for log in student_data:
        if std_id == log["std_id"]:
            student_data.remove(log)
            temp_flag = False
    if temp_flag:
        print("no student with given id")

def get_top_std():
    # sorted_student_data
    for log in student_data:
        sorted_student_data = sorted(student_data, key = lambda log: log["std_gpa"])
        top_std = student_data[-1]
    print(top_std)

flag = True
while flag:
    choice = input("""1 to add, 2 to update, 3 to remove, 4 to get highest gpa student,
                    5 to get all student data, 6 to exit :""")
    if choice == "1":
        add_student()
    elif choice == "2":
        update_student()
    elif choice == "3":
        remove_student()
    elif choice == "4":
        get_top_std()
    elif choice == "5":
        print(student_data)
    elif choice == "6":
        break
    else:
        print("enter valid number")

# MARKDOWN ********************

# Q14. You're working on a program to manage a library catalog. Write a Python program to provide a summary of books in the library, including the total number of books, the average rating per book, and the book with the highest rating. Additionally, include functionality to search for books by their genre.

# CELL ********************

library_catalog = [
    {"title": "To Kill a Mockingbird", "author": "Harper Lee", "genre": "Fiction", "rating": [4.8, 4.7, 4.9]},
    {"title": "1984", "author": "George Orwell", "genre": "Dystopian", "rating": [4.7, 4.6, 4.8]},
    {"title": "The Great Gatsby", "author": "F. Scott Fitzgerald", "genre": "Classic", "rating": [4.5, 4.4, 4.6]},
    {"title": "The Catcher in the Rye", "author": "J.D. Salinger", "genre": "Classic", "rating": [4.3, 4.2, 4.4]},
    {"title": "The Hobbit", "author": "J.R.R. Tolkien", "genre": "Fantasy", "rating": [4.9, 4.8, 5.0]},
    {"title": "Pride and Prejudice", "author": "Jane Austen", "genre": "Romance", "rating": [4.0, 4.0, 4.0]},
    {"title": "The Lord of the Rings", "author": "J.R.R. Tolkien", "genre": "Fantasy", "rating": [4.9, 4.8, 5.3]},
    {"title": "Harry Potter and the Sorcerer's Stone", "author": "J.K. Rowling", "genre": "Fantasy", "rating": [4.8, 4.7, 4.9]},
    {"title": "The Da Vinci Code", "author": "Dan Brown", "genre": "Thriller", "rating": [4.4, 4.4, 4.4]},
    {"title": "The Alchemist", "author": "Paulo Coelho", "genre": "Adventure", "rating": [4.7, 4.6, 4.8]}
]

def total_book():
    return len(library_catalog)

def avg_rating():
    avg_rating_list = []
    for log in library_catalog:
        sum = 0
        for rating in log["rating"]:
            sum += rating
        avg = sum/len(log["rating"])
        avg_rating_list.append(avg)
    return (avg_rating_list)

def highest_rating():
    temp_list = avg_rating()
    max_val = max(temp_list)
    return max_val

def search():
    answer_list = []
    word = input("enter the word :")
    for log in library_catalog:
        if log["genre"] == word:
            answer_list.append((log["title"]))
    return answer_list

print(total_book())
print(avg_rating())
print(highest_rating())
print(search())

# MARKDOWN ********************

# Q15. You're building a program to manage a fleet of vehicles for a transportation company. Write a Python program to provide a detailed view of each vehicle in the fleet, including its type, model, and current status. Additionally, include functionality to update the status of a vehicle and remove it from the fleet if necessary. 

# CELL ********************

fleet = [
    {"id": 1, "type": "Truck", "model": "Ford F-150", "status": "Available"},
    {"id": 2, "type": "Van", "model": "Mercedes-Benz Sprinter", "status": "In Service"},
    {"id": 3, "type": "Car", "model": "Toyota Camry", "status": "Available"},
    {"id": 4, "type": "Truck", "model": "Chevrolet Silverado", "status": "Under Maintenance"},
    {"id": 5, "type": "Van", "model": "Ford Transit", "status": "Available"},
    {"id": 6, "type": "Car", "model": "Honda Accord", "status": "In Service"},
    {"id": 7, "type": "Truck", "model": "Ram 1500", "status": "Available"},
    {"id": 8, "type": "Van", "model": "Nissan NV200", "status": "Under Maintenance"},
    {"id": 9, "type": "Car", "model": "Tesla Model 3", "status": "Available"},
    {"id": 10, "type": "Truck", "model": "GMC Sierra", "status": "In Service"}
]

def update_status():
    veh_id = int(input("enter id :"))
    new_status = input("enter new status :")
    for log in fleet:
        if veh_id == log["id"]:
            log.update({"status":new_status})
        print(log)

def remove():
    veh_id = int(input("enter id :"))
    for log in fleet:
        if veh_id == log["id"]:
            fleet.remove(log)
    print(fleet)

update_status()
remove()

# CELL ********************

