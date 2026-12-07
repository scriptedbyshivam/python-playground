# Convert Decimal number to octal using print() output formating



# n = int(input("Enter decimal number: "))

# octal = ""

# while n > 0:
#     rem = n % 8
#     octal = str(rem) + octal
#     # octal+=str(rem) agar mai yesa likhta hu toh mera answer reverse mai aayega so isme mughe baad mai octal jodna hoga
#     n = n // 8

# print(octal)

number = 12
print(oct(number)[2:])

#yeh 2 se isliye star hai kyuki starting mai yeh 0o garbage wale deta hai usko na dikha ne ke liye hum direct inder 2 se start karte hai