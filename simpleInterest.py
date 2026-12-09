# Write a program to find the simple interest when the value of principle, rate of interest and time period is given 

pri = float(input("Enter the pricipal amount : "))
rat = float(input("Enter the interest : "))
time = int(input("Enter time period : "))

SI = (pri*rat*time)/100
print(f'Simple Interest is = {SI}')

total_Amount = SI + pri

print("Total amount is =",total_Amount)