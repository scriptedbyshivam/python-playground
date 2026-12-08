# Check file is empty or not. Write a program to check if the given file is empty or not
import os
size = os.stat("text.txt").st_size

# os Python ka ek built-in module hai.
# Iski help se hum operating system ke saath interact kar sakte hain.


# os.stat() kisi file ki information deta hai.
# .st_size file ki size return karta hai 

if size == 0:
    print("File is empty")
else:
    print("File is not empty")