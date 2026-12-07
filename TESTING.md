# Testing and Validation Report

## How to Run the Tests
```bash
pip install -r requirements.txt
python -m pytest -v
```
Test environment: Python 3.13, pandas 3.0, numpy 2.5, scipy 1.18, matplotlib 3.11, pytest 9.1. The code has no OS-specific parts (matplotlib uses the file-only `Agg` backend).

**Result: 19 / 19 tests pass** (full suite runs in about 1.7 s).

## 1. Acceptance Criteria Test Table

| Criterion | Tests (`tests/`) | Expected Result | Actual Result | Pass/Fail |
|---|---|---|---|---|
| **R1** | `test_R1_loads_sample_dataset`, `test_R1_accepts_exactly_20_points`, `test_R1_ignores_extra_columns` | ≥ 20 points with `x`, `y`, `rssi` are loaded | 20 points loaded; extra columns dropped | **Pass** |
| **R5** | `test_R5_rejects_invalid_csv` (5 cases), `test_R5_missing_file_raises_data_error`, `test_R5_cli_exits_cleanly_without_writing_png` | < 20 points, missing column, empty cell, non-numeric value, empty or missing file are rejected with `Error:` and exit code 1 | All 7 cases rejected; no traceback; no PNG written | **Pass** |
| **R2** | `test_R2_grid_shape_and_coverage`, `test_R2_every_cell_has_a_value`, `test_R2_matches_measurements_at_measured_points`, `test_R2_fills_points_outside_convex_hull` | Grid covers the measured area, has no empty cells, and equals measurements (±1 dBm) at measured points | All conditions met, including an L-shaped layout | **Pass** |
| **R3** | `test_R3_writes_valid_png`, `test_R3_rejects_non_png_output_name` | Output is a valid PNG file | File starts with the PNG signature; `.jpg` name rejected | **Pass** |
| **R4** | `test_R4_colorbar_exists_and_is_labelled_dbm`, `test_R4_colorbar_range_covers_measurements` | Colorbar labelled `RSSI (dBm)` covering the measured range | Label correct; range covers −75 to −45 dBm | **Pass** |
| **Demo limit** | `test_perf_renders_under_10_seconds` | PNG written in < 10 s | Three runs: 1.14 s, 1.28 s, 1.30 s | **Pass** |

## 2. Validation Results & Error Analysis
- **Method:** Leave-one-out cross-validation on `data/measurements.csv`. Each of the 20 points was removed in turn, the remaining 19 were interpolated, and the prediction at the removed location was compared with the real measurement.
- **Results:**

| Interpolation method | Mean abs. error | RMSE | Max error |
|---|---|---|---|
| Cubic (default) | 1.22 dBm | 1.68 dBm | 5.0 dBm |
| Linear (Milestone 3 version) | 1.43 dBm | 1.87 dBm | 5.0 dBm |
| Nearest neighbour | 4.10 dBm | 4.69 dBm | 8.0 dBm |

- **Conclusion:** The average error is within the ±2.5 dBm estimated in Milestone 3 for both cubic and linear interpolation. Cubic had the lowest error, so it is now the default (`--method linear` is still available). The 5 dBm maximum occurs at corner points, where removing the point forces extrapolation from one side.

## 3. Bug Log
| Bug ID | Description / Symptom | Root Cause | Fix Applied | AI-Introduced? |
|---|---|---|---|---|
| **BUG-01** | Path error when running `pip install` from VS Code terminal due to folder space (`special topics`). | PowerShell parsed spaces incorrectly in absolute virtual environment paths. | Switched to relative script execution paths (`python src/mapper.py`). | No |
| **BUG-02** | Minor whitespace mismatch when parsing CSV header fields during strict ingestion checks. | Default string split lacked trimming on column headers. | Added `.strip()` string cleaning to column parsing logic. | Yes |
| **BUG-03** | Empty cells and non-numeric values were accepted, although R5 requires rejecting missing fields. | Loader only checked column names and row count. | Added missing-value and numeric checks that report the row and column. | No |
| **BUG-04** | Loader could not be unit-tested; any invalid input ended the test run. | `load_rssi_data()` called `sys.exit()` directly. | Loader raises `DataError`; only the CLI converts it to exit code 1. | No |
| **BUG-05** | R2–R4 tests passed without running the program (e.g. checked that −90 < −30). | AI-generated tests asserted constants instead of calling `mapper.py`. | Rewrote the tests to call the loader, interpolation, renderer and CLI. | Yes |
| **BUG-06** | Grid cells outside the convex hull of the measurements would be blank (NaN) for non-rectangular layouts. | `griddata` returns NaN outside the hull. | Fill those cells with nearest-neighbour values. | No |
| **BUG-07** | Heatmap code, this report, and the code on `main` were missing from the GitHub repository at grading time. | Milestone 3 changes were never committed/merged. | Committed the local work and merged it into `main`. | No |

## 4. Known Limitations
- Accuracy depends on measurement density; sparse or clustered points give larger errors between them.
- Outside the convex hull, values are copied from the nearest measurement (no extrapolation).
- Input is a pre-recorded CSV; live capture is out of scope (see `SPEC.md` §7).
