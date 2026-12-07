"""Wi-Fi Signal Mapper: turn RSSI measurements into a heatmap PNG."""
import argparse
import sys

import matplotlib

matplotlib.use("Agg")  # render to file, no display needed
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.interpolate import griddata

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

def interpolate_grid(df, resolution=100, method="cubic"):
    """Interpolate RSSI over a regular grid covering the measured area (R2).

    Uses scipy.interpolate.griddata with the given method inside the convex
    hull of the measurements, then fills any remaining cells (outside the
    hull) with nearest-neighbour values so every grid cell has a value.

    Returns (grid_x, grid_y, grid_rssi), each of shape (resolution, resolution).
    """
    points = df[["x", "y"]].to_numpy()
    values = df["rssi"].to_numpy()

    xs = np.linspace(points[:, 0].min(), points[:, 0].max(), resolution)
    ys = np.linspace(points[:, 1].min(), points[:, 1].max(), resolution)
    grid_x, grid_y = np.meshgrid(xs, ys)

    grid_rssi = griddata(points, values, (grid_x, grid_y), method=method)
    holes = np.isnan(grid_rssi)
    if holes.any():
        grid_rssi[holes] = griddata(
            points, values, (grid_x[holes], grid_y[holes]), method="nearest"
        )
    return grid_x, grid_y, grid_rssi


def render_heatmap(df, grid_x, grid_y, grid_rssi, output_path="heatmap.png"):
    """Draw the heatmap with a dBm colorbar and save it as a PNG (R3, R4).

    Returns the matplotlib Figure so callers/tests can inspect it.
    """
    vmin, vmax = df["rssi"].min(), df["rssi"].max()
    levels = np.linspace(min(vmin, grid_rssi.min()), max(vmax, grid_rssi.max()), 51)

    fig, ax = plt.subplots(figsize=(8, 6))
    filled = ax.contourf(grid_x, grid_y, grid_rssi, levels=levels, cmap="viridis", alpha=0.8)
    cbar = fig.colorbar(filled, ax=ax)
    cbar.set_label("RSSI (dBm)")

    ax.scatter(df["x"], df["y"], c=df["rssi"], edgecolors="k", cmap="viridis",
               vmin=levels[0], vmax=levels[-1], s=50)
    ax.set_title("Wi-Fi Signal Strength Heatmap")
    ax.set_xlabel("X (m)")
    ax.set_ylabel("Y (m)")

    fig.savefig(output_path, format="png", bbox_inches="tight", dpi=300)
    return fig


def generate_heatmap(df, output_path="heatmap.png", resolution=100, method="cubic"):
    """Interpolate and save the heatmap in one call (R2, R3, R4)."""
    grid_x, grid_y, grid_rssi = interpolate_grid(df, resolution, method)
    fig = render_heatmap(df, grid_x, grid_y, grid_rssi, output_path)
    plt.close(fig)
    print(f"Success: Heatmap successfully generated and saved to {output_path}.")


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description="Generate a Wi-Fi RSSI heatmap PNG.")
    parser.add_argument("input", nargs="?", default="data/measurements.csv",
                        help="input CSV with x,y,rssi columns (default: data/measurements.csv)")
    parser.add_argument("-o", "--output", default="heatmap.png",
                        help="output PNG path (default: heatmap.png)")
    parser.add_argument("--resolution", type=int, default=100,
                        help="grid points per axis (default: 100)")
    parser.add_argument("--method", choices=["cubic", "linear", "nearest"], default="cubic",
                        help="interpolation method (default: cubic)")
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    if not args.output.lower().endswith(".png"):
        print("Error: output file must end in .png")
        return 1
    try:
        df = load_rssi_data(args.input)
    except DataError as e:
        print(f"Error: {e}")
        return 1
    generate_heatmap(df, args.output, args.resolution, args.method)
    return 0


if __name__ == "__main__":
    sys.exit(main())
