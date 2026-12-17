from typing import Any

from fastapi import FastAPI, HTTPException

from psycopg.errors import UniqueViolation

from models import Expense

import repository

import service


app = FastAPI(
    title="Expense Claims API",
    description="PostgreSQL-backed Expense Claims API",
    version="1.0.0"
)


# GET all expenses
@app.get("/expenses", response_model=None)
def get_all_expenses(approval: str | None = None) -> list[dict[str, Any]]:

    expenses = repository.get_all_expenses()

    expenses_with_approval = [
        service.with_approval(expense)
        for expense in expenses
    ]

    if approval is not None:

        expenses_with_approval = [
            expense
            for expense in expenses_with_approval
            if expense["approval"] == approval
        ]

    return expenses_with_approval


# GET expense by ID
@app.get("/expenses/{expense_id}", response_model=None)
def get_expense(expense_id: int) -> dict[str, Any]:

    expense = repository.get_expense(expense_id)

    if expense is None:

        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    return service.with_approval(expense)


# POST - Create expense
@app.post("/expenses", status_code=200, response_model=None)
def create_expense(expense: Expense) -> dict[str, Any]:

    expense_data = expense.model_dump()

    try:

        new_expense = repository.add_expense(
            expense_data
        )

    except UniqueViolation:

        raise HTTPException(
            status_code=400,
            detail="Expense ID already exists"
        )

    if new_expense is None:

        raise HTTPException(
            status_code=500,
            detail="Failed to create expense"
        )

    return service.with_approval(new_expense)


# PUT - Update expense
@app.put("/expenses/{expense_id}", response_model=None)
def update_expense(
    expense_id: int,
    expense: Expense
) -> dict[str, Any]:

    if expense.id != expense_id:

        raise HTTPException(
            status_code=400,
            detail="Expense ID in the path must match the request body"
        )

    updated_expense = repository.update_expense(
        expense_id,
        expense.model_dump()
    )

    if updated_expense is None:

        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    return service.with_approval(updated_expense)


# DELETE expense
@app.delete("/expenses/{expense_id}", response_model=None)
def delete_expense(expense_id: int) -> dict[str, int]:

    deleted = repository.delete_expense(
        expense_id
    )

    if not deleted:

        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    return {
        "deleted": expense_id
    }


# GET expense summary
@app.get("/summary", response_model=None)
def get_summary() -> dict[str, int | float | dict[str, int | float]]:

    expenses = repository.get_all_expenses()

    return service.summarize(expenses)