# Print the doward half pyramid Pattern with Star(aterisk)

num = int(input("Enter the height of pattern in terms of rows"))
for i in range(num, 0 ,-1):
    for j in range(0,i):
        print("*",end="")
    print()