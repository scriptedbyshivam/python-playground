# Find the sum of the series upto n terms. Write a program to calculate the sum of series up to n term. For example, if n=5 the series will become 2+22+222+2222+22222 = 24690

# num = int(input("Enter the series length : "))
# n = 2
# ans = 0
# result = 0

# for i in range(1,num+1):
#     ans += n
#     result = result+ans
#     n*=10
# print(result)
    
# alternate way

n = 5
a =2
result = 0

for i in range(1,6):
    y = str(a)*i
    z= "".join((y))
    x = int(z)
    result+=x

print(result)
