# // ## 7. 2 xonali sonni teskari qilish
# // ### 📝 Shart
# // 2 xonali son berilgan.
# // Raqamlar o‘rni almashtirilib chiqarilsin.
# // ### 📥 Input
# // 45
# // ### 📤 Output
# # 54
import os 
os.system("cls")

son = int(input("2 honali son kiriting  "))

onlar = son // 10
birlar = son % 10

print(birlar,onlar)
