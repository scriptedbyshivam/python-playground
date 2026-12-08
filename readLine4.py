# Read line number 4 from the following line 

with open("text.txt",'r') as rd:
    lines = rd.readlines()

    print(lines[3])