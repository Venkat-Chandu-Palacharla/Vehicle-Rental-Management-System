"""Rental record and return lifecycle."""

from datetime import date
from decimal import Decimal
from typing import Optional


class Rental:
    """A rental contract, including its eventual return date."""

    def __init__(
        self,
        rental_id: str,
        customer_id: str,
        vehicle_id: str,
        rental_date: str,
        number_of_days: int,
        due_date: str,
        total_amount: Decimal,
        status: str = "Rented",
        return_date: Optional[str] = None,
    ) -> None:
        self._rental_id = rental_id
        self._customer_id = customer_id
        self._vehicle_id = vehicle_id
        self._rental_date = rental_date
        self._number_of_days = int(number_of_days)
        self._due_date = due_date
        self._total_amount = Decimal(str(total_amount))
        self._status = status
        self._return_date = return_date

    @property
    def rental_id(self) -> str:
        return self._rental_id

    @property
    def customer_id(self) -> str:
        return self._customer_id

    @property
    def vehicle_id(self) -> str:
        return self._vehicle_id

    @property
    def rental_date(self) -> str:
        return self._rental_date

    @property
    def number_of_days(self) -> int:
        return self._number_of_days

    @property
    def due_date(self) -> str:
        return self._due_date

    @property
    def total_amount(self) -> Decimal:
        return self._total_amount

    @property
    def status(self) -> str:
        return self._status

    @property
    def return_date(self) -> Optional[str]:
        return self._return_date

    def mark_returned(self, returned_on: Optional[date] = None) -> None:
        if self._status != "Rented":
            raise ValueError("This rental has already been returned.")
        self._return_date = (returned_on or date.today()).isoformat()
        self._status = "Returned"

    def to_dict(self) -> dict:
        return {
            "rental_id": self.rental_id,
            "customer_id": self.customer_id,
            "vehicle_id": self.vehicle_id,
            "rental_date": self.rental_date,
            "number_of_days": self.number_of_days,
            "due_date": self.due_date,
            "total_amount": str(self.total_amount),
            "status": self.status,
            "return_date": self.return_date,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Rental":
        return cls(
            rental_id=data["rental_id"],
            customer_id=data["customer_id"],
            vehicle_id=data["vehicle_id"],
            rental_date=data["rental_date"],
            number_of_days=data["number_of_days"],
            due_date=data["due_date"],
            total_amount=Decimal(str(data["total_amount"])),
            status=data["status"],
            return_date=data.get("return_date"),
        )
