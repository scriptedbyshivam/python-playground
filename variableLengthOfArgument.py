# Create a function with variable length of arguments
# Write a program to create function func1() to accept a variable length of arguments and print their value.
# Create a function in such a way that we can pass any number of arguments to this function, and the function should process them and display each argument's value.

# def func1(*args):
#     print("Printing values:")   
#
#                 yaha *args ek unlimited parameter variable hai jisme kitne mai parameter dal sakte hai.yeh return mai tuple banata hai
#     for arg in args:
#         print(arg,end=" ")
#     print()


# func1(20, 40, 60)


# func1(80, 100)

def inputs(*inp):
    print(inp)

inputs(19,39,349)
