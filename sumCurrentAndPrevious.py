# Print the sum of the current number and the previous number. Write a program to iterate the first 10 numbers and in each iteration, print the sum of the current and previous number.

previous_number = 0

for i in range(1,11):
    x = i+previous_number
    previous_number =i

    print(x ,end = " ")