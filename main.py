#Generating the Synthetic Telemetry Data
import numpy as np 
import matplotlib.pyplot as plt 
import pandas as pd
import os

#1. Creating a time array from 0 to 60 seconds of 600 points.
time = np.linspace(0,60,600)

# 2. Simulate Velocity (in m/s) using a sine wave + noise to mimic acceleration and braking
# A car speeds up on straights and slows down for corners
velocity = 30 + 15 * np.sin(time / 2) + np.random.normal(0, 0.5, 600)



# 3. Derive Throttle and Brake percentages based on velocity changes.
# If velocity is increasing, throttle is high. If decreasing, brake is high.
# We know the formula for {Raw Throttle} = 20.({velocity_gradient}) + 50.
# We know the formula for {Raw Brake} = -25.({velocity_gradient}) + 0.
velocity_gradient = np.gradient(velocity)
throttle = np.clip(50 + (velocity_gradient * 20), 0, 100)
brake = np.clip(0 - (velocity_gradient * 25), 0, 100)

# 4. Simulate G-Forces (Lateral G for turning, Longitudinal G for accel/braking)
long_g = velocity_gradient / 9.81 # Acceleration divided by gravity
lat_g = 1.5 * np.cos(time / 3) + np.random.normal(0, 0.1, 600) # Simulating corners




# Create the DataFrame
df = pd.DataFrame({
    'Time': time,
    'Velocity_ms': velocity,
    'Throttle': throttle,
    'Brake': brake,
    'Long_G': long_g,
    'Lat_G': lat_g
})

# Convert Velocity to km/h for standard automotive reporting
df['Velocity_kmh'] = df['Velocity_ms'] * 3.6

# Use Pandas to find "Performance Bottlenecks" or key milestones:
top_speed = df['Velocity_kmh'].max()
time_at_full_throttle = df[df['Throttle'] == 100]['Time'].count() / 10 # 10 Hz sampling
max_braking_g = df['Long_G'].min()

print(f"Top Speed Reached: {top_speed:.2f} km/h")
print(f"Time spent at 100% Throttle: {time_at_full_throttle} seconds")


# Set up a clean, minimalist style layout
plt.style.use('seaborn-v0_8-whitegrid')
fig = plt.figure(figsize=(14, 6))

# --- PLOT 1: TELEMETRY PROFILE (Speed, Throttle, Brake over Time) ---
ax1 = plt.subplot(1, 2, 1)
ax1.plot(df['Time'], df['Velocity_kmh'], color='black', label='Speed (km/h)', linewidth=2)
ax1.set_ylabel('Speed (km/h)', color='black')
ax1.set_xlabel('Time (s)')

# Create a second y-axis sharing the same x-axis for driver inputs
ax2 = ax1.twinx()
ax2.plot(df['Time'], df['Throttle'], color='green', alpha=0.6, label='Throttle %', linestyle='--')
ax2.plot(df['Time'], df['Brake'], color='red', alpha=0.6, label='Brake %', linestyle=':')
ax2.set_ylabel('Driver Inputs (%)')

ax1.set_title("Driver Inputs vs. Vehicle Speed Profile", fontsize=12, fontweight='bold')
lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1 + lines2, labels1 + labels2, loc='upper left')

# --- PLOT 2: THE G-G DIAGRAM ---
# It maps Lateral G (X-axis) against Longitudinal G (Y-axis)
ax3 = plt.subplot(1, 2, 2)
scatter = ax3.scatter(df['Lat_G'], df['Long_G'], c=df['Velocity_kmh'], cmap='inferno', alpha=0.7, edgecolors='none')
ax3.axhline(0, color='gray', linestyle='--', linewidth=0.8)
ax3.axvline(0, color='gray', linestyle='--', linewidth=0.8)

ax3.set_title("Vehicle G-G Friction Diagram", fontsize=12, fontweight='bold')
ax3.set_xlabel('Lateral Acceleration (Cornering Gs)')
ax3.set_ylabel('Longitudinal Acceleration (Accel/Brake Gs)')
ax3.set_xlim(-2.5, 2.5)
ax3.set_ylim(-2.5, 2.5)

# Add a colorbar to show what speed the car was going during those G-forces
cbar = plt.colorbar(scatter, ax=ax3)
cbar.set_label('Vehicle Speed (km/h)')

os.makedirs('output_plots', exist_ok=True)

plt.tight_layout()
plt.savefig('output_plots/telemetry_profile.png', dpi=300)
plt.savefig('output_plots/gg_diagram.png', dpi=300)
plt.show()