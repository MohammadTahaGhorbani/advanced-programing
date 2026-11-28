import numpy as np
import matplotlib.pyplot as plt

x1 = float(input("X shoro: "))
x2 = float(input("X payan: "))

y1 = float(input("Y shoro: "))
y2 = float(input("Y payan: "))

x = np.linspace(x1, x2, 50)
y = np.linspace(y1, y2, 50)

X, Y = np.meshgrid(x, y)

Z = 5*np.sin(X) + 5*np.cos(Y)

fig = plt.figure()
ax = fig.add_subplot(111, projection="3d")

ax.plot_surface(X, Y, Z)

ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")

plt.show()