# Calculate income tax for the given income by adhering to the below rules first 10k--> 0% second 10 --> 10% remaining-->20%

num = int(input("Enter your income : "))

if num<=10000:
    print("Zero Tax you have to pay")
else:
    a = abs(num - 10000)
    if a<=10000:
        tax = a*0.1
    else:
        b = a - 10000
        tax = 1000+(b*0.2)
        # yaha 1000 isliye jodna pad raha hai kyuki yeh second time hum 10000 minus kar rahe toh hume first time wale 10000 ka 10% bhi jodna hoga joki 1000 hai 
        print("Your Tax is",tax)