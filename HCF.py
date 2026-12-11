# User will provide 2 numbers you have to find the HCF of those 2 numbers
# num1 = int(input("Enter First nubmer : "))
# num2 = int(input("Enter Second Number : "))

# factor1=[]
# factor2 = []

# for i in range(1,num1+1):
#     if num1%i==0:
#         factor1.append(i)

# for i in range(1,num2+1):
#     if num2%i==0:
#         factor2.append(i)

# common = []

# for i in factor1:
#     if i in factor2:
#         common.append(i)

# print(common)
# print("Your Highest common factor is :",max(common))



# num1 = int(input("Enter First nubmer : "))
# num2 = int(input("Enter Second Number : "))


# for i in range(1,max(num1,num2)+1):
#     if num1%i==0 and num2%i==0:
#         a = i

# print(a)

# Python mein loops (for, while) aur conditions (if, else) new scope create nahi karte, lekin functions new local scope create karte hain. isliye 'a ' loop ke bahar bhi access hai means 'a' bhi global varible hai


# more shortest


import math

a = 12
b =18

print("HCF =",math.gcd(a,b))


