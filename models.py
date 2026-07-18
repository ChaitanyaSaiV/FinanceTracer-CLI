from enum import Enum

class Category(Enum):
  FOOD = "food"
  RENT = "rent"
  TRANSPORT = "transport"
  ENTERTAINMENT = "entertainment"
  OTHER = "other"

  @classmethod
  def from_string(cls, value: str) -> Category:
    value_lower = value.lower().strip()
    for category in cls:
      if category.lower() == value_lower:
        return category
    valid = ", ".join(c.value for c in cls)
    raise ValueError(f"Invalid category: {value!r}. Valid options: {valid}")


from dataclasses import dataclass
from datetime import date

@dataclass(frozen=True)
class Expense:
  amount = float
  category = Category
  date = date
  description = str = ""

  def __post_init__(self):
    if self.amount <= 0:
      raise ValueError(
        f"amount must be positive : {self.amount}"
      )

  def to_dict(self) -> dict:
    return {
      "amount" : self.amount,
      "date" : self.date,
      "category" : self.category,
      "description" : self.description
    }
  @classmethod
  def from_dict(cls, data: dict) -> Expense:
    return cls(
      amount = data["amount"],
      category = Category.from_string(data["category"]),
      date = date.fromisoformat(data["date"]),
      description = data.get("description", ""),
    )
    
