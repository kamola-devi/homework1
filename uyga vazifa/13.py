# 13. A soni berilgan. A ni tub son ekanligni aniqlang.(While)

import os 
os.system("cls")

a = int(input("Son kiriting: "))

i = 2

while i < a:
    if a % i == 0:
        break
    i += 1

if a > 1 and i == a:
    print("Tub son")

else:
    print("Tub son emas")