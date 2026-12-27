#Print the first 20 numbers of a Fibonacci series
num = int(input("Enter the Number : "))

def fibo(n):
    a = 0
    b =1
    count = 0
    if n ==1:
        print(a)
    elif n<=0:
        print("Invalid number")
    else:
        while count<n:
            print(a,end=" ")
            c = a+b
            a = b
            b = c

            count+=1
            
fibo(num)

