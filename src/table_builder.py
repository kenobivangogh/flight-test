
import pandas as pd

from src.data_processor import process_data_field


def create_table_from_struct(data, field_name):
    """
    Convert a MATLAB data field into a Pandas DataFrame.
    """

    matrix, columns = process_data_field(
        data,
        field_name
    )

    dataframe = pd.DataFrame(
        matrix,
        columns=columns
    )

    return dataframe


def create_tables_from_struct(data):
    """
    Convert all available numerical data fields
    into Pandas DataFrames.

    Table definition variables are excluded.
    """

    tables = {}

    for field_name in data:

        if field_name.endswith("_tablo"):
            continue

        try:
            table = create_table_from_struct(
                data,
                field_name
            )

            tables[field_name] = table

        except (KeyError, TypeError, ValueError):
            continue

    return tables
