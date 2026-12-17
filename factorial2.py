# Find the factorial of a given number Write a program to use the loop to find the factorial of a given number.

num = int(input("Enter the number : "))

fact = 1

for i in range(num,0,-1):
    fact = fact*i

print(fact)
