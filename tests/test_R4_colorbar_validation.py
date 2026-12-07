"""R4: legible colorbar labelled in dBm that covers the measured range."""
import matplotlib.pyplot as plt

from mapper import interpolate_grid, load_rssi_data, render_heatmap


def _render(sample_csv, tmp_path):
    df = load_rssi_data(sample_csv)
    gx, gy, grid = interpolate_grid(df, resolution=50)
    fig = render_heatmap(df, gx, gy, grid, tmp_path / "h.png")
    return df, fig


def test_R4_colorbar_exists_and_is_labelled_dbm(sample_csv, tmp_path):
    _, fig = _render(sample_csv, tmp_path)
    try:
        # main axes + colorbar axes
        assert len(fig.axes) == 2
        assert fig.axes[1].get_ylabel() == "RSSI (dBm)"
    finally:
        plt.close(fig)


def test_R4_colorbar_range_covers_measurements(sample_csv, tmp_path):
    df, fig = _render(sample_csv, tmp_path)
    try:
        low, high = fig.axes[1].get_ylim()
        assert low <= df["rssi"].min()
        assert high >= df["rssi"].max()
    finally:
        plt.close(fig)
