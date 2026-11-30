# 20. -999 dan 999 oraligida son berilgan. Uni musbat yoki manfiyligni va nechi xonaligini
# aniqlang.

import os 
os.system("cls")

a = int(input("son kiritng "))

if 100 <= a <= 999:
    print("musbat 3 honali son  ")

elif -999 <= a <= -100:
    print("manfiy 3 honali son ")

else:
    print("ikklasi ham hato ")        