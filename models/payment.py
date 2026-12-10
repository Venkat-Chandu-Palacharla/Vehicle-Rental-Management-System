"""Payment transaction record."""

from datetime import datetime
from decimal import Decimal


class Payment:
    """A payment associated with a rental bill."""

    METHODS = ("Cash", "UPI", "Card")

    def __init__(
        self,
        payment_id: str,
        rental_id: str,
        customer_id: str,
        amount: Decimal,
        method: str,
        payment_date: str = "",
    ) -> None:
        if method not in self.METHODS:
            raise ValueError("Payment method must be Cash, UPI, or Card.")
        self._payment_id = payment_id
        self._rental_id = rental_id
        self._customer_id = customer_id
        self._amount = Decimal(str(amount))
        self._method = method
        self._payment_date = payment_date or datetime.now().isoformat(timespec="seconds")

    @property
    def payment_id(self) -> str:
        return self._payment_id

    @property
    def rental_id(self) -> str:
        return self._rental_id

    @property
    def customer_id(self) -> str:
        return self._customer_id

    @property
    def amount(self) -> Decimal:
        return self._amount

    @property
    def method(self) -> str:
        return self._method

    @property
    def payment_date(self) -> str:
        return self._payment_date

    def to_dict(self) -> dict:
        return {
            "payment_id": self.payment_id,
            "rental_id": self.rental_id,
            "customer_id": self.customer_id,
            "amount": str(self.amount),
            "method": self.method,
            "payment_date": self.payment_date,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Payment":
        return cls(
            payment_id=data["payment_id"],
            rental_id=data["rental_id"],
            customer_id=data["customer_id"],
            amount=Decimal(str(data["amount"])),
            method=data["method"],
            payment_date=data["payment_date"],
        )
