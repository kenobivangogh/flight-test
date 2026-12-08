
from pathlib import Path

from scipy.io import loadmat


def load_mat_file(file_path):
    """
    Load a MATLAB MAT file and return its variables.

    Parameters
    ----------
    file_path : str or Path
        Path to the MAT file.

    Returns
    -------
    dict
        Dictionary containing MATLAB variables.
    """
    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(
            f"MAT file not found: {file_path}"
        )

    if file_path.suffix.lower() != ".mat":
        raise ValueError("File must have a .mat extension")

    try:
        raw_data = loadmat(
            file_path,
            squeeze_me=True,
            struct_as_record=False
        )
    except (OSError, ValueError, NotImplementedError) as error:
        raise ValueError(
            f"Could not read MAT file: {file_path}"
        ) from error

    return {
        key: value
        for key, value in raw_data.items()
        if not key.startswith("__")
    }


def get_variable_names(data):
    """Return the variable names stored in loaded MAT data."""
    return list(data.keys())


def inspect_mat_file(file_path):
    """Return basic information about variables in a MAT file."""
    data = load_mat_file(file_path)

    report = {}

    for name, value in data.items():
        report[name] = {
            "shape": getattr(value, "shape", None),
            "dtype": str(getattr(value, "dtype", type(value).__name__))
        }

    return report
