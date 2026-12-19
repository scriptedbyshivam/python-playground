# Print the pattern of pyramid 

num = int (input("Enter the pyramid height in terms of rows : "))

for i in range(num):
    for j in range(0,num-i):
        print(end=" ")
    for k in range(0,i+1):
        print("*",end=" ")
    print()