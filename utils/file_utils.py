from pathlib import Path


def read_lines(path):
    """Read non-empty UTF-8 lines, assuming one item per line."""
    path = Path(path)
    if not path.is_file():
        raise FileNotFoundError(f"Missing {path}. Check the official data directory.")
    return [line.strip() for line in path.read_text(encoding="utf-8-sig").splitlines() if line.strip()]


def save_excel(rows, path, columns=None):
    """Export a list of dictionaries to Excel and return the DataFrame."""
    import pandas as pd
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    df = pd.DataFrame(rows, columns=columns)
    df.to_excel(path, index=False, engine="openpyxl")
    return df


def read_scenarios(path):
    """Read complete SCENARIO A/B blocks, keeping their location and details."""
    import re
    text = Path(path).read_text(encoding="utf-8-sig").strip()
    blocks = [part.strip() for part in re.split(r"(?m)(?=^SCENARIO [A-Z]+:)", text) if part.strip()]
    if not blocks or any(not block.startswith("SCENARIO ") for block in blocks):
        raise ValueError("Expected blocks beginning with SCENARIO headers.")
    return blocks


def read_incidents(path):
    """Read pipe-separated incident rows, excluding the header; keep values as strings."""
    import csv
    with Path(path).open(encoding="utf-8-sig", newline="") as f:
        reader = csv.reader(f, delimiter="|", skipinitialspace=True)
        rows = [[value.strip() for value in row] for row in reader if any(value.strip() for value in row)]
    if not rows or rows[0] != ["ID", "Time", "Area", "People", "Ages", "Main Need", "Message"]:
        raise ValueError("Unexpected incident table header.")
    header = rows[0]
    if any(len(row) != len(header) for row in rows[1:]):
        raise ValueError("Unexpected incident row length.")
    return [dict(zip(header, row)) for row in rows[1:]]
