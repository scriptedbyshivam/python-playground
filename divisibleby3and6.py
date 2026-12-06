#Write a program that will tell wheather the given number is divisible by 3 and 6
num = int(input("Enter the number: "))
if num%3==0 and num%6==0:
    print("It is divisble by 3 and 6")
else:
    print("NOt divisible by 3 and 6")