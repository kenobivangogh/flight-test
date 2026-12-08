import json

from src.report_exporter import (
    analysis_to_dataframe,
    export_analysis_csv,
    export_analysis_json,
    comparison_to_dataframe,
    export_comparison_csv,
)


SAMPLE_REPORT = {
    "GPS": {
        "rows": 3,
        "columns": 2,
        "parameters": {
            "YerHizi": {
                "count": 3,
                "mean": 20.0,
                "std": 10.0,
                "min": 10.0,
                "max": 30.0,
                "median": 20.0,
            }
        },
        "time": {
            "elapsed_time_raw": 200.0,
            "median_interval_raw": 100.0,
        },
    }
}


SAMPLE_COMPARISON = {
    "GPS": {
        "YerHizi": {
            "flight_1_mean": 20.0,
            "flight_2_mean": 30.0,
            "mean_difference": 10.0,
            "flight_1_min": 10.0,
            "flight_2_min": 20.0,
            "flight_1_max": 30.0,
            "flight_2_max": 40.0,
        }
    }
}


def test_analysis_to_dataframe():
    dataframe = analysis_to_dataframe("Flight 1", SAMPLE_REPORT)

    assert len(dataframe) == 1
    assert dataframe.iloc[0]["parameter"] == "YerHizi"
    assert dataframe.iloc[0]["mean"] == 20.0


def test_export_analysis_csv():
    csv_content = export_analysis_csv("Flight 1", SAMPLE_REPORT)

    assert "flight,data_group,parameter" in csv_content
    assert "Flight 1,GPS,YerHizi" in csv_content


def test_export_analysis_json():
    json_content = export_analysis_json("Flight 1", SAMPLE_REPORT)
    parsed = json.loads(json_content)

    assert parsed["flight"] == "Flight 1"
    assert "GPS" in parsed["data_groups"]


def test_comparison_to_dataframe():
    dataframe = comparison_to_dataframe(SAMPLE_COMPARISON)

    assert len(dataframe) == 1
    assert dataframe.iloc[0]["data_group"] == "GPS"
    assert dataframe.iloc[0]["mean_difference"] == 10.0


def test_export_comparison_csv():
    csv_content = export_comparison_csv(SAMPLE_COMPARISON)

    assert "data_group,parameter" in csv_content
    assert "GPS,YerHizi" in csv_content
