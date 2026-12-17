# Display Fibonacci series up to 10 terms The Fibonacci Sequence is a series of numbers. The next number is found by adding up the two numbers before it. The first two numbers are 0 and 1.

num  = 0
num1 = 1
for i in range(10):
    
    print(num,end=" ")
    new = num + num1

    num = num1
    num1 = new