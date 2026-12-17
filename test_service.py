import json

from service import with_approval, summarize


with open(
    "data/expenses.json",
    "r",
    encoding="utf-8"
) as file:

    expenses = json.load(file)


print("EXPENSE APPROVAL REPORT")

for expense in expenses:

    result = with_approval(expense)

    print(
        result["id"],
        result["employee"],
        result["category"],
        result["amount"],
        result["approval"]
    )


print("\nEXPENSE SUMMARY")

print(
    json.dumps(
        summarize(expenses),
        indent=2
    )
)