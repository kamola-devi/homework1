# 25. X1 va Y1, X2 va Y2 sonlari berilgan. Ular 1-8 oraliqda
# . X1,Y1 va X2,Y2 lar bir xil rangdagi katakdami shuni aniqlang.

import os 
os.system("cls")

x1 = int(input("X1 ni kiriting: "))
y1 = int(input("Y1 ni kiriting: "))

x2 = int(input("X2 ni kiriting: "))
y2 = int(input("Y2 ni kiriting: "))

if (x1 + y1) % 2 == (x2 + y2) % 2:
    print("Bir xil rang")

else:
    print("Har xil rang")