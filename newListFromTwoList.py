# Create a new list from a two list using the following condition Given a two list of numbers, write a program to create a new list such that the new list should contain odd numbers from the first list and even numbers from the second list.

li1 = [2,3,5,6,8,9]
li2 = [3,2,5,6,8,10]

li3=[]

for i in li1:
    if i%2!=0:
        li3.append(i)


for i in li2:
    if i%2==0:
        li3.append(i)


print(li3)