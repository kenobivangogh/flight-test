from src.flight_analyzer import analyze_flight_tables


def compare_flights(flight_1_tables, flight_2_tables):
    analysis_1 = analyze_flight_tables(flight_1_tables)
    analysis_2 = analyze_flight_tables(flight_2_tables)

    comparison = {}

    common_groups = sorted(set(analysis_1) & set(analysis_2))

    for group in common_groups:
        parameters_1 = analysis_1[group]["parameters"]
        parameters_2 = analysis_2[group]["parameters"]

        common_parameters = sorted(
            set(parameters_1) & set(parameters_2)
        )

        group_comparison = {}

        for parameter in common_parameters:
            first = parameters_1[parameter]
            second = parameters_2[parameter]

            group_comparison[parameter] = {
                "flight_1_mean": first["mean"],
                "flight_2_mean": second["mean"],
                "mean_difference": second["mean"] - first["mean"],
                "flight_1_min": first["min"],
                "flight_2_min": second["min"],
                "flight_1_max": first["max"],
                "flight_2_max": second["max"],
            }

        comparison[group] = group_comparison

    return comparison
