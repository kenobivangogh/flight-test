
from src.data_loader import load_mat_file
from src.table_builder import create_tables_from_struct
from src.data_validator import validate_flight_tables


FLIGHT_FILES = {
    "Flight 1": "UCUS_VERI_1.mat",
    "Flight 2": "UCUS_VERI_2.mat"
}


def main():

    for flight_name, filename in FLIGHT_FILES.items():

        print("\n" + "=" * 65)
        print(f"{flight_name} DATA REPORT")
        print("=" * 65)

        data = load_mat_file(filename)
        tables = create_tables_from_struct(data)
        reports = validate_flight_tables(tables)

        for name, report in reports.items():

            print(f"\nData Group: {name}")
            print(f"Rows: {report['rows']}")
            print(f"Columns: {report['columns']}")
            print(f"Missing Values: {report['missing_values']}")
            print(f"Infinite Values: {report['infinite_values']}")
            print(f"Duplicate Columns: {report['duplicate_columns']}")
            print(f"Valid: {report['valid']}")

        print("\nTotal Data Groups:", len(tables))


if __name__ == "__main__":
    main()
