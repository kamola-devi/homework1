# ## 4. Ism va familiyani chiqarish
# ### 📝 Shart
# Foydalanuvchidan ism va familiya alohida qabul qilinsin.
# Dastur ularni to‘liq va qisqartirilgan ko‘rinishda chiqarsin.
# ### 📥 Input
# Ismingiz: Tesha
# Familiyangiz: Boltayev
# ### 📤 Output
# Boltayev Tesha
# Boltayev T.
import os 
os.system("cls")

surname = input("familyangizni kiriting  ")
name  = input("ismingizni kiriting ")

print(surname ,name[0]  )
print( surname ,name )