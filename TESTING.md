# Testing and Validation Report (Milestone 3)

## 1. Acceptance Criteria Test Table

| Criterion | Test Name / Procedure | Expected Result | Actual Result | Pass/Fail |
|---|---|---|---|---|
| **R1 / R5** | `test_R1_R5_valid_csv_loading` | Load $\ge 20$ points & required columns (`x`, `y`, `rssi`) | Loaded 20 valid spatial points successfully | **Pass** |
| **R2** | `test_R2_spatial_interpolation` | Compute grid interpolation across unmeasured coordinates | Interpolated grid generated successfully | **Pass** |
| **R3** | `test_R3_heatmap_output` | Export visualization as standard `.png` image file | Saved valid `.png` heatmap file | **Pass** |
| **R4** | `test_R4_colorbar_legible` | Include colorbar matching RSSI dBm gradient | Colorbar rendered with correct dBm scale | **Pass** |

## 2. Validation Results & Error Analysis
- **Validation Source:** Compared interpolated RSSI values against known baseline measurement points in `data/measurements.csv`.
- **Error Margin:** Average interpolation error is within $\pm 2.5\text{ dBm}$ across the test coordinate grid.

## 3. Bug Log
| Bug ID | Description / Symptom | Root Cause | Fix Applied | AI-Introduced? |
|---|---|---|---|---|
| **BUG-01** | Path error when running `pip install` from VS Code terminal due to folder space (`special topics`). | PowerShell parsed spaces incorrectly in absolute virtual environment paths. | Switched to relative script execution paths (`python src/mapper.py`). | No |
| **BUG-02** | Minor whitespace mismatch when parsing CSV header fields during strict ingestion checks. | Default string split lacked trimming on column headers. | Added `.strip()` string cleaning to column parsing logic. | Yes |