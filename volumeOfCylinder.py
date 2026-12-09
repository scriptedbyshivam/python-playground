# Write a program to find the volume of the cylinder. Also find the cost when, the cost of 1 litre of milk is 40 Ruppes.

rad = float(input("Enter the radius of Cylinder : "))
heig = float(input("Enter the height of Cylinder : "))

vol = round(3.14 * (rad**2) * heig,2)

litre = vol/1000
cost = litre * 40

print("Volume of Cylinder is :", vol)
print("Capacity of Cylinder to take milk :",litre,"ltr")
print("Cost of Milk :",cost,"Rs")