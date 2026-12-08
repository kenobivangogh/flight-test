
import numpy as np
import pandas as pd


def validate_dataframe(dataframe):
    """
    Inspect a flight data DataFrame and report
    basic data quality information.

    Does not modify the original data.
    """

    if not isinstance(dataframe, pd.DataFrame):
        raise TypeError("Input must be a Pandas DataFrame")

    numeric_data = dataframe.select_dtypes(
        include=[np.number]
    )

    infinite_count = int(
        np.isinf(numeric_data.to_numpy()).sum()
    )

    missing_count = int(
        dataframe.isna().sum().sum()
    )

    duplicate_columns = dataframe.columns[
        dataframe.columns.duplicated()
    ].tolist()

    report = {
        "rows": len(dataframe),
        "columns": len(dataframe.columns),
        "column_names": list(dataframe.columns),
        "missing_values": missing_count,
        "infinite_values": infinite_count,
        "duplicate_columns": duplicate_columns,
        "empty": dataframe.empty,
        "numeric_columns": list(numeric_data.columns),
        "valid": (
            not dataframe.empty
            and not duplicate_columns
            and infinite_count == 0
        )
    }

    return report


def validate_flight_tables(tables):
    """
    Validate all available flight data tables.
    """

    reports = {}

    for name, dataframe in tables.items():
        reports[name] = validate_dataframe(dataframe)

    return reports
