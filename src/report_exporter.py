import json
import pandas as pd


def analysis_to_dataframe(flight_name, reports):
    rows = []

    for group, report in reports.items():
        time_info = report.get("time", {})

        for parameter, stats in report["parameters"].items():
            rows.append({
                "flight": flight_name,
                "data_group": group,
                "parameter": parameter,
                "count": stats["count"],
                "mean": stats["mean"],
                "std": stats["std"],
                "min": stats["min"],
                "max": stats["max"],
                "median": stats["median"],
                "elapsed_time_raw": time_info.get("elapsed_time_raw"),
                "median_interval_raw": time_info.get("median_interval_raw"),
            })

    return pd.DataFrame(rows)


def export_analysis_csv(flight_name, reports):
    dataframe = analysis_to_dataframe(flight_name, reports)
    return dataframe.to_csv(index=False)


def export_analysis_json(flight_name, reports):
    payload = {
        "flight": flight_name,
        "data_groups": reports,
    }

    return json.dumps(payload, indent=4, ensure_ascii=False, allow_nan=False)


def comparison_to_dataframe(comparison):
    rows = []

    for group, parameters in comparison.items():
        for parameter, values in parameters.items():
            rows.append({
                "data_group": group,
                "parameter": parameter,
                **values,
            })

    return pd.DataFrame(rows)


def export_comparison_csv(comparison):
    dataframe = comparison_to_dataframe(comparison)
    return dataframe.to_csv(index=False)
