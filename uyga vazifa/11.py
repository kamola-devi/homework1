# 11. A, B va C sonlari berilgan. Ulardan nechtasi musbat ekanligni aniqlang.

import os 
os.system("cls")

a = int(input("a = > "))
b = int(input("b = > "))
c = int(input("c = > "))

cnt = 0

if a > 0:
    cnt = cnt + 1

if b > 0:
    cnt = cnt + 1

if c > 0:
    cnt = cnt + 1

print(f"ulardan {cnt} tasi musbat son ")