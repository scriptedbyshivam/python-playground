#Write a program to find the euclidean distance between two coordinates
# euclidean distance -Agar tumhare paas 2 points hain, toh unke beech ki shortest straight-line distance ko Euclidean Distance kehte hain.
import math
# x1 = int(input())
# x2 = int(input())
# y1 = int(input())
# y2 = int(input())

# dis = math.sqrt((x2-x1)**2 + (y2-y1)**2)

# print(dis)

x1 = float(input("x1: "))
y1 = float(input("y1: "))

x2 = float(input("x2: "))
y2 = float(input("y2: "))

point1 = [x1,y1]
point2 = [x2,y2]

print('Euclidean distance will be: ',round(math.dist(point1,point2),2))