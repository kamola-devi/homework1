# 18. A soni berilgan. Uni toq va 3 xonlik son ekanligini aniqlang.

import os 
os.system("cls")

a = int(input("a  =>  "))



if a %2 == 1 and 100 <= a <= 999:
    print("toq va uch honali son  ")

else :
    print("toq yoki uch honali  emas  ") 