from typing import Literal, Optional

from pydantic import BaseModel, Field


class Expense(BaseModel):

    id: int

    employee: Optional[str] = None

    category: Literal["TRAVEL", "MEALS", "EQUIPMENT", "TRAINING"]

    amount: float = Field(
        gt=0,
        allow_inf_nan=False
    )

    status: str = "PENDING"