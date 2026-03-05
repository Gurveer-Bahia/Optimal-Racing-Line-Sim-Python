# Optimal Racing Line Simulation

## Overview
This Python project simulates the optimal racing line through a single corner. It calculates the fastest path across the track width by evaluating the trade-off between corner radius and achievable speed.

The simulation visualizes multiple possible paths and highlights the optimal line that minimizes lap time.

## Features
- Computes travel time for multiple paths across a corner.
- Uses a simplified velocity profile to simulate faster speeds on wider paths.
- Visualizes all paths and highlights the optimal racing line using Matplotlib.
- Prints the optimal offset from the inside edge and the minimum corner time.

## Parameters
- `corner_radius` : Radius of the corner (meters)
- `corner_angle` : Corner angle (degrees)
- `track_width` : Track width (meters)
- `v_inner` : Speed at the inner edge of the corner (m/s)
- `v_outer` : Speed at the outer edge of the corner (m/s)
- `num_paths` : Number of paths to simulate across the track width

## Output

Running the simulation produces two key outputs:

1. **Console Output:**  
   - `Optimal path offset from inside` — shows the lateral distance (in meters) from the inner edge of the corner where the fastest path is located.  
   - `Minimum corner time` — the fastest time (in seconds) to traverse the corner along the optimal path.  

2. **Plot:**  
   - **Gray lines** represent all simulated paths across the corner.  
   - **Red line** highlights the optimal racing line, balancing corner radius and achievable speed.  

<img width="798" height="809" alt="image" src="https://github.com/user-attachments/assets/1382f28d-367d-45d0-a4c2-3cfa05d15f14" />
<img width="348" height="55" alt="image" src="https://github.com/user-attachments/assets/3faf86bb-5f16-41e0-8282-c40365e4eec8" />

## How to Run
1. Ensure Python 3.x is installed
2. Install required libraries:
```bash
pip install matplotlib numpy
