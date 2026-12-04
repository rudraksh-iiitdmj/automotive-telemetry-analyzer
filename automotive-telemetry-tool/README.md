# Vehicle Dynamics & Telemetry Analysis Tool

A Python-based engineering tool designed to simulate, process, and analyze high-frequency vehicle telemetry data. This project utilizes **NumPy** for synthetic multi-axial sensor simulation, **Pandas** for time-series data wrangling, and **Matplotlib** for engineering-grade visualization.

---

## 🛠️ Key Technical Features
* **Synthetic Telemetry Engine (NumPy):** Generates a 60-second lap time-series sampled at 10 Hz with randomized Gaussian noise to mimic high-frequency real-world accelerometer data and track surface irregularities.
* **Derived Physics Pipeline (Pandas & Calculus):** Reverse-engineers driver inputs (Throttle/Brake percentages) from raw velocity fields via mathematical gradients ($a = \frac{dv}{dt}$).
* **Multiaxial G-Force Analysis:** Converts linear accelerations into relative gravitational vectors ($G_{\text{long}}$ and $G_{\text{lat}}$) to measure chassis load transfers.

---

## 📊 Visual Engineering Insights

### 1. Driver Input vs. Velocity Profile
Maps the correlation between mechanical velocity and driver behavior. It utilizes a dual-Y axis layout (`twinx`) to compare absolute velocity (km/h) seamlessly against overlapping brake/throttle percentages without scaling distortions.

![Telemetry Profile](output_plots/telemetry_profile.png)

### 2. Vehicle G-G Friction Diagram
Plots the lateral acceleration against longitudinal acceleration to display the vehicle's dynamic friction envelope. Points are mapped across a continuous color gradient (`inferno`) based on vehicle speed, identifying whether the driver is successfully maximizing tire capacity under trail-braking conditions.

![G-G Diagram](output_plots/gg_diagram.png)

---

## 🏎️ Computed Performance Metrics
The pipeline extracts macro-level track performance data instantly:
* **Top Speed Reached:** Peak value extraction via Pandas vector methods.
* **Full Throttle Duration (Seconds):** Derived by indexing boolean masks against the frequency sampling constraints ($10\text{ Hz}$).
* **Peak Deceleration Force ($G$):** Minimum boundary extraction showing braking threshold limits.

---

## 💻 How To Run Locally

1. Clone the repository:
   ```bash
   git clone [https://github.com/YOUR_USERNAME/automotive-telemetry-analyzer.git](https://github.com/YOUR_USERNAME/automotive-telemetry-analyzer.git)