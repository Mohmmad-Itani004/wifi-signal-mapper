import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "src"))

SAMPLE_CSV = REPO_ROOT / "data" / "measurements.csv"


@pytest.fixture
def sample_csv():
    return SAMPLE_CSV


@pytest.fixture
def make_csv(tmp_path):
    """Write CSV text to a temp file and return its path."""
    def _make(text, name="input.csv"):
        path = tmp_path / name
        path.write_text(text)
        return path
    return _make


def valid_rows(n):
    return "".join(f"{i % 5},{i // 5},{-40 - i}\n" for i in range(n))
