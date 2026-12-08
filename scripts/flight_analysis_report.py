from src.data_loader import load_mat_file
from src.table_builder import create_tables_from_struct
from src.flight_analyzer import analyze_flight_tables
from src.flight_comparator import compare_flights


FLIGHT_FILES = {
    "Flight 1": "UCUS_VERI_1.mat",
    "Flight 2": "UCUS_VERI_2.mat",
}


def load_flight_tables(filename):
    data = load_mat_file(filename)
    return create_tables_from_struct(data)


def print_analysis(flight_name, tables):
    print("\n" + "=" * 70)
    print(f"{flight_name} - FLIGHT DATA ANALYSIS")
    print("=" * 70)

    reports = analyze_flight_tables(tables)

    for group, report in reports.items():
        print(f"\n[{group}]")
        print(f"Rows: {report['rows']}")
        print(f"Columns: {report['columns']}")

        if "time" in report:
            time = report["time"]
            print(f"Elapsed time (raw units): {time['elapsed_time_raw']}")
            print(f"Median interval (raw units): {time['median_interval_raw']}")
            print(f"Non-increasing intervals: {time['non_increasing_intervals']}")

        for parameter, stats in report["parameters"].items():
            print(f"\n  {parameter}")
            print(f"    Mean:   {stats['mean']:.4f}")
            print(f"    Std:    {stats['std']:.4f}")
            print(f"    Min:    {stats['min']:.4f}")
            print(f"    Max:    {stats['max']:.4f}")
            print(f"    Median: {stats['median']:.4f}")


def print_comparison(flight_1, flight_2):
    comparison = compare_flights(flight_1, flight_2)

    print("\n" + "=" * 70)
    print("FLIGHT COMPARISON")
    print("=" * 70)

    for group, parameters in comparison.items():
        print(f"\n[{group}]")

        for parameter, values in parameters.items():
            print(
                f"{parameter}: "
                f"Flight 1 mean={values['flight_1_mean']:.4f}, "
                f"Flight 2 mean={values['flight_2_mean']:.4f}, "
                f"Difference={values['mean_difference']:.4f}"
            )


def main():
    flight_tables = {}

    for flight_name, filename in FLIGHT_FILES.items():
        tables = load_flight_tables(filename)
        flight_tables[flight_name] = tables
        print_analysis(flight_name, tables)

    print_comparison(
        flight_tables["Flight 1"],
        flight_tables["Flight 2"],
    )


if __name__ == "__main__":
    main()
