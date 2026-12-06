# Write a program that will take three digits from the user and the square of each digits
num  = int(input("Enter three digits: "))
a = num%10
n = num//10
b = n%10
c = n//10
print(a**2+b**2+c**2)