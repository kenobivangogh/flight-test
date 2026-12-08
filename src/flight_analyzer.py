import numpy as np
import pandas as pd


def analyze_dataframe(dataframe, timestamp_column="SistemZamani"):
    if not isinstance(dataframe, pd.DataFrame):
        raise TypeError("Input must be a Pandas DataFrame")

    numeric = dataframe.select_dtypes(include=[np.number])
    if numeric.empty:
        raise ValueError("No numerical columns available for analysis")

    report = {
        "rows": len(dataframe),
        "columns": len(dataframe.columns),
        "parameters": {},
    }

    for column in numeric.columns:
        if column == timestamp_column:
            continue

        values = numeric[column].dropna()
        if values.empty:
            continue

        report["parameters"][column] = {
            "count": int(values.count()),
            "mean": float(values.mean()),
            "std": float(values.std()),
            "min": float(values.min()),
            "max": float(values.max()),
            "median": float(values.median()),
        }

    if timestamp_column in numeric.columns:
        timestamps = numeric[timestamp_column].dropna().to_numpy(dtype=float)
        timestamps = timestamps[np.isfinite(timestamps)]

        if len(timestamps):
            differences = np.diff(timestamps)
            positive_differences = differences[differences > 0]

            report["time"] = {
                "first_timestamp": float(timestamps[0]),
                "last_timestamp": float(timestamps[-1]),
                "elapsed_time_raw": float(timestamps[-1] - timestamps[0]),
                "timestamp_count": int(len(timestamps)),
                "non_increasing_intervals": int(np.sum(differences <= 0)),
                "median_interval_raw": (
                    float(np.median(positive_differences))
                    if len(positive_differences) else None
                ),
                "minimum_interval_raw": (
                    float(np.min(positive_differences))
                    if len(positive_differences) else None
                ),
                "maximum_interval_raw": (
                    float(np.max(positive_differences))
                    if len(positive_differences) else None
                ),
            }

    return report


def analyze_flight_tables(tables):
    return {
        name: analyze_dataframe(dataframe)
        for name, dataframe in tables.items()
    }


def convert_elapsed_time_to_seconds(elapsed_time, timestamp_unit):
    """Convert a timestamp difference to seconds using an explicit unit."""
    conversion_factors = {
        "seconds": 1,
        "milliseconds": 1_000,
        "microseconds": 1_000_000,
        "nanoseconds": 1_000_000_000,
    }

    if timestamp_unit not in conversion_factors:
        raise ValueError(
            f"Unsupported timestamp unit: {timestamp_unit}"
        )

    return elapsed_time / conversion_factors[timestamp_unit]
