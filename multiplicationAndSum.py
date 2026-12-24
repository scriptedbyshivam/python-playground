# Calculate the multiplication and sum of two numbers
# Given two integer numbers return their product only if the product is equal to or lower than 1000, else return their sum.

num1 = int(input("Enter the Number : "))
num2 = int(input("Enter the Number : "))
def mul(num1,num2):
    multi = num1*num2
    summ = num1+num2
    if multi<=1000:
        return multi
    else:
        return summ

print(mul(num1,num2))
