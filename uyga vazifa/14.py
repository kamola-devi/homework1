# 14. A va B sonlari berilgan. A va B ni , yani ikkalasi ham toq sonlar ekanligini
# aniqlang

import os 
os.system("cls")

a = int(input("a =>  "))
b = int(input("b =>  "))

if a %2 == 1 and b %2 == 1:
    print("ikkla son ham toq ")

else:
    print(" toq emas ")    