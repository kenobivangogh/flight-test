from pathlib import Path
import sys

import pandas as pd
import plotly.express as px
import streamlit as st

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from src.data_loader import load_mat_file
from src.table_builder import create_tables_from_struct
from src.flight_analyzer import analyze_flight_tables
from src.flight_comparator import compare_flights
from src.report_exporter import (
    export_analysis_csv,
    export_analysis_json,
    export_comparison_csv,
)


FLIGHT_FILES = {
    "Flight 1": "UCUS_VERI_1.mat",
    "Flight 2": "UCUS_VERI_2.mat",
}


st.set_page_config(
    page_title="Flight Test Analysis",
    page_icon="✈️",
    layout="wide",
)


@st.cache_data(show_spinner="Loading flight data...")
def load_flight(filename):
    data = load_mat_file(PROJECT_ROOT / filename)
    return create_tables_from_struct(data)


def get_flight_tables(flight_name):
    return load_flight(FLIGHT_FILES[flight_name])


def show_metric(label, value):
    st.metric(label, value)


st.title("✈️ Flight Test Analysis")
st.caption("Interactive flight data exploration and comparison")

with st.sidebar:
    st.header("Navigation")
    page = st.radio(
        "Select a page",
        ["Overview", "Flight Explorer", "Flight Comparison"],
    )

    st.divider()
    st.caption("Flight Test Analysis v0.3")


# Load both datasets for overview and comparison.
flight_tables = {
    name: get_flight_tables(name)
    for name in FLIGHT_FILES
}


if page == "Overview":
    st.header("Flight Overview")

    selected_flight = st.selectbox(
        "Select flight",
        list(FLIGHT_FILES.keys()),
    )
    tables = flight_tables[selected_flight]
    reports = analyze_flight_tables(tables)

    total_rows = sum(len(df) for df in tables.values())
    total_groups = len(tables)

    col1, col2, col3 = st.columns(3)
    with col1:
        show_metric("Flight", selected_flight)
    with col2:
        show_metric("Data groups", total_groups)
    with col3:
        show_metric("Total data rows", f"{total_rows:,}")

    st.subheader("Available Data Groups")

    overview_rows = []
    for group, dataframe in tables.items():
        overview_rows.append({
            "Data Group": group,
            "Rows": len(dataframe),
            "Columns": len(dataframe.columns),
            "Parameters": ", ".join(
                column for column in dataframe.columns
                if column != "SistemZamani"
            ),
        })

    st.dataframe(
        pd.DataFrame(overview_rows),
        use_container_width=True,
        hide_index=True,
    )

    st.subheader("Data Quality and Statistics")

    selected_group = st.selectbox(
        "Select data group for details",
        list(tables.keys()),
        key="overview_group",
    )
    st.dataframe(
        pd.DataFrame(reports[selected_group]["parameters"]).T,
        use_container_width=True,
    )

    st.subheader("Download Analysis Report")
    export_col1, export_col2 = st.columns(2)

    with export_col1:
        st.download_button(
            "Download Analysis CSV",
            data=export_analysis_csv(selected_flight, reports),
            file_name=f"{selected_flight.lower().replace(' ', '_')}_analysis.csv",
            mime="text/csv",
        )

    with export_col2:
        st.download_button(
            "Download Analysis JSON",
            data=export_analysis_json(selected_flight, reports),
            file_name=f"{selected_flight.lower().replace(' ', '_')}_analysis.json",
            mime="application/json",
        )


elif page == "Flight Explorer":
    st.header("Flight Data Explorer")

    selected_flight = st.selectbox(
        "Select flight",
        list(FLIGHT_FILES.keys()),
    )
    tables = flight_tables[selected_flight]

    selected_group = st.selectbox(
        "Select data group",
        list(tables.keys()),
    )
    dataframe = tables[selected_group]

    parameter_columns = [
        column for column in dataframe.select_dtypes(include="number").columns
        if column != "SistemZamani"
    ]

    st.subheader(f"{selected_flight} / {selected_group}")

    metric_columns = st.columns(3)
    with metric_columns[0]:
        show_metric("Rows", f"{len(dataframe):,}")
    with metric_columns[1]:
        show_metric("Columns", len(dataframe.columns))
    with metric_columns[2]:
        show_metric("Parameters", len(parameter_columns))

    if parameter_columns:
        selected_parameters = st.multiselect(
            "Parameters to visualize",
            parameter_columns,
            default=parameter_columns[:min(3, len(parameter_columns))],
        )

        if selected_parameters:
            if "SistemZamani" in dataframe.columns:
                figure = px.line(
                    dataframe,
                    x="SistemZamani",
                    y=selected_parameters,
                    title=f"{selected_group} - Flight Parameters",
                    labels={
                        "SistemZamani": "System Time (raw units)",
                        "value": "Value",
                        "variable": "Parameter",
                    },
                )
            else:
                plot_data = dataframe[selected_parameters].reset_index()
                figure = px.line(
                    plot_data,
                    x="index",
                    y=selected_parameters,
                    title=f"{selected_group} - Flight Parameters",
                )

            figure.update_layout(hovermode="x unified")
            st.plotly_chart(figure, use_container_width=True)
        else:
            st.info("Select at least one parameter to display a chart.")

    st.subheader("Parameter Statistics")
    analysis = analyze_flight_tables(tables)[selected_group]
    statistics = pd.DataFrame(analysis["parameters"]).T
    st.dataframe(statistics, use_container_width=True)

    st.subheader("Raw Data Preview")
    st.dataframe(dataframe.head(100), use_container_width=True)

    csv_data = dataframe.to_csv(index=False).encode("utf-8")
    st.download_button(
        "Download selected data as CSV",
        data=csv_data,
        file_name=f"{selected_flight.lower().replace(' ', '_')}_{selected_group.lower()}.csv",
        mime="text/csv",
    )


elif page == "Flight Comparison":
    st.header("Flight Comparison")

    flight_1 = flight_tables["Flight 1"]
    flight_2 = flight_tables["Flight 2"]

    comparison = compare_flights(flight_1, flight_2)
    common_groups = list(comparison.keys())

    if not common_groups:
        st.warning("No common data groups are available for comparison.")
    else:
        selected_group = st.selectbox(
            "Select common data group",
            common_groups,
        )

        group_comparison = comparison[selected_group]

        if not group_comparison:
            st.warning("No common numerical parameters are available.")
        else:
            comparison_df = pd.DataFrame(group_comparison).T
            st.subheader(f"{selected_group} - Comparison")
            st.dataframe(comparison_df, use_container_width=True)

            st.download_button(
                "Download Flight Comparison CSV",
                data=export_comparison_csv(comparison),
                file_name="flight_comparison.csv",
                mime="text/csv",
            )

            selected_parameter = st.selectbox(
                "Select parameter to compare",
                list(group_comparison.keys()),
            )

            values = group_comparison[selected_parameter]
            chart_data = pd.DataFrame({
                "Flight": ["Flight 1", "Flight 2"],
                "Mean": [
                    values["flight_1_mean"],
                    values["flight_2_mean"],
                ],
            })

            figure = px.bar(
                chart_data,
                x="Flight",
                y="Mean",
                title=f"{selected_parameter} - Mean Value Comparison",
                text_auto=".4f",
            )
            st.plotly_chart(figure, use_container_width=True)

            st.metric(
                "Mean difference (Flight 2 - Flight 1)",
                f"{values['mean_difference']:.4f}",
            )

st.divider()
st.caption(
    "Flight Test Analysis | v0.3 | "
    "Timestamp values are displayed in their original units."
)
