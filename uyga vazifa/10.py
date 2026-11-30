# 10. A, B va C sonlari berilgan. B soni, A va C ni o’rtasidami yoki yoq aniqlang.

import os 
os.system("cls")

a = int(input("a = > "))
b = int(input("b = > "))
c = int(input("c = > "))

if a < b < c or c < b < a:
    print("togri  b  ortada  ")

else:
    print("togri kelmaydi  ")    