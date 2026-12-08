
import numpy as np


# MATLAB dosyasındaki özel isim eşleşmeleri
TABLE_NAME_OVERRIDES = {
    "AEGRT": "AEGTR_tablo"
}


def get_table_column_names(data, field_name):
    """
    Extract column names from a MATLAB table-name variable.
    """

    table_name = TABLE_NAME_OVERRIDES.get(
        field_name,
        f"{field_name}_tablo"
    )

    if table_name not in data:
        raise KeyError(
            f"Table definition not found: {table_name}"
        )

    columns = np.asarray(
        data[table_name],
        dtype=object
    ).reshape(-1)

    return [str(column).strip() for column in columns]


def process_data_field(data, field_name):
    """
    Extract and validate a numerical data field.

    Returns
    -------
    tuple
        (data_matrix, column_names)
    """

    if field_name not in data:
        raise KeyError(
            f"Data field not found: {field_name}"
        )

    matrix = np.asarray(data[field_name])

    if matrix.ndim == 1:
        matrix = matrix.reshape(-1, 1)

    if matrix.ndim != 2:
        raise ValueError(
            f"{field_name} must be a 2D matrix. "
            f"Received shape: {matrix.shape}"
        )

    if not np.issubdtype(matrix.dtype, np.number):
        raise TypeError(
            f"{field_name} must contain numerical data"
        )

    columns = get_table_column_names(
        data,
        field_name
    )

    if matrix.shape[1] != len(columns):
        raise ValueError(
            f"Column mismatch for {field_name}: "
            f"data has {matrix.shape[1]} columns, "
            f"but table definition has {len(columns)}"
        )

    return matrix, columns
