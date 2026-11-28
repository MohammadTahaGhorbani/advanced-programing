import numpy as np
import matplotlib.pyplot as plt

# Nemoodar 1
reshteha = ["Math", "Python", "Physics", "English", "Control"]
nomre = [18, 15, 17, 12, 20]

# Nemoodar 2
varzesh = ["Speed", "Power", "Stamina", "Balance", "Skill"]
emtiاز = [8, 9, 7, 6, 10]

# Nemoodar 3
vizhegi = ["Gheymat", "Keifiat", "Sorat", "Zibayi", "Masraf"]
emتیاز = [7, 9, 8, 10, 6]

fig = plt.figure()

# Nemoodar 1
zavie = np.linspace(0, 2*np.pi, 5, endpoint=False).tolist()

nomre.append(nomre[0])
zavie1 = zavie + zavie[:1]

ax1 = fig.add_subplot(1, 3, 1, polar=True)
ax1.plot(zavie1, nomre)
ax1.fill(zavie1, nomre, alpha=0.2)
ax1.set_xticks(zavie)
ax1.set_xticklabels(reshteha)
ax1.set_title("Daneshjo")

# Nemoodar 2
emتیاز2 = emtiاز + emtiاز[:1]

ax2 = fig.add_subplot(1, 3, 2, polar=True)
ax2.plot(zavie1, emتیاز2)
ax2.fill(zavie1, emتیاز2, alpha=0.2)
ax2.set_xticks(zavie)
ax2.set_xticklabels(varzesh)
ax2.set_title("Varzesh")

# Nemoodar 3
emتیاز3 = [7, 9, 8, 10, 6]
emتیاز3.append(emتیاز3[0])

ax3 = fig.add_subplot(1, 3, 3, polar=True)
ax3.plot(zavie1, emتیاز3)
ax3.fill(zavie1, emتیاز3, alpha=0.2)
ax3.set_xticks(zavie)
ax3.set_xticklabels(vizhegi)
ax3.set_title("Mahsul")

plt.show()