# Write a program that will give you the in hand salary after deduction of HRA(10%)
# DA(5%),
# PF(3%),
# and tax
# (if salary is between 5-10 lakh-10%),
# (11-20lakh-20%),
# (20<_-30%)
# (0-1lakh print k).

slary = int(input("Enter the Salary "))

if slary in range(500000,1000000):
    slary = slary - (slary*0.1)
elif slary in range(1000000,2000000):
    slary = slary - (slary*0.2)
elif slary in range(2000000,3000000):
    slary = slary - (slary*0.3)
else:
    print("No tax to pay!")

print("Salary after cutting the Tax", slary)

Hra = slary*0.1
Da = slary*0.05
Pf = slary*0.03

final = slary - (Hra+Da+Pf)

if final in range(1000,99999):
    print("Final Salary is ",final/1000,"k")
else:
    print("Final Salary is", final)