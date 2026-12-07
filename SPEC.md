
# Specification: Wi-Fi Signal Mapper

## 1. Goal and Users
* **Goal:** Create a lightweight application that reads Wi-Fi RSSI log data recorded across a physical floor plan and generates a visual heatmap saved as a PNG image.
* **Target Users:** Network administrators, students, or home users wanting to diagnose Wi-Fi dead zones.

## 2. Context
* **Hardware:** Any standard x86-64 or ARM64 computer (macOS / Windows / Linux).
* **Software & Runtime:** Python 3.10+
* **Libraries:** pandas, matplotlib, scipy, numpy

## 3. Requirements
* **R1:** The tool must accept an input CSV file containing at least 20 spatial data points with (x, y) coordinates and RSSI signal strength values (in dBm).
* **R2:** The tool must perform 2D spatial interpolation across unmeasured grid points.
* **R3:** The tool must output a color-coded heatmap saved as a standard `.png` image file.
* **R4:** The visualization must include a legible colorbar correlating color gradient to RSSI values in dBm.
* **R5:** The application must display an error message and exit cleanly if the input CSV file contains fewer than 20 points or missing fields.

## 4. Constraints
* **Time Constraint:** Core features developed and tested within 3 weeks.
* **Demo Limit:** Renders heatmap PNG in under 10 seconds during a 10-minute live demo.

## 5. Interfaces
### Input Example (`measurements.csv`)
```csv
x,y,rssi
0.0,0.0,-42
1.5,2.0,-55
3.0,0.5,-68
```
* `x`, `y`: position in metres on the floor plan (numeric).
* `rssi`: received signal strength in dBm (numeric, normally between -100 and -20).
* At least 20 rows; no empty cells.

### Command-Line Interface
```bash
python src/mapper.py [INPUT_CSV] [-o OUTPUT_PNG] [--resolution N]
```
* `INPUT_CSV` defaults to `data/measurements.csv`.
* `-o / --output` defaults to `heatmap.png`.
* `--resolution` is the number of grid points per axis (default 200).

### Output
* A PNG file containing the interpolated heatmap, the measured points marked on top, axis labels in metres, and a colorbar labelled `RSSI (dBm)`.
* Exit code `0` on success; exit code `1` with a one-line `Error: ...` message (no Python traceback) on invalid input.

## 6. Acceptance Criteria (Given / When / Then)
* **AC-R1:** *Given* a CSV with columns `x,y,rssi` and ≥ 20 rows, *when* the tool loads it, *then* all rows are accepted and the number of points is reported.
* **AC-R2:** *Given* valid measurements, *when* interpolation runs, *then* a 2D grid covering the measured area is produced, every grid cell has a value, and grid values at measured locations match the measurements within ±1 dBm.
* **AC-R3:** *Given* valid measurements, *when* the tool finishes, *then* a valid PNG file exists at the output path.
* **AC-R4:** *Given* the generated figure, *when* it is inspected, *then* it contains a colorbar labelled `RSSI (dBm)` whose range covers the minimum and maximum measured RSSI.
* **AC-R5:** *Given* a CSV with fewer than 20 rows, a missing column, an empty cell, or a non-numeric value, *when* the tool runs, *then* it prints an `Error:` message and exits with code `1` without a traceback, and no PNG is written.
* **AC-Perf:** *Given* the sample dataset, *when* the tool runs end-to-end, *then* the PNG is written in under 10 seconds.

## 7. Out of Scope
* Live RSSI capture from the Wi-Fi adapter (input is a pre-recorded CSV).
* Overlaying the heatmap on a floor-plan image.
