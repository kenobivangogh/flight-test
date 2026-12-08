
import pytest

from src.data_loader import (
    load_mat_file,
    get_variable_names,
    inspect_mat_file
)


def test_load_flight_data():
    data = load_mat_file("UCUS_VERI_1.mat")

    assert "GPS" in data
    assert "IYRS" in data
    assert "IMU" in data


def test_load_second_flight():
    data = load_mat_file("UCUS_VERI_2.mat")

    assert "GPS" in data
    assert "IYRS" in data


def test_variable_names():
    data = load_mat_file("ROTA_1.mat")

    names = get_variable_names(data)

    assert "ROTA" in names


def test_inspect_mat_file():
    report = inspect_mat_file("ROTA_1.mat")

    assert "ROTA" in report
    assert report["ROTA"]["shape"] == (11, 6)


def test_missing_file():
    with pytest.raises(FileNotFoundError):
        load_mat_file("missing_file.mat")
