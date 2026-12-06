#Write a program that will check wheather the number is armstrong number or not

# Ek Armstrong number woh number hota hai jiske sabhi digits ko uske total digits ki power se multiply (raise) karke jodne par wahi number wapas aa jaye.

num = int(input("Enter the number: "))
ak =num 
# this line is important 

n = len(str(num))
total = 0

while num>0:
    a = num%10
    total += a**n
    num//=10

if ak == total:
    print("It is a armstrong Number")
else:
    print("It is not a armstrong Number")
    