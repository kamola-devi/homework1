# ## 11. Kunlarni soat, daqiqa, soniyaga aylantirish
# ### 📝 Shart
# Kunlar soni beriladi.
# Uni soat, daqiqa va soniyaga aylantiring.
# ### 📥 Input
# Kunlar soni: 2
# ### 📤 Output
# 2 kun 48 soatga teng
# 2 kun 2880 daqiqaga teng
# 2 kun 172800 soniyaga teng

import os 
os.system("cls")

kun = int(input("kun kiriting  "))

soat = kun * 24
daqiqa = soat * 60
soniya = daqiqa * 60

print(f"{kun} kun {soat}  soatga teng  ")
print(f"{kun} kun {daqiqa} daqiqaga teng  ")
print(f"{kun} kun {soniya} soniyaga teng  ")

