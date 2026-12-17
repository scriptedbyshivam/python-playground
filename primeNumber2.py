# Write a program to display all prime numbers within a range
# Note: A Prime Number is a number which only divisible by one and number itself.but 1 is not prime number
def prime(n):
    if n==1:
        return False

    li = []

    for i in range(1,n+1):
        if n%i==0:
            li.append(i)

    if len(li)<=2:
        return True
    else:
        return False
        

            


num1 = int(input("Enter the number : "))
num2 = int(input("Enter the number : "))

for i in range(num1,num2):
    if prime(i)==True:
        print(i,end=" ")