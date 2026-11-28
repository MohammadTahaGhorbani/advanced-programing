import matplotlib.pyplot as plt

# Nemoodar 1
hazine = [40, 30, 20, 10]
bakhsh = ["Food", "Rent", "Transport", "Other"]

plt.subplot(1, 3, 1)
plt.pie(hazine, labels=bakhsh, autopct="%1.1f%%")
plt.title("Hazine")

# Nemoodar 2
nomre = [30, 25, 20, 25]
dars = ["Python", "Math", "Physics", "Control"]

plt.subplot(1, 3, 2)
plt.pie(nomre, labels=dars, autopct="%1.1f%%")
plt.title("Dars")

# Nemoodar 3
forosh = [50, 20, 15, 15]
mahsul = ["Mobile", "Laptop", "Tablet", "TV"]

plt.subplot(1, 3, 3)
plt.pie(forosh, labels=mahsul, autopct="%1.1f%%")
plt.title("Forosh")

plt.show()