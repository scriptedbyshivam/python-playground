# Write a program to print whether a given number is prime number or not

num = int(input("Enter the Number : "))

if num == 1:
    print("It is not a prime number")

for i in range(2,num):
    if num%i==0:
        print("It is not a prime no.")
        break
else:
    print(num, "It is a prime number")
