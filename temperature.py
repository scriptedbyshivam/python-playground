# Write a program that will determine weather when the value of temperature and humidity is provided by the user.
temp = float(input("Enter the Temperature : "))
humdity = float(input("Enter the humdity : "))

if temp>=30 and humdity>=90:
    print("Hot and Humid")
elif temp>=30 and humdity<90:
    print("Hot")
elif temp<30 and humdity>=90:
    print("Cold and Humid")
elif temp<30 and humdity<90:
    print("Cold")
    
    