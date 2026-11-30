# ## 9. A, B, C qiymatlarini almashtirish
# ### 📝 Shart
# A, B va C sonlari berilgan.
# A → B, B → C, C → A ko‘rinishida almashtiring.
# ### 📥 Input
# A = 3
# B = 4
# C = 5
# ### 📤 Output
# A = 5
# B = 3
# C = 4
import os 
os.system("cls")

a = int(input("A ni kiriting  " ))
b = int(input("B ni kiriting  " ))
c = int(input("C ni kiriting  " ))

temp = a
a = c
c = b
b = temp

print("A =>",a)
print("B =>",b)
print("C =>",c)
