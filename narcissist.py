# Write a program that will take user input of (4 digits)and check wheather the number is narcissist number or not

# Narcissistic Number and Armstrong Number are the same thing
num = int(input("Enter four digits: "))
a = num%10
n1 = num//10
b = n1%10
n2 = n1//10
c =n2%10
d = n2//10

sum = (a**4+b**4+c**4+d**4)

if sum == num:
    print("Your number is narcissist")
else:
    print("Your number is not narcissist")

