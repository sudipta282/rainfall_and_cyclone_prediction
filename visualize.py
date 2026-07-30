import xarray as xr
import pandas as pd
import matplotlib.pyplot as plt

print("--- Loading Datasets for Visualization ---")

# 1. Load the IMD Climatology NetCDF files
folder_path = r"C:\Users\sarka.LAPTOP-6OOP8OGC\OneDrive\Desktop\rainfall_prediction\climatology_data\*.nc"
dataset = xr.open_mfdataset(folder_path, combine='nested', concat_dim='month')

# Calculate the annual mean rainfall across all 12 months for each lat/lon grid cell
annual_rainfall = dataset['rf'].mean(dim='month')

# 2. Load the filtered cyclone dataset
cyclone_file = r"C:\Users\sarka.LAPTOP-6OOP8OGC\OneDrive\Desktop\rainfall_prediction\india_cyclones_1990_2020.csv"
df_cyclones = pd.read_csv(cyclone_file)

# Force numeric conversion just to be completely safe
df_cyclones['LAT'] = pd.to_numeric(df_cyclones['LAT'], errors='coerce')
df_cyclones['LON'] = pd.to_numeric(df_cyclones['LON'], errors='coerce')
df_cyclones = df_cyclones.dropna(subset=['LAT', 'LON'])

print(f"Total cyclone points to plot: {len(df_cyclones)}")
print("Generating high-visibility map...")

# 3. Create the Visualization Map
fig, ax = plt.subplots(figsize=(10, 8))

# Plot the IMD rainfall grid as background
annual_rainfall.plot(ax=ax, cmap='Blues', cbar_kwargs={'label': 'Mean Rainfall (mm)'}, alpha=0.7)

# Plot the cyclone tracks prominently on top with distinct orange dots
ax.scatter(df_cyclones['LON'], df_cyclones['LAT'], color='orange', s=20, alpha=0.85, label='Cyclone Track Points (1990-2020)', zorder=5)

# Map Styling
ax.set_title("IMD Annual Rainfall Climatology & North Indian Ocean Cyclone Tracks", fontsize=12, fontweight='bold')
ax.set_xlabel("Longitude (°E)", fontsize=10)
ax.set_ylabel("Latitude (°N)", fontsize=10)
ax.legend(loc='upper left', frameon=True)
plt.grid(True, linestyle='--', alpha=0.5)

# Save directly to your project folder
output_map_path = r"C:\Users\sarka.LAPTOP-6OOP8OGC\OneDrive\Desktop\rainfall_prediction\cyclone_rainfall_map.png"
plt.savefig(output_map_path, dpi=300, bbox_inches='tight')
print(f"Success! Map saved directly as: {output_map_path}")