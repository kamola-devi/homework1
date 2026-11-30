# 24. X va Y sonlari berilgan. Ular shaxmat doskasi koordinatalari (X va Y , 1-8 oraliqda).
# (1, 1) koordinatani qora katak deb olsak, X va Y qaysi rangdagi
# katakda joylashgan.

import os 
os.system("cls")

x = int(input("X ni kiriting: "))
y = int(input("Y ni kiriting: "))

if (x + y) % 2 == 0:
    print("Qora")

else:
    print("Oq")

