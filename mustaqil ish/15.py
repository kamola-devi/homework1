# ## 15. Uchta son yig‘indisi va o‘rtachasi
# ### 📝 Shart
# 3 ta son qabul qilinadi.
# Yig‘indi va o‘rtacha qiymat chiqarilsin.
# ### 📥 Input
# 10
# 20
# 30
# ### 📤 Output
# O'rtacha 20
# Yig'indisi: 60

import os 
os.system("cls")

a = int(input("a = >   "))

b = int(input("b = >   "))

c = int(input("c = >   "))

ortacha = (a + b + c) // 3

yigindi = a + b + c

print("\n----------------------------------\n")

print(f"ortacha {ortacha}   ")
print(f"yigindi {yigindi}   ")

