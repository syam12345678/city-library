from pydantic import BaseModel, ConfigDict, computed_field
from datetime import date
from app.schemas.book import BookRead
from app.schemas.member import MemberRead
from typing import Literal


class LoanCreate(BaseModel):
    book_id: int
    member_id: int

class LoanRead(BaseModel):
    id: int
    book_id: int
    member_id: int
    due_date: date
    returned_date: date | None
    status: Literal["active", "overdue", "returned"]
    fine_per_day: int

    model_config = ConfigDict(from_attributes=True)

    @computed_field
    @property
    def days_overdue(self) -> int:
        if self.status != "overdue":
            return 0
        return max(0, (date.today() - self.due_date).days)

    @computed_field
    @property
    def fine_owed(self) -> int:
        return self.days_overdue * self.fine_per_day


class LoanReadWithDetails(LoanRead):
    book: BookRead
    member: MemberRead