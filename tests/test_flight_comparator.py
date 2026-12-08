import pandas as pd

from src.flight_comparator import compare_flights


def test_compare_flights_common_parameters():
    flight_1 = {
        "GPS": pd.DataFrame({
            "SistemZamani": [100, 200, 300],
            "YerHizi": [10, 20, 30],
        })
    }

    flight_2 = {
        "GPS": pd.DataFrame({
            "SistemZamani": [100, 200, 300],
            "YerHizi": [20, 30, 40],
        })
    }

    result = compare_flights(flight_1, flight_2)

    assert "GPS" in result
    assert result["GPS"]["YerHizi"]["flight_1_mean"] == 20
    assert result["GPS"]["YerHizi"]["flight_2_mean"] == 30
    assert result["GPS"]["YerHizi"]["mean_difference"] == 10


def test_compare_flights_ignores_non_common_groups():
    flight_1 = {
        "GPS": pd.DataFrame({"Hiz": [10, 20]}),
        "IMU": pd.DataFrame({"IvmeX": [1, 2]}),
    }

    flight_2 = {
        "GPS": pd.DataFrame({"Hiz": [20, 30]}),
    }

    result = compare_flights(flight_1, flight_2)

    assert list(result) == ["GPS"]
    assert "IMU" not in result
