# 15. A va B sonlari berilgan. A yoki B ni toq son ekanligini aniqlang.

import os 
os.system("cls")

a = int(input("a =>  "))
b = int(input("b =>  "))

if a %2 == 1 or b %2 == 1:
    print("kamida bitasi toq son  ")

else:
    print("juft son  ")  