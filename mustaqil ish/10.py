# ## 10. Hisobni mehmonlarga bo‘lish
# ### 📝 Shart
# Umumiy narx va mehmonlar soni beriladi.
# Har bir kishi qancha to‘lashi kerakligini chiqaring
# ### 📥 Input
# Umumiy narxi: 100
# Mehmon soni: 10
# ### 📤 Output
# Har biri kishi 10 so'mdan to'laydi

import os 
os.system("cls")

son = int(input("Umumiy narxni kirting  "))
son1 = int(input("Mehmonlar sonni   "))

cnt = son // son1

print(f"Har bir kishi {cnt} somdan tolaydi  ")

