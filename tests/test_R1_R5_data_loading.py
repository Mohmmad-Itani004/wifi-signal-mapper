"""R1 and R5: CSV loading and input validation."""
import pytest

from conftest import valid_rows
from mapper import DataError, load_rssi_data, main


def test_R1_loads_sample_dataset(sample_csv):
    df = load_rssi_data(sample_csv)
    assert len(df) >= 20
    assert list(df.columns) == ["x", "y", "rssi"]
    assert df.notna().all().all()


def test_R1_accepts_exactly_20_points(make_csv):
    df = load_rssi_data(make_csv("x,y,rssi\n" + valid_rows(20)))
    assert len(df) == 20


def test_R1_ignores_extra_columns(make_csv):
    rows = "".join(f"{i},{i},{-50 - i},ap1\n" for i in range(20))
    df = load_rssi_data(make_csv("x,y,rssi,ssid\n" + rows))
    assert list(df.columns) == ["x", "y", "rssi"]


@pytest.mark.parametrize(
    "text, message",
    [
        ("x,y,rssi\n" + valid_rows(19), "at least 20"),
        ("x,y\n" + "1,2\n" * 25, "missing required column"),
        ("x,y,rssi\n" + valid_rows(20) + "1,,-50\n", "Missing value"),
        ("x,y,rssi\n" + valid_rows(20) + "1,2,strong\n", "Non-numeric"),
        ("", "Could not read"),
    ],
    ids=["too-few-points", "missing-column", "empty-cell", "non-numeric", "empty-file"],
)
def test_R5_rejects_invalid_csv(make_csv, text, message):
    with pytest.raises(DataError, match=message):
        load_rssi_data(make_csv(text))


def test_R5_missing_file_raises_data_error(tmp_path):
    with pytest.raises(DataError):
        load_rssi_data(tmp_path / "does_not_exist.csv")


def test_R5_cli_exits_cleanly_without_writing_png(make_csv, tmp_path, capsys):
    bad = make_csv("x,y,rssi\n" + valid_rows(5))
    out = tmp_path / "heatmap.png"
    code = main([str(bad), "-o", str(out)])
    captured = capsys.readouterr()
    assert code == 1
    assert captured.out.startswith("Error:")
    assert "Traceback" not in captured.out + captured.err
    assert not out.exists()
