# 23. X va Y sonlari berilgan. Bu sonlar koordinata o’qining qaysi chorakgida ekanligni aniqlang.

import os 
os.system("cls")

x = int(input("x = > "))
y = int(input("y = > "))

if x > 0 and y > 0:
    print("1-chorak")

elif x < 0 and y > 0:
    print("2-chorak")

elif x < 0 and y < 0:
    print("3-chorak")

elif x > 0 and y < 0:
    print("4-chorak")

else:
    print("Nuqta koordinata o'qida joylashgan")