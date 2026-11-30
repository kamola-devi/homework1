# ## 6. 3 xonali son raqamlarini ajratish
# ### 📝 Shart
# 3 xonali son berilgan.
# Uning yuzlar, o‘nlar va birlar xonasidagi raqamlarni chiqaring.
# ### 📥 Input
# 948
# ### 📤 Output
# Yuzlar xonasidagi son: 9
# O'nlar xonasidagi son: 4
# Birlar xonasidagi son: 8

import os 
os.system("cls")

son = int(input("Son kiriting  "))


yuzlar = son // 100
onlar = (son // 10) % 10
birlar = son % 10

print("Yuzlar xonasidagi son:", yuzlar)
print("O'nlar xonasidagi son:", onlar)
print("Birlar xonasidagi son:", birlar)




