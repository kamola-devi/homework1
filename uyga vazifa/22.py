# 22. To’rt xonalik son berilgan. Uning raqamlari chapga ham o’ngga ham bir xil 
# o’qilishini aniqlang.

import os 
os.system("cls")

son = int(input("4 honali son kirting "))

a = son // 1000
b = son // 100 % 10
c = son // 10 % 10
d = son % 10

if a == d and b == c:
    print("palindrom son")
else :
    print("palindrom emas")    