import math
import matplotlib
matplotlib.use('Agg')  # Рисуем без окна
import matplotlib.pyplot as plt

angle = 60
a = math.radians(angle)
x = math.cos(a)
y = math.sin(a)

fig, ax = plt.subplots(figsize=(6, 6))
ax.set_aspect('equal')
ax.set_xlim(-1.2, 1.2)
ax.set_ylim(-1.2, 1.2)
ax.grid(True)

circle = plt.Circle((0, 0), 1, fill=False, color='black')
ax.add_patch(circle)
ax.axhline(0, color='gray')
ax.axvline(0, color='gray')
ax.plot([0, x, x, 0], [0, 0, y, 0], color='blue')
ax.plot(x, y, 'ro')
ax.text(x/2, -0.1, 'cos', ha='center', color='blue')
ax.text(x + 0.08, y/2, 'sin', va='center', color='blue')

plt.title(f'Angle = {angle}°')
plt.savefig('triangle.png')  # Сохраняем в файл
print("Saved triangle.png")