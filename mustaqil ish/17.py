# ## 17. Ikki xonali son raqamlari yig‘indisi
# ### 📝 Shart
# Ikki xonali son berilgan.
# Raqamlar yig‘indisini toping.
# ### 📥 Input
# 43
# ### 📤 Output
# 43 ning raqamlari yig'indisi = 7

import os 
os.system("cls")

son = int(input("son kiriting   "))

a = son // 10
b = son % 10

yigndi = a + b

print(f"{son} ning raqamlar yigndisi = {yigndi}  ")
