# Write a program that will tell the number of dogs and chicken are there when the user will provide the value of total heads and legs.

head = int(input("Enter the Number of Heads "))
legs = int(input("Enter the number of legs "))

if head/legs ==0.25:
    dog = legs/4
    print("Number of Dogs",dog)
elif head/legs ==0.5:
    chicken = legs/2
    print("Number of Chicken",chicken)
    