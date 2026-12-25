# Assign a different name to function and call it through the new name
# Below is the function display_student(name, age). Assign a new name show_student(name, age) to it and call it using the new name.

def hello(name,age):
    print("Your Name is {} and your age is {}".format(name,age))

new = hello
new("Shivam",19)