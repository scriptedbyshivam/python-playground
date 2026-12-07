# Accept a list of 5 float numbers as an input from the user
li = []
while len(li)<5:
    n = float(input("Enter the number: "))
    li.append(n)

print(li)