# Write a program that take a user input of three angles and will find out whether it can form a triangle or not.

num1 = float(input("Enter 1st angle of triangle :"))
num2= float(input("Enter 1st angle of triangle :"))
num3= float(input("Enter 1st angle of triangle :"))

if (num1+num2+num3)==180 and num1>0 and num2>0 and num3>0:
    print("It is a triangle")
else:
    print("It does satisfy triangle condition")