# 19. Uch xonalik son berilgan. Uning raqamlari bir xil emasligni aniglang.

import os 
os.system("cls")

a = int(input("uch honali son kiritg  "))

birlik = a % 10
onlik = a // 10 % 10
yuzlik = a // 100

if birlik != onlik and onlik != yuzlik and birlik != yuzlik:
    print("Raqamlari bir xil emas")

else:
    print("Raqamlari bir xil")