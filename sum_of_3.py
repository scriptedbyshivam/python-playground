# Write a program that will give you the sum of 3 digits 
n = int(input("Enter the your three digits"))
a = n%10
num = n//10
b = num%10
c = num//10
print(a+b+c)