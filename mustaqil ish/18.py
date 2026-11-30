# ## 18. Uchburchak yuzasi
# ### 📝 Shart
# Asos va balandlik beriladi
# Uchburchak yuzasini toping.
# ### 📥 Input
# asos = 8
# balandlik = 8
# ### 📤 Output
# Uchburchak yuzasi: 32

import os 
os.system("cls")

asos = int(input("asosni kiritng  "))
baland = int(input("balandlikni kiritng "))

cnt = asos * baland // 2

print(f"uchburchak yuzasi : {cnt}")