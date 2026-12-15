# Exercise 52: Print the following pattern Write a program to use for loop to print the following reverse number pattern
# 54321
# 4321
# 321
# 21
# 1

num = int(input("Enter a number : "))
for i in range(num,0,-1):
    for j in range(i,0,-1):
        print(j,end="")
    print()