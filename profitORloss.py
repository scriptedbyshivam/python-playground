# Write a program that will take user input of cost price and selling price and determines whether its a profit or loss

cost = int(input("Enter the cost price "))
sell = int(input("Enter the selling price "))

amt = sell- cost

if amt >0:
    print("Profit",amt)
else:
    print("Loss",amt)