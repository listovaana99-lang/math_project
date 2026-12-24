import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

angle = 45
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

ax.text(x / 2, -0.12, 'cos', ha='center', color='blue')
ax.text(x + 0.1, y / 2, 'sin', va='center', color='blue')
ax.text(x + 0.05, y + 0.08, f'({x:.2f}, {y:.2f})')

plt.title('Friend: angle 45')
plt.savefig('friend_triangle.png', dpi=120)
print('cos 45 =', round(x, 4))
print('sin 45 =', round(y, 4))