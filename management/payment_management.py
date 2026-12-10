"""Bill settlement and payment receipt management."""

from decimal import Decimal

from models import Payment
from utils.file_handler import JsonFileStore
from utils.identifiers import next_identifier
from utils.validation import valid_price


class PaymentManagement:
    """Stores payments and validates each bill settlement."""

    def __init__(self, store: JsonFileStore, rentals, customers) -> None:
        self._store = store
        self._rentals = rentals
        self._customers = customers
        self._payments = {
            payment.payment_id: payment
            for payment in (Payment.from_dict(row) for row in store.load())
        }

    def _save(self, payments: dict[str, Payment]) -> None:
        self._store.save([payment.to_dict() for payment in payments.values()])
        self._payments = payments

    def collect_payment(self, rental_id: str, amount: Decimal, method: str) -> Payment:
        rental = self._rentals.get_rental(rental_id)
        self._customers.get_customer(rental.customer_id)
        if any(payment.rental_id == rental.rental_id for payment in self._payments.values()):
            raise ValueError("This rental bill has already been paid.")
        payment_amount = valid_price(str(amount), "Payment amount")
        if payment_amount != rental.total_amount:
            raise ValueError(f"Payment must equal the bill total of {rental.total_amount:.2f}.")
        payment = Payment(
            next_identifier("P", list(self._payments)),
            rental.rental_id,
            rental.customer_id,
            payment_amount,
            method,
        )
        updated = dict(self._payments)
        updated[payment.payment_id] = payment
        self._save(updated)
        return payment

    def get_payment(self, payment_id: str) -> Payment:
        try:
            return self._payments[payment_id.upper()]
        except KeyError as error:
            raise ValueError(f"Payment {payment_id} was not found.") from error

    def list_payments(self) -> list[Payment]:
        return list(self._payments.values())

    def rental_payment(self, rental_id: str):
        return next((p for p in self._payments.values() if p.rental_id == rental_id.upper()), None)
