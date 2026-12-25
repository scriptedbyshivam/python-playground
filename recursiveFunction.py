# Create a recursive function
# A] Write a program to create a recursive function to calculate the sum of numbers from 0 to 10.
# A recursive function is a function that calls itself again and again.

def add(num):
    if num==0:
        return 0
    else:
        return num+add(num-1)
print(add(10))
        
    