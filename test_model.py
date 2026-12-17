from models import Expense
from pydantic import ValidationError


try:

    expense = Expense(
        id=1,
        employee="Asha",
        category="TRAVEL",
        amount="4200"
    )

    print("Valid expense:")

    print(expense.model_dump())

    print("Amount type:", type(expense.amount))

except ValidationError as error:

    print(error)


try:

    expense = Expense(
        id=2,
        category="MEALS",
        amount="abc"
    )

except ValidationError as error:

    print("\nInvalid amount:")

    print(error)


try:

    expense = Expense(
        id=3,
        category="MEALS",
        amount=-5
    )

except ValidationError as error:

    print("\nNegative amount:")

    print(error)