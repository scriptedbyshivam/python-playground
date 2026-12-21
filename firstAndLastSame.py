# Check if the first and last number of a list is the same Write a function to return True if the first and last number of a given list is same. If numbers are different then return False.
def check(new_list):
    first = new_list[0]
    last = new_list[-1]

    if first==last:
        return True
    else:
        return False
    
num_List = [10,20,30,50,10]
print("Result is ",check(num_List))