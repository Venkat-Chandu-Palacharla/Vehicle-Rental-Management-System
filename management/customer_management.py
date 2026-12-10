"""Customer registration, lookup, and updates."""

from models import Customer
from utils.file_handler import JsonFileStore
from utils.identifiers import next_identifier
from utils.validation import required_text, valid_email, valid_licence, valid_mobile, valid_name


class CustomerManagement:
    """Owns validated customer records and persists every change."""

    def __init__(self, store: JsonFileStore) -> None:
        self._store = store
        self._customers = {
            customer.customer_id: customer
            for customer in (Customer.from_dict(row) for row in store.load())
        }

    def _save(self, customers: dict[str, Customer]) -> None:
        self._store.save([customer.to_dict() for customer in customers.values()])
        self._customers = customers

    def register_customer(
        self, full_name: str, email: str, mobile_number: str, driving_licence_number: str
    ) -> Customer:
        customer = Customer(
            next_identifier("C", list(self._customers)),
            valid_name(full_name),
            valid_email(email),
            valid_mobile(mobile_number),
            valid_licence(driving_licence_number),
        )
        updated = dict(self._customers)
        updated[customer.customer_id] = customer
        self._save(updated)
        return customer

    def get_customer(self, customer_id: str) -> Customer:
        try:
            return self._customers[customer_id.upper()]
        except KeyError as error:
            raise ValueError(f"Customer {customer_id} was not found.") from error

    def list_customers(self) -> list[Customer]:
        return list(self._customers.values())

    def update_customer(self, customer_id: str, **changes) -> Customer:
        customer = self.get_customer(customer_id)
        allowed = {"full_name", "email", "mobile_number", "driving_licence_number"}
        unknown = set(changes) - allowed
        if unknown:
            raise ValueError(f"Unsupported customer fields: {', '.join(sorted(unknown))}.")
        values = {
            "full_name": customer.full_name,
            "email": customer.email,
            "mobile_number": customer.mobile_number,
            "driving_licence_number": customer.driving_licence_number,
        }
        values.update({key: value for key, value in changes.items() if value is not None})
        updated_customer = Customer(
            customer.customer_id,
            valid_name(values["full_name"]),
            valid_email(values["email"]),
            valid_mobile(values["mobile_number"]),
            valid_licence(values["driving_licence_number"]),
        )
        updated = dict(self._customers)
        updated[customer.customer_id] = updated_customer
        self._save(updated)
        return updated_customer
