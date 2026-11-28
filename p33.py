import matplotlib.pyplot as plt

# Nemoodar 1
daneshjoo = ["Ali", "Reza", "Sara", "Mina"]
nomre = [18, 15, 20, 17]

plt.subplot(1, 3, 1)
plt.bar(daneshjoo, nomre)
plt.title("Nomre Daneshjo")

# Nemoodar 2
mive = ["Sib", "Moz", "Portegal", "Angoor"]
tedad = [10, 15, 8, 12]

plt.subplot(1, 3, 2)
plt.bar(mive, tedad)
plt.title("Tedad Mive")

# Nemoodar 3
mahsul = ["Laptop", "Mobile", "Tablet", "TV"]
forosh = [20, 35, 15, 25]

plt.subplot(1, 3, 3)
plt.bar(mahsul, forosh)
plt.title("Forosh Mahsulat")

plt.show()