# Write a python program to search a given number from a list
# 

import sys 
li = [2,3,4,6,89,54,10]
num = int(input("Enter the number : "))

for i in li:
    if i == num:
        print("The number is in list")
        sys.exit() #return only function mai use ho sakta hai isliye yaha return use nahi hoga

print("The number is not in list")
    