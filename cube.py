# calculate the cube of all numbers from t1 to given number. Write a program to rint the cube of all numbers from 1 to given number


num = int (input("Enter the number : " ))
for i in range(1,num+1):
    x = pow(i,3)
    print("{} cube is {}".format(i,x))
    