import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import griddata
import sys

MIN_POINTS = 20
REQUIRED_COLUMNS = ("x", "y", "rssi")


class DataError(Exception):
    """Raised when the input CSV does not meet requirements R1/R5."""


def load_rssi_data(filepath):
    """Load and validate RSSI measurements from a CSV file (R1, R5).

    Raises DataError if the file cannot be read, a column is missing,
    a cell is empty or non-numeric, or there are fewer than 20 points.
    """
    try:
        df = pd.read_csv(filepath)
    except Exception as e:
        raise DataError(f"Could not read file {filepath}: {e}") from e

    df.columns = df.columns.str.strip()

    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        raise DataError(f"CSV is missing required column(s): {', '.join(missing)}")

    df = df[list(REQUIRED_COLUMNS)]
    numeric = df.apply(pd.to_numeric, errors="coerce")

    bad_text = numeric.isna() & df.notna()
    if bad_text.any().any():
        row, col = bad_text.stack()[bad_text.stack()].index[0]
        raise DataError(f"Non-numeric value in column '{col}' at data row {row + 1}")

    if df.isna().any().any():
        row, col = df.isna().stack()[df.isna().stack()].index[0]
        raise DataError(f"Missing value in column '{col}' at data row {row + 1}")

    if len(numeric) < MIN_POINTS:
        raise DataError(
            f"Dataset contains {len(numeric)} points; at least {MIN_POINTS} are required"
        )

    print(f"Success: Loaded {len(numeric)} valid spatial data points from {filepath}.")
    return numeric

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
    try:
        df = load_rssi_data(data_path)
    except DataError as e:
        print(f"Error: {e}")
        sys.exit(1)
    generate_heatmap(df, "heatmap.png")
