#swap the number without using third variable
x = int(input("Enter the first variable"))
y = int(input("Enter the second variable"))

print(f'before swap the value of X ={x} and value of Y= {y}')

x = x+y
y = x-y
x = x-y

print(f'after swap the value of X ={x} and value of Y= {y}')