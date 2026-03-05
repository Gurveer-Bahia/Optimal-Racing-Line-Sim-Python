import numpy as np
import matplotlib.pyplot as plt

# Track parameters
corner_radius = 15       # meters
corner_angle = 90        # degrees, 90° turn
track_width = 10         # meters
mu = 1.6                 # tire friction coefficient
g = 9.81                 # m/s^2
num_paths = 50           # number of paths to simulate across track width

offsets = np.linspace(0, track_width, num_paths)
lap_times = []

# Introduce a velocity profile to simulate entry/exit speed trade-off
v_outer = 50  # max speed achievable at the outside of the corner
v_inner = 20  # min speed at the inside of the corner

for offset in offsets:
    # Instead of linear, use a realistic speed curve: slower inside, faster mid, slower outside
    mid = track_width / 2
    # Gaussian-like speed profile to favour middle
    sigma = track_width / 4
    v = v_inner + (v_outer - v_inner) * np.exp(-((offset - mid)**2) / (2 * sigma**2))
    
    # Arc length along the corner
    arc_length = np.radians(corner_angle) * (corner_radius + offset)
    
    # Lap time
    lap_times.append(arc_length / v)

lap_times = np.array(lap_times)
optimal_index = np.argmin(lap_times)
optimal_offset = offsets[optimal_index]

# Plot corner
theta = np.linspace(0, np.radians(corner_angle), 100)
plt.figure(figsize=(8,8))

# Draw all possible paths
for offset in offsets:
    x = (corner_radius + offset) * np.cos(theta)
    y = (corner_radius + offset) * np.sin(theta)
    plt.plot(x, y, color='gray', alpha=0.5)

# Highlight optimal path
x_opt = (corner_radius + optimal_offset) * np.cos(theta)
y_opt = (corner_radius + optimal_offset) * np.sin(theta)
plt.plot(x_opt, y_opt, color='red', linewidth=3, label=f'Optimal Line ({optimal_offset:.1f} m)')

plt.xlabel("X (m)")
plt.ylabel("Y (m)")
plt.title("Racing Line Optimisation")
plt.axis('equal')
plt.grid(True)
plt.legend()
plt.show()

print(f"Optimal path offset from inside: {optimal_offset:.2f} m")
print(f"Minimum corner time: {lap_times[optimal_index]:.2f} s")