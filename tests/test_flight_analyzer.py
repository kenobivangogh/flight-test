import pandas as pd
import pytest

from src.flight_analyzer import (
    analyze_dataframe,
    convert_elapsed_time_to_seconds,
)


def test_analyze_dataframe_statistics():
    dataframe = pd.DataFrame({
        "SistemZamani": [100, 200, 300],
        "Hiz": [10, 20, 30],
    })

    result = analyze_dataframe(dataframe)

    assert result["rows"] == 3
    assert result["parameters"]["Hiz"]["mean"] == 20
    assert result["parameters"]["Hiz"]["min"] == 10
    assert result["parameters"]["Hiz"]["max"] == 30
    assert result["parameters"]["Hiz"]["median"] == 20


def test_analyze_dataframe_time_information():
    dataframe = pd.DataFrame({
        "SistemZamani": [100, 200, 300, 400],
        "Hiz": [10, 20, 30, 40],
    })

    result = analyze_dataframe(dataframe)

    assert result["time"]["elapsed_time_raw"] == 300
    assert result["time"]["median_interval_raw"] == 100
    assert result["time"]["non_increasing_intervals"] == 0


def test_analyze_dataframe_rejects_non_dataframe():
    with pytest.raises(TypeError):
        analyze_dataframe([1, 2, 3])


def test_convert_microseconds_to_seconds():
    assert convert_elapsed_time_to_seconds(
        1_000_000, "microseconds"
    ) == 1


def test_convert_elapsed_time_rejects_unknown_unit():
    with pytest.raises(ValueError):
        convert_elapsed_time_to_seconds(1000, "unknown")
