"""Vehicle rental and return transactions."""

from datetime import date, timedelta

from models import Rental
from utils.file_handler import JsonFileStore
from utils.identifiers import next_identifier
from utils.validation import valid_positive_integer


class RentalManagement:
    """Coordinates vehicle availability and persistent rental history."""

    def __init__(self, store: JsonFileStore, vehicles, customers) -> None:
        self._store = store
        self._vehicles = vehicles
        self._customers = customers
        self._rentals = {
            rental.rental_id: rental
            for rental in (Rental.from_dict(row) for row in store.load())
        }
        self._validate_active_rentals()

    def _validate_active_rentals(self) -> None:
        active_vehicle_ids = [r.vehicle_id for r in self._rentals.values() if r.status == "Rented"]
        if len(active_vehicle_ids) != len(set(active_vehicle_ids)):
            raise ValueError("Rental data contains multiple active rentals for one vehicle.")
        active_vehicle_set = set(active_vehicle_ids)
        for vehicle in self._vehicles.list_vehicles():
            should_be_available = vehicle.vehicle_id not in active_vehicle_set
            if vehicle.is_available != should_be_available:
                self._vehicles.set_availability(vehicle.vehicle_id, should_be_available)

    def _save(self, rentals: dict[str, Rental]) -> None:
        self._store.save([rental.to_dict() for rental in rentals.values()])
        self._rentals = rentals

    def rent_vehicle(self, customer_id: str, vehicle_id: str, number_of_days: int) -> Rental:
        customer = self._customers.get_customer(customer_id)
        vehicle = self._vehicles.get_vehicle(vehicle_id)
        days = valid_positive_integer(str(number_of_days), "Rental duration")
        if not customer.driving_licence_number.strip():
            raise ValueError("A valid driving licence is required to rent a vehicle.")
        if not vehicle.is_available:
            raise ValueError(f"Vehicle {vehicle.vehicle_id} is not available.")
        rental_day = date.today()
        due_day = rental_day + timedelta(days=days)
        rental = Rental(
            rental_id=next_identifier("R", list(self._rentals)),
            customer_id=customer.customer_id,
            vehicle_id=vehicle.vehicle_id,
            rental_date=rental_day.isoformat(),
            number_of_days=days,
            due_date=due_day.isoformat(),
            total_amount=vehicle.price_per_day * days,
        )
        updated_rentals = dict(self._rentals)
        updated_rentals[rental.rental_id] = rental
        self._store.save([item.to_dict() for item in updated_rentals.values()])
        self._vehicles.set_availability(vehicle.vehicle_id, False)
        self._rentals = updated_rentals
        return rental

    def return_vehicle(self, rental_id: str) -> Rental:
        rental = self.get_rental(rental_id)
        if rental.status != "Rented":
            raise ValueError("Only a currently rented vehicle can be returned.")
        returned = Rental(
            rental.rental_id,
            rental.customer_id,
            rental.vehicle_id,
            rental.rental_date,
            rental.number_of_days,
            rental.due_date,
            rental.total_amount,
            "Returned",
            date.today().isoformat(),
        )
        updated_rentals = dict(self._rentals)
        updated_rentals[rental.rental_id] = returned
        self._store.save([item.to_dict() for item in updated_rentals.values()])
        self._vehicles.set_availability(rental.vehicle_id, True)
        self._rentals = updated_rentals
        return returned

    def get_rental(self, rental_id: str) -> Rental:
        try:
            return self._rentals[rental_id.upper()]
        except KeyError as error:
            raise ValueError(f"Rental {rental_id} was not found.") from error

    def list_rentals(self) -> list[Rental]:
        return list(self._rentals.values())

    def customer_history(self, customer_id: str) -> list[Rental]:
        customer = self._customers.get_customer(customer_id)
        return [r for r in self._rentals.values() if r.customer_id == customer.customer_id]

    def unpaid_rentals(self, payments) -> list[Rental]:
        paid_rental_ids = {payment.rental_id for payment in payments.list_payments()}
        return [r for r in self._rentals.values() if r.rental_id not in paid_rental_ids]
