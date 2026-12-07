import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

fig, axes = plt.subplots(2, 2, figsize=(10, 10))
fig.patch.set_facecolor('#1a1a2e')

# --- 1. Pixel Smiley Face ---
ax = axes[0, 0]
ax.set_facecolor('#1a1a2e')
grid = [
    [0,0,1,1,1,1,0,0],
    [0,1,1,1,1,1,1,0],
    [1,1,0,1,1,0,1,1],
    [1,1,1,1,1,1,1,1],
    [1,1,0,1,1,0,1,1],
    [1,1,1,0,0,1,1,1],
    [0,1,1,1,1,1,1,0],
    [0,0,1,1,1,1,0,0],
]
colors = ['#FFD700', '#1a1a2e']
for r, row in enumerate(grid):
    for c, val in enumerate(row):
        ax.add_patch(patches.Rectangle((c, 7-r), 1, 1, color=colors[1-val]))
ax.set_xlim(0, 8); ax.set_ylim(0, 8); ax.set_aspect('equal')
ax.axis('off'); ax.set_title('Pixel Smiley', color='white', fontsize=13)

# --- 2. Floating Box Illusion ---
ax = axes[0, 1]
ax.set_facecolor('#1a1a2e')
# Top face
top = plt.Polygon([[2,4],[4,5],[6,4],[4,3]], closed=True, color='#e0e0e0')
# Left face
left = plt.Polygon([[2,4],[4,3],[4,1],[2,2]], closed=True, color='#888888')
# Right face
right = plt.Polygon([[4,3],[6,4],[6,2],[4,1]], closed=True, color='#555555')
for face in [top, left, right]:
    ax.add_patch(face)
ax.set_xlim(0, 8); ax.set_ylim(0, 7); ax.set_aspect('equal')
ax.axis('off'); ax.set_title('Floating Box', color='white', fontsize=13)

# --- 3. Two-Tone Geometric Pattern ---
ax = axes[1, 0]
ax.set_facecolor('#1a1a2e')
cols = ['#e63946', '#457b9d']
n = 6
for r in range(n):
    for c in range(n):
        color = cols[(r + c) % 2]
        # Triangle top-left
        ax.add_patch(plt.Polygon([[c,r],[c+1,r],[c,r+1]], color=color))
        # Triangle bottom-right
        ax.add_patch(plt.Polygon([[c+1,r],[c+1,r+1],[c,r+1]], color=cols[1-(r+c)%2]))
ax.set_xlim(0, n); ax.set_ylim(0, n); ax.set_aspect('equal')
ax.axis('off'); ax.set_title('Two-Tone Triangles', color='white', fontsize=13)

# --- 4. Data-Line Landscape ---
ax = axes[1, 1]
ax.set_facecolor('#0d1b2a')
x = np.linspace(0, 10, 100)
y = 2 + np.sin(x) + 0.5*np.sin(3*x) + 0.3*np.cos(5*x)
ax.fill_between(x, 0, y, color='#2d6a4f', alpha=0.9)
ax.plot(x, y, color='#95d5b2', linewidth=2)
# Stars
rng = np.random.default_rng(42)
sx = rng.uniform(0, 10, 40)
sy = rng.uniform(y.max()+0.2, 5.5, 40)
ax.scatter(sx, sy, color='white', s=5, alpha=0.7)
ax.set_xlim(0, 10); ax.set_ylim(0, 5.5)
ax.axis('off'); ax.set_title('Landscape Ridge', color='white', fontsize=13)

plt.suptitle('Graph Art', color='white', fontsize=16, fontweight='bold')
plt.tight_layout()
plt.savefig('graph_art.png', dpi=150, bbox_inches='tight', facecolor=fig.get_facecolor())
plt.show()
