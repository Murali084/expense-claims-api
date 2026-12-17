import json

from pathlib import Path

from database import get_connection


BASE_DIR = Path(__file__).resolve().parent

JSON_FILE = BASE_DIR / "data" / "expenses.json"


def seed_database() -> None:

    with open(
        JSON_FILE,
        mode="r",
        encoding="utf-8"
    ) as file:

        expenses = json.load(file)

    inserted = 0

    skipped = 0

    with get_connection() as connection:

        with connection.cursor() as cursor:

            query = """
                INSERT INTO expenses (
                    id,
                    employee,
                    category,
                    amount,
                    status
                )
                VALUES (%s, %s, %s, %s, %s)
                ON CONFLICT (id) DO NOTHING
            """

            for expense in expenses:

                values = (
                    expense["id"],
                    expense["employee"],
                    expense["category"],
                    expense["amount"],
                    expense["status"]
                )

                cursor.execute(query, values)

                if cursor.rowcount == 1:

                    inserted += 1

                else:

                    skipped += 1

    print(
        f"Inserted {inserted}, "
        f"skipped {skipped}"
    )


if __name__ == "__main__":

    seed_database()