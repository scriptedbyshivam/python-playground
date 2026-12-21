# Write a program that keeps on accepting a number from the user until the user enters Zero. Display the sum and average of all the numbers.

num = int(input("Enter the number : "))
total = 0
count = 0 
avg = 0

while True:
    if num!=0:
        total+=num
        count+=1
        avg = total/count
        num = int(input("enter the another number : "))
    else:
        print("Thank You")
        break

print("Sum of All Numbers ",total)
print("Average of all Numbers ",avg)