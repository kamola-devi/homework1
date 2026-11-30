# 21. Uch xonalik son berilgan. Uning raqamlari o’sish yoki kamayish tartibidami
# aniqlang.

import os 
os.system("cls")

son = int(input("3 honali son kirtng "))

a = son // 100
b = son // 10 % 10
c = son % 10

if a < b < c:
    print("o'sish tartbda ")
elif a > b > c:
    print("Kamayish tartibida")
else:
    print("Tartibda emas")    