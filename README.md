# flight-test
case study

# Flight Test Analysis

A Python-based flight test data processing application developed by translating existing MATLAB workflows into Python.

## Overview

This project processes flight test datasets stored in MATLAB `.mat` files and converts available data groups into Pandas DataFrames.

The application currently supports two flight datasets and preserves the original MATLAB source files for reference.

## Features

- MATLAB MAT file loading
- Automatic variable discovery
- MATLAB table column name extraction
- Conversion of numerical data into Pandas DataFrames
- Support for different flight data structures
- Data quality validation
- Flight data summary reports
- Statistical analysis of flight parameters
- Timestamp interval analysis
- Flight dataset comparison
- Automated flight analysis reports

## Supported Data Groups

| Data Group | Description |
|---|---|
| GPS | Ground speed, track and vertical speed |
| IYRS | Attitude, altitude and GPS position |
| IMU | Gyroscope and accelerometer data |
| HVHZ | Airspeed |
| HUCAC | Aircraft angle of attack |
| AEGRT | Control surface positions |
| PIDD | Pitch control PID data |
| PIDY | Yaw control PID data |

Data groups are loaded dynamically when available. Not all groups are present in every flight dataset.

## Technologies

- Python
- NumPy
- Pandas
- SciPy
- Pytest

## Project Structure

```text
flight-test/
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── data_processor.py
│   ├── table_builder.py
│   └── data_validator.py
│   ├── flight_analyzer.py
│   └── flight_comparator.py
├── tests/
│   ├── __init__.py
│   ├── test_data_loader.py
│   ├── test_table_builder.py
│   └── test_data_validator.py
│   ├── test_flight_analyzer.py
│   └── test_flight_comparator.py
├── scripts/
│   ├── flight_report.py
│   └── flight_analysis_report.py
├── UCUS_VERI_1.mat
├── UCUS_VERI_2.mat
├── ROTA_1.mat
├── ROTA_2.mat
├── Ucus1_test.m
├── Ucus2_test.m
├── assignTableVariables.m
├── createTableFromStruct.m
├── processDataField.m
├── requirements.txt
├── pyproject.toml
├── .gitignore
├── LICENSE
└── README.md
```

Original MATLAB scripts, their accompanying text files, route datasets and the case study PDF are retained in the repository as source material and reference documentation.

## Installation

Clone the repository:

```bash
git clone https://github.com/kenobivangogh/flight-test.git
cd flight-test
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
pip install -e .
```

## Usage

Generate flight data summary reports:

```bash
python scripts/flight_report.py

python scripts/flight_analysis_report.py
```
Run the test suite:

```bash
pytest -v
```

## Development Status

Current development version: v0.2.0

Implemented:
- Core MAT file loading
- MATLAB data field processing
- DataFrame generation
- Data quality validation
- Flight data summary reports
- Statistical flight parameter analysis
- Timestamp interval analysis
- Flight dataset comparison
- Automated flight analysis reports

Planned:
- Flight parameter visualization
- Interactive dashboard

## License

See the `LICENSE` file for license information.
