# Reverse a given integer number Given:
# 76542
# Expected output:
# 24567

n = int(input("Enter the number : "))

x = str(n)
y = list(x)[::-1]
print(int("".join(y)))


