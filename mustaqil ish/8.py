# ## 8. 3 xonali sonni teskari yozish
# ### 📝 Shart
# 3 xonali son berilgan.
# Uni teskari tartibda chiqaring.
# ### 📥 Input
# 428
# ### 📤 Output
# 824
import os 
os.system("cls")

son = int(input("3 honnali son kiriting  "))

yuzlar = son // 100
onlar = (son // 10) % 10
birlar = son % 10

print(birlar,onlar,yuzlar)