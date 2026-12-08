
from src.data_loader import load_mat_file
from src.table_builder import (
    create_table_from_struct,
    create_tables_from_struct
)


def test_gps_table():
    data = load_mat_file("UCUS_VERI_1.mat")

    table = create_table_from_struct(data, "GPS")

    assert table.shape == (2959, 4)

    assert list(table.columns) == [
        "SistemZamani",
        "YerHizi",
        "Yerizi",
        "DuseyHiz"
    ]


def test_iyrs_table():
    data = load_mat_file("UCUS_VERI_1.mat")

    table = create_table_from_struct(data, "IYRS")

    assert table.shape == (14795, 7)

    assert "Yatis" in table.columns
    assert "Dikilme" in table.columns
    assert "Yonelme" in table.columns


def test_imu_table():
    data = load_mat_file("UCUS_VERI_1.mat")

    table = create_table_from_struct(data, "IMU")

    assert table.shape == (29590, 7)

    assert "GyrX" in table.columns
    assert "IvmeZ" in table.columns


def test_aegert_table():
    data = load_mat_file("UCUS_VERI_1.mat")

    table = create_table_from_struct(data, "AEGRT")

    assert table.shape == (14795, 6)
    assert "Aileron" in table.columns
    assert "Elevator" in table.columns


def test_all_available_tables():
    data = load_mat_file("UCUS_VERI_1.mat")

    tables = create_tables_from_struct(data)

    assert "GPS" in tables
    assert "IMU" in tables
    assert "IYRS" in tables
    assert "AEGRT" in tables

    assert len(tables) == 8
