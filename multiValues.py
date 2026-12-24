# Return multiple values from a function
# Write a program to create function calculation() such that it can accept two variables and calculate addition and subtraction. Also, it must return both addition and subtraction in a single return call.

num1 = int(input("Enter the Number: "))
num2 = int(input("Enter the Number: "))

def multiValues(n1, n2):
    x = n1 + n2
    y = n1 - n2
    return x, y

addition, subtraction = multiValues(num1, num2)

print(f"Addition is {addition}")
print(f"Subtraction is {subtraction}")
