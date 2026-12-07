"""R3: heatmap saved as a PNG file, plus the 10-second demo constraint."""
import time

from mapper import main

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def test_R3_writes_valid_png(sample_csv, tmp_path):
    out = tmp_path / "heatmap.png"
    assert main([str(sample_csv), "-o", str(out)]) == 0
    assert out.exists()
    assert out.read_bytes()[:8] == PNG_SIGNATURE


def test_R3_rejects_non_png_output_name(sample_csv, tmp_path, capsys):
    out = tmp_path / "heatmap.jpg"
    assert main([str(sample_csv), "-o", str(out)]) == 1
    assert capsys.readouterr().out.startswith("Error:")
    assert not out.exists()


def test_perf_renders_under_10_seconds(sample_csv, tmp_path):
    start = time.perf_counter()
    assert main([str(sample_csv), "-o", str(tmp_path / "h.png")]) == 0
    assert time.perf_counter() - start < 10
