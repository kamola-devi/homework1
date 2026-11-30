# ## 14. Sonning ko‘paytmalarini chiqarish
# ### 📝 Shart
# x, 2x, 3x, 4x, 5x qiymatlarini `---` bilan ajratib chiqaring.
# ### 📥 Input
# 7
# ### 📤 Output
# 7---14---21---28---35

import os 
os.system("cls")

x = int(input("Son kiriting   "))

print(f"{x*2}---{x*3}---{x*4}---{x*5}")