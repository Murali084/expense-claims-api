from typing import Any

from database import get_connection


# Function 1: Retrieve all expenses
def get_all_expenses() -> list[dict[str, Any]]:

    with get_connection() as connection:

        with connection.cursor() as cursor:

            query = """
                SELECT *
                FROM expenses
                ORDER BY id
            """

            cursor.execute(query)

            return cursor.fetchall()


# Function 2: Retrieve expense by ID
def get_expense(expense_id: int) -> dict[str, Any] | None:

    with get_connection() as connection:

        with connection.cursor() as cursor:

            query = """
                SELECT *
                FROM expenses
                WHERE id = %s
            """

            cursor.execute(
                query,
                (expense_id,)
            )

            return cursor.fetchone()


# Function 3: Insert expense
def add_expense(expense: dict[str, Any]) -> dict[str, Any] | None:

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
                RETURNING *
            """

            values = (
                expense["id"],
                expense["employee"],
                expense["category"],
                expense["amount"],
                expense["status"]
            )

            cursor.execute(query, values)

            return cursor.fetchone()


# Function 4: Update expense
def update_expense(
    expense_id: int,
    expense: dict[str, Any]
) -> dict[str, Any] | None:

    with get_connection() as connection:

        with connection.cursor() as cursor:

            query = """
                UPDATE expenses
                SET employee = %s,
                    category = %s,
                    amount = %s,
                    status = %s
                WHERE id = %s
                RETURNING *
            """

            values = (
                expense["employee"],
                expense["category"],
                expense["amount"],
                expense["status"],
                expense_id
            )

            cursor.execute(query, values)

            return cursor.fetchone()


# Function 5: Delete expense
def delete_expense(expense_id: int) -> bool:

    with get_connection() as connection:

        with connection.cursor() as cursor:

            query = """
                DELETE FROM expenses
                WHERE id = %s
            """

            cursor.execute(
                query,
                (expense_id,)
            )

            return cursor.rowcount > 0