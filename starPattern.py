# Print the following pattern Write a program to print the following start pattern using the for loop
num = int(input("Enter the number of rows for printing the stars"))

for i in range(num):
    for j in range(0,i+1):
        print("*",end=" ")
    print()

for i in range(num,0,-1):
    for j in range(i-1,0,-1):
        print("*",end=" ")
    print()