import csv
import json
import re

from pathlib import Path
from typing import Generator


BASE_DIR = Path(__file__).resolve().parent

CSV_FILE = BASE_DIR / "data" / "expenses.csv"

JSON_FILE = BASE_DIR / "data" / "expenses.json"


def load_csv() -> list[dict[str, int | float | str | None]]:

    expenses = []

    loaded_ids = set()

    skipped_ids = []

    with open(
        CSV_FILE,
        mode="r",
        newline="",
        encoding="utf-8-sig"
    ) as csv_file:

        first_line = csv_file.readline()
        csv_file.seek(0)

        delimiter = next(
            (candidate for candidate in (",", "\t", ";", "|") if candidate in first_line),
            None
        )

        if delimiter:
            reader = csv.DictReader(csv_file, delimiter=delimiter)
            fieldnames = reader.fieldnames
            if fieldnames is None:
                raise ValueError(f"{CSV_FILE} does not contain a header row")

            fieldnames = [field.strip().lower() for field in fieldnames]
            rows = (
                {
                    key.strip().lower(): value
                    for key, value in row.items()
                    if key is not None
                }
                for row in reader
            )
        else:
            lines = [line.strip() for line in csv_file if line.strip()]
            if not lines:
                raise ValueError(f"{CSV_FILE} is empty")

            fieldnames = [
                field.strip().lower()
                for field in re.split(r"\s{2,}", lines[0])
            ]

            def whitespace_rows() -> Generator[dict[str, str], None, None]:
                for line_number, line in enumerate(lines[1:], start=2):
                    values = re.split(r"\s{2,}", line)

                    if values and all(re.fullmatch(r"-+", value) for value in values):
                        continue

                    if len(values) != len(fieldnames):
                        raise ValueError(
                            f"Malformed row in {CSV_FILE} at line {line_number}: "
                            f"expected {len(fieldnames)} columns, found {len(values)}"
                        )

                    yield dict(zip(fieldnames, values))

            rows = whitespace_rows()

        required_fields = {"id", "employee", "category", "amount"}
        missing_fields = required_fields - set(fieldnames)
        if missing_fields:
            raise ValueError(
                f"{CSV_FILE} must include columns: "
                f"{', '.join(sorted(required_fields))}; "
                f"found: {', '.join(fieldnames)}"
            )

        for row in rows:

            # Convert data types
            try:

                expense_id = int(row.get("id") or "")

                amount = float(row.get("amount") or "")

            except (TypeError, ValueError):

                skipped_ids.append(row.get("id") or "")

                continue

            # Reject zero or negative amounts
            if amount <= 0:

                skipped_ids.append(str(expense_id))

                continue

            # Reject duplicate IDs
            if expense_id in loaded_ids:

                skipped_ids.append(str(expense_id))

                continue

            # Convert empty employee to None
            employee = (row.get("employee") or "").strip()

            if employee.casefold() in {"", "(none)"}:

                employee = None

            # Create clean expense dictionary
            expense = {
                "id": expense_id,
                "employee": employee,
                "category": (row.get("category") or "").strip(),
                "amount": amount,
                "status": "PENDING"
            }

            expenses.append(expense)

            loaded_ids.add(expense_id)

    # Write clean records to JSON
    with open(
        JSON_FILE,
        mode="w",
        encoding="utf-8"
    ) as json_file:

        json.dump(
            expenses,
            json_file,
            indent=2
        )

    # Print summary
    print(
        f"Loaded {len(expenses)}, "
        f"skipped {len(skipped_ids)} "
        f"(ids {', '.join(skipped_ids)})"
    )

    return expenses


if __name__ == "__main__":

    load_csv()