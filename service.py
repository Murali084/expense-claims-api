from decimal import Decimal
from typing import Any, Literal


# Function 1: Determine approval
def determine_approval(
    expense: dict[str, Any]
) -> Literal["INVALID", "FINANCE_REVIEW", "MANAGER_REVIEW", "AUTO_APPROVE"]:

    employee = expense.get("employee")

    amount = expense["amount"]

    category = expense["category"]

    if not employee or not employee.strip():

        return "INVALID"

    elif amount > 50000:

        return "FINANCE_REVIEW"

    elif amount >= 10000:

        return "MANAGER_REVIEW"

    elif category == "EQUIPMENT" and amount >= 5000:

        return "MANAGER_REVIEW"

    else:

        return "AUTO_APPROVE"


# Function 2: Add approval to expense
def with_approval(expense: dict[str, Any]) -> dict[str, Any]:

    result = expense.copy()

    result["approval"] = determine_approval(expense)

    return result


# Function 3: Generate expense summary
def summarize(
    expenses: list[dict[str, Any]]
) -> dict[str, int | float | dict[str, int | float]]:

    total_claims = len(expenses)

    total_amount = Decimal("0")

    by_approval = {
        "AUTO_APPROVE": 0,
        "MANAGER_REVIEW": 0,
        "FINANCE_REVIEW": 0,
        "INVALID": 0
    }

    by_category = {}

    for expense in expenses:

        amount = Decimal(str(expense["amount"]))

        category = expense["category"]

        approval = determine_approval(expense)

        # Calculate total amount
        total_amount += amount

        # Count approval categories
        by_approval[approval] += 1

        # Calculate category totals
        if category in by_category:

            by_category[category] += amount

        else:

            by_category[category] = amount

    return {
        "total_claims": total_claims,
        "total_amount": float(round(total_amount, 2)),
        "by_approval": by_approval,
        "by_category": {
            category: float(round(amount, 2))
            for category, amount in by_category.items()
        }
    }