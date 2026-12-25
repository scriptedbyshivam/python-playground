# Write a program to create a recursive function to calculate the factorial of numbers from 0 to 10.
# A recursive function is a function that calls itself again and again.
def fact (num):
    if num ==1:
        return 1
    return num*fact(num-1)

print(fact(5))