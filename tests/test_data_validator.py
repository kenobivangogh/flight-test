
import pandas as pd

from src.data_validator import (
    validate_dataframe,
    validate_flight_tables
)

from src.data_loader import load_mat_file
from src.table_builder import create_tables_from_struct


def test_valid_dataframe():
    dataframe = pd.DataFrame({
        "SistemZamani": [1.0, 2.0, 3.0],
        "YerHizi": [10.0, 20.0, 30.0]
    })

    report = validate_dataframe(dataframe)

    assert report["valid"] is True
    assert report["rows"] == 3
    assert report["columns"] == 2


def test_missing_values():
    dataframe = pd.DataFrame({
        "GPS": [1.0, None, 3.0]
    })

    report = validate_dataframe(dataframe)

    assert report["missing_values"] == 1


def test_flight_validation():
    data = load_mat_file("UCUS_VERI_1.mat")
    tables = create_tables_from_struct(data)

    reports = validate_flight_tables(tables)

    assert len(reports) == 8

    for report in reports.values():
        assert report["rows"] > 0
        assert report["columns"] > 0
