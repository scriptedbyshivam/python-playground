# Count the total number of digits in a number Write a program to count the total number of digits in a number using a while loop.
# For example, the number is 75869, so the output should be 5.

num = int(input("Enter the number : "))
new = list(str(num))

count = 0

while count<len(new):
    count+=1

print(count)