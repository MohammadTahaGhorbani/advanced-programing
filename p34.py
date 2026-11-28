import numpy as np
import matplotlib.pyplot as plt

# Nemoodar 1
zaman = np.linspace(0, 10, 100)
damane = np.sin(zaman)

plt.subplot(1, 3, 1)
plt.plot(zaman, damane)
plt.title("Moj Sinusi")

# Nemoodar 2
rozha = ["Sh", "Yek", "Dosh",
         "Sesh", "Chaha"]
daraje = [20, 23, 25, 22, 28]

plt.subplot(1, 3, 2)
plt.plot(rozha, daraje, marker="o")
plt.title("Daraje Hava")

# Nemoodar 3
mah = ["Farva", "Ordi",
       "Khor", "Tir", "Mordad"]
forosh = [10, 15, 12, 20, 25]

plt.subplot(1, 3, 3)
plt.plot(mah, forosh, marker="o")
plt.title("Forosh")

plt.show()