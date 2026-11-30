# ## 5. 3 ta sonning o‘rta arifmetigi
# ### 📝 Shart
# Foydalanuvchidan 3 ta son qabul qiling.
# Ularning o‘rta arifmetigini chiqaring.
# ### 📥 Input
# son-1: 3
# son-2: 4
# son-3: 5
# ### 📤 Output
# 3, 4 va 5 ning o'rta arifmetigi: 4

import os 
os.system("cls")

a = int(input("Birinchi sonni kiriting  "))
b = int(input("Ikkichi sonni kiriting  "))
c = int(input("Uchinchi sonni kiriting  "))

orta = (a + b + c) // 3

print(f"{a} , {b} , va  {c} ning orta arifmetigi : ", orta  )

