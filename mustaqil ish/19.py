# ## 19. Kubidan kvadratini ayirish
# ### 📝 Shart
# Son berilgan.
# Sonning kubidan kvadratini ayiring.
# ### 📥 Input
# 3
# ### 📤 Output
# 18

import os 
os.system("cls")

son = int(input("son kiriting  "))

kub = son * son * son 
kv = son * son
natija = kub - kv

print(natija)