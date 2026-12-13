# Write a program to find of n numbers, where n will be provided by user. Eg if the user provides n =10 the output should be 55

num = int(input("Enter the number :"))
a =0
for i in range (1,num+1):
    a +=i

print(a)