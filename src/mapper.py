import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import griddata
import sys

def load_rssi_data(filepath):
    """Loads and validates RSSI measurement data from a CSV file (Requirement R1 & R5)."""
    try:
        df = pd.read_csv(filepath)
    except Exception as e:
        print(f"Error: Could not read file {filepath}. Details: {e}")
        sys.exit(1)
        
    df.columns = df.columns.str.strip()
        
    expected_columns = {'x', 'y', 'rssi'}
    if not expected_columns.issubset(df.columns):
        print(f"Error: CSV missing required columns. Expected {expected_columns}, got {set(df.columns)}")
        sys.exit(1)
        
    if len(df) < 20:
        print(f"Error: Dataset contains {len(df)} points. Minimum required is 20 points (Requirement R5).")
        sys.exit(1)
        
    print(f"Success: Loaded {len(df)} valid spatial data points from {filepath}.")
    return df

def generate_heatmap(df, output_path="heatmap.png"):
    """Performs 2D spatial interpolation and saves the heatmap as a PNG file (Requirement R2, R3, R4)."""
    x = df['x'].values
    y = df['y'].values
    rssi = df['rssi'].values

    xi = np.linspace(x.min(), x.max(), 100)
    yi = np.linspace(y.min(), y.max(), 100)
    XI, YI = np.meshgrid(xi, yi)

    ZI = griddata((x, y), rssi, (XI, YI), method='linear')

    plt.figure(figsize=(8, 6))
    plt.contourf(XI, YI, ZI, levels=50, cmap='viridis', alpha=0.8)
    
    cbar = plt.colorbar()
    cbar.set_label('RSSI (dBm)')
    
    plt.scatter(x, y, c=rssi, edgecolors='k', cmap='viridis', s=50)
    plt.title('Wi-Fi Signal Strength Heatmap')
    plt.xlabel('X (m)')
    plt.ylabel('Y (m)')

    plt.savefig(output_path, bbox_inches='tight', dpi=300)
    plt.close()
    print(f"Success: Heatmap successfully generated and saved to {output_path}.")

if __name__ == "__main__":
    data_path = "data/measurements.csv"
    df = load_rssi_data(data_path)
    generate_heatmap(df, "heatmap.png")