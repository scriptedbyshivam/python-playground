# Write a program that can find the factorial of a given number provided by user
num = int(input("Enter the number : "))

fact = 1
if num<0:
    print("your number is integer so we can't do factorial")



for  i in range(num,0,-1):
    fact *=i

print(fact)