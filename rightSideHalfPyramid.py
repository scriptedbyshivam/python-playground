# Print the right half side of the pyramid

num = int(input("Enter the height of the pyramid in the terms of rows : "))
for i in range(num):
    for j in range(i+1):
        print("*",end="")
    print()
