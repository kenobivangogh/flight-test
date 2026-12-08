# flight-test
case study

# Flight Test Analysis

A Python-based application for processing, validating, analyzing, and comparing flight test data stored in MATLAB MAT files.

The project transforms flight test datasets into structured Pandas DataFrames and provides statistical analysis, interactive visualization, and downloadable reports through a Streamlit dashboard.

**Version:** 1.0.0

## Features

### 1. MATLAB Data Processing
- Load flight test data from MATLAB `.mat` files.
- Extract data fields and their corresponding table definitions.
- Convert numerical flight data into structured Pandas DataFrames.
- Handle multiple flight data groups.
- Inspect data variables, dimensions, and data types.

### 2. Data Validation
- Validate DataFrame structures.
- Detect missing and infinite values.
- Identify duplicate column names.
- Report dataset dimensions and numerical columns.
- Generate validation summaries for flight data groups.

### 3. Flight Data Analysis
- Calculate descriptive statistics:
  - Count
  - Mean
  - Standard deviation
  - Minimum
  - Maximum
  - Median
- Analyze timestamp intervals.
- Calculate elapsed time in the original timestamp units.
- Detect non-increasing timestamp intervals.
- Analyze numerical parameters across flight data groups.

### 4. Flight Comparison
- Compare common data groups between two flights.
- Compare parameter means, minimums, and maximums.
- Calculate differences between flight measurements.
- Generate structured comparison results.

### 5. Interactive Dashboard
The Streamlit dashboard provides three main sections:

- **Overview:** Flight summaries, data group information, and parameter statistics.
- **Flight Explorer:** Explore individual flight data groups, select parameters, visualize measurements, and inspect raw data.
- **Flight Comparison:** Compare common measurements between Flight 1 and Flight 2 using tables and interactive charts.

### 6. Report Export
- Export flight analysis reports as CSV.
- Export flight analysis reports as JSON.
- Export flight comparison results as CSV.
- Download raw flight data as CSV from the dashboard.

## Project Structure

```text
flight-test/
├── app/
│   └── dashboard.py
│
├── scripts/
│   ├── flight_report.py
│   └── flight_analysis_report.py
│
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── data_processor.py
│   ├── table_builder.py
│   ├── data_validator.py
│   ├── flight_analyzer.py
│   ├── flight_comparator.py
│   └── report_exporter.py
│
├── tests/
│   ├── __init__.py
│   ├── test_data_loader.py
│   ├── test_table_builder.py
│   ├── test_data_validator.py
│   ├── test_flight_analyzer.py
│   ├── test_flight_comparator.py
│   └── test_report_exporter.py
│
├── UCUS_VERI_1.mat
├── UCUS_VERI_2.mat
├── ROTA_1.mat
├── ROTA_2.mat
│
├── assignTableVariables.m
├── createTableFromStruct.m
├── processDataField.m
├── Ucus1_test.m
├── Ucus2_test.m
│
├── pyproject.toml
├── requirements.txt
├── README.md
└── LICENSE
```

## Technologies

- **Python** – Main programming language
- **NumPy** – Numerical operations
- **Pandas** – Data processing and tabular analysis
- **SciPy** – MATLAB MAT file loading
- **Streamlit** – Interactive web dashboard
- **Plotly** – Interactive data visualization
- **Pytest** – Automated testing

## Requirements

- Python 3.10 or later
- pip
- Git

## Installation

Clone the repository:

```bash
git clone https://github.com/kenobivangogh/flight-test.git
cd flight-test
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it:

**Linux / macOS**

```bash
source .venv/bin/activate
```

**Windows**

```bash
.venv\Scripts\activate
```

Install the dependencies:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Alternatively, install the project in editable mode:

```bash
pip install -e .
```

## Running the Application

Start the Streamlit dashboard:

```bash
streamlit run app/dashboard.py
```

The application will open in your browser.

### Dashboard Sections

**Overview**

Review flight summaries, available data groups, and descriptive statistics. Download analysis reports in CSV and JSON formats.

**Flight Explorer**

Select a flight, explore its available data groups, choose parameters, visualize measurements over time, inspect raw data, and download the selected raw dataset as CSV.

**Flight Comparison**

Compare common data groups and parameters between the two available flights. Review comparison statistics, visualize mean differences, and download the comparison report as CSV.

## Running the Analysis Scripts

Generate a flight analysis report from the command line:

```bash
python scripts/flight_analysis_report.py
```

The project also includes:

```bash
python scripts/flight_report.py
```

## Running Tests

Run the complete test suite:

```bash
pytest -v
```

Check Python files for compilation errors:

```bash
python -m compileall -q src app scripts tests
```

## Data and Timestamp Notes

The project includes two flight test datasets:

- `UCUS_VERI_1.mat`
- `UCUS_VERI_2.mat`

It also includes two route datasets:

- `ROTA_1.mat`
- `ROTA_2.mat`

The application preserves the original timestamp values from the MATLAB datasets.

Timestamp values are analyzed and displayed in their original units. They are not automatically converted into seconds because the original timestamp unit has not yet been independently confirmed.

## Project Development

The project was developed incrementally, progressing from core MATLAB data processing to a complete flight test analysis application.

The development milestones include:

- MATLAB data loading and processing
- Flight data validation
- Statistical analysis
- Flight comparison
- Interactive dashboard
- CSV and JSON report export

## License

This project is distributed under the license included in the repository. See the `LICENSE` file for details.
