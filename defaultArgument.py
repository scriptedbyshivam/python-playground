# Create a function with a default argument Write a program to create a function
# show_employee() using the following conditions.
# It should accept the employee's name and salary and display both. If the salary is missing in the function call then assign default value 9000 to salary

def hello(name, salary="9000"):
    print(f'your name is {name} and salary is {salary}')

hello("Shivam",93000)
hello("Krishna")