"""R2: 2D spatial interpolation over unmeasured grid points."""
import numpy as np

from mapper import interpolate_grid, load_rssi_data


def test_R2_grid_shape_and_coverage(sample_csv):
    df = load_rssi_data(sample_csv)
    gx, gy, grid = interpolate_grid(df, resolution=50)
    assert grid.shape == gx.shape == gy.shape == (50, 50)
    assert gx.min() == df["x"].min() and gx.max() == df["x"].max()
    assert gy.min() == df["y"].min() and gy.max() == df["y"].max()


def test_R2_every_cell_has_a_value(sample_csv):
    df = load_rssi_data(sample_csv)
    _, _, grid = interpolate_grid(df, resolution=100)
    assert not np.isnan(grid).any()


def test_R2_matches_measurements_at_measured_points(sample_csv):
    df = load_rssi_data(sample_csv)
    # resolution 13 puts grid nodes exactly on the sample's integer x/y positions
    gx, gy, grid = interpolate_grid(df, resolution=13)
    for x, y, rssi in df.itertuples(index=False):
        mask = np.isclose(gx, x) & np.isclose(gy, y)
        assert mask.sum() == 1, f"no grid node at ({x}, {y})"
        assert abs(grid[mask][0] - rssi) <= 1.0


def test_R2_fills_points_outside_convex_hull(make_csv):
    # L-shaped layout leaves grid corners outside the convex hull
    rows = [f"{i},0,{-40 - i}" for i in range(10)] + [f"0,{i},{-40 - i}" for i in range(1, 11)]
    df = load_rssi_data(make_csv("x,y,rssi\n" + "\n".join(rows) + "\n"))
    _, _, grid = interpolate_grid(df, resolution=30)
    assert not np.isnan(grid).any()
