# ## 16. Xizmat haqqi hisoblash
# ### 📝 Shart
# Ovqat narxi va xizmat foizi beriladi.
# Xizmat haqqi va umumiy summani chiqaring.
# ### 📥 Input
# 40000
# 20
# ### 📤 Output
# Xizmat haqqi 8000 so'm
# Hammasi 48000 so'm bo'ladi

import os 
os.system("cls")

narx = int(input("narxni kiriting  "))
foiz = int(input("ximzat foizni kiriting  "))

cnt = narx * foiz // 100
hammasi = cnt + narx

print(f"xizmat haqqi {cnt}  som      ")
print(f"Hammasi {hammasi} som boladi ")