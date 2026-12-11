# User will provide 2 numbers you have to find the by LCM of those 2 numbers

# num1 = int(input("Enter the number : "))
# num2 = int(input("Enter another number : "))

# for i in range(max(num1,num2),(num1*num2+1)):
#     if i%num1==0 and i%num2==0:
#         LCM = i
#         break

# print("Least Common Multiplie is :",LCM)


# alternate way
a = int(input("Enter the number : "))
b = int(input("Enter another number : "))

if a>b:
    greater =a 
else:
    greater =b

while(True):
    if greater%a==0 and greater%b ==0:
        LCM = greater
        break
    greater+=1

print(LCM)

# shortcut

# import math

# num1 = int(input("Enter first number: "))
# num2 = int(input("Enter another number: "))

# print("LCM is:", math.lcm(num1, num2))

