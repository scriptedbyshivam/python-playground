# Check Palindrome Number. Write a program to check if the given number is a palidrome number or not

# Aisa number jo ulta (reverse) karne par bhi same rahe, use Palindrome Number kehte hain.

num = int(input("Enter the number : "))
rev = str(num)[::-1]

print("reverse of your number is: ",rev)

if num == int(rev):
    print(f"{num} is a palindrome number")
else:
    print(f'{num} is not a palindrome number')


# reverse = 0
# orginal = num
# while num>0:
#     a = num%10
#     reverse = reverse*10+a
#     num//=10

# if reverse == orginal:
#     print("Palindrome number")
# else:
#     print("Not Palindrome number")