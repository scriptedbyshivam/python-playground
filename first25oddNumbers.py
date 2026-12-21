# Write a program to print the first 25 odd numbers
count =0
print("First 25 odd numbers are:")
for i in range(1,101):
    if count<25:
        if i%2!=0:
            print(i,end=" ")
            count+=1

    