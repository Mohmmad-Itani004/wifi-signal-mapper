# Project 1: Wi-Fi Signal Mapper

## Proposal

### The Problem
In indoor environments, Wi-Fi coverage is frequently degraded by structural obstacles and poor router placement, making it hard to identify dead zones without expensive software.

### Why It Matters
A visual heatmap transforms raw numeric RSSI logs into an intuitive map, enabling instant identification of weak signal areas and optimized router placement.

### Team Members & Roles
* **Mohammad Itani** – Data Ingestion & Interpolation Logic (CSV parsing, SciPy/NumPy math)

### Tools Plan
* **Language:** Python 3.10+
* **Libraries:** pandas, matplotlib, scipy, numpy
* **Version Control:** Git & GitHub
* **AI Assistance:** Gemini for structuring specifications and plotting code optimization; Claude for completing the implementation, tests and documentation (see `AI_USE.md`).

## Status
| Requirement | Description | Status |
| :--- | :--- | :--- |
| R1 | Load CSV with ≥ 20 `x,y,rssi` points | Done |
| R2 | 2D spatial interpolation (SciPy `griddata`, cubic by default) | Done |
| R3 | Heatmap saved as `.png` | Done |
| R4 | Colorbar labelled in dBm | Done |
| R5 | Clean error on bad input (too few points, missing/non-numeric fields) | Done |

All 19 automated tests pass; see `TESTING.md` for results, timing and interpolation accuracy.

## Setup
```bash
python -m venv .venv
# Windows (PowerShell): .venv\Scripts\Activate.ps1
# macOS / Linux:        source .venv/bin/activate
pip install -r requirements.txt
```

## Usage
```bash
python src/mapper.py                                  # data/measurements.csv -> heatmap.png
python src/mapper.py my_scan.csv -o floor2.png        # custom input and output
python src/mapper.py --resolution 300 --method linear # finer grid, linear interpolation
```
On invalid input the tool prints `Error: ...` and exits with code 1.

## Sample Output
![Sample heatmap](docs/sample_heatmap.png)

## Running the Tests
```bash
python -m pytest -v
```

## Project Structure
```
src/mapper.py          loader, interpolation, rendering, CLI
data/measurements.csv  sample dataset (20 points)
tests/                 pytest suite, one file per requirement
SPEC.md                requirements and acceptance criteria
TESTING.md             test report
AI_USE.md              AI tool usage log
```
