"""Vehicle CRUD and availability management."""

from decimal import Decimal

from models import Vehicle
from utils.file_handler import JsonFileStore
from utils.identifiers import next_identifier
from utils.validation import required_text, valid_price


class VehicleManagement:
    """Owns vehicle records and persists each successful change."""

    def __init__(self, store: JsonFileStore) -> None:
        self._store = store
        self._vehicles = {
            vehicle.vehicle_id: vehicle
            for vehicle in (Vehicle.from_dict(row) for row in store.load())
        }
        self._validate_registrations()

    def _validate_registrations(self) -> None:
        registrations = [item.registration_number.casefold() for item in self._vehicles.values()]
        if len(registrations) != len(set(registrations)):
            raise ValueError("Vehicle data contains duplicate registration numbers.")

    def _save(self, vehicles: dict[str, Vehicle]) -> None:
        self._store.save([vehicle.to_dict() for vehicle in vehicles.values()])
        self._vehicles = vehicles

    def add_vehicle(
        self,
        name: str,
        vehicle_type: str,
        registration_number: str,
        model: str,
        price_per_day: Decimal,
    ) -> Vehicle:
        name = required_text(name, "Vehicle name")
        vehicle_type = required_text(vehicle_type, "Vehicle type")
        registration_number = required_text(registration_number, "Registration number").upper()
        model = required_text(model, "Model")
        price = valid_price(str(price_per_day))
        if any(v.registration_number.casefold() == registration_number.casefold() for v in self._vehicles.values()):
            raise ValueError("A vehicle with this registration number already exists.")
        vehicle_id = next_identifier("V", list(self._vehicles))
        vehicle = Vehicle(vehicle_id, name, vehicle_type, registration_number, model, price)
        updated = dict(self._vehicles)
        updated[vehicle_id] = vehicle
        self._save(updated)
        return vehicle

    def get_vehicle(self, vehicle_id: str) -> Vehicle:
        try:
            return self._vehicles[vehicle_id.upper()]
        except KeyError as error:
            raise ValueError(f"Vehicle {vehicle_id} was not found.") from error

    def list_vehicles(self, available_only: bool = False) -> list[Vehicle]:
        vehicles = list(self._vehicles.values())
        return [v for v in vehicles if v.is_available] if available_only else vehicles

    def update_vehicle(self, vehicle_id: str, **changes) -> Vehicle:
        vehicle = self.get_vehicle(vehicle_id)
        allowed = {"name", "vehicle_type", "registration_number", "model", "price_per_day"}
        unknown = set(changes) - allowed
        if unknown:
            raise ValueError(f"Unsupported vehicle fields: {', '.join(sorted(unknown))}.")
        values = {
            "name": vehicle.name,
            "vehicle_type": vehicle.vehicle_type,
            "registration_number": vehicle.registration_number,
            "model": vehicle.model,
            "price_per_day": vehicle.price_per_day,
        }
        values.update({key: value for key, value in changes.items() if value is not None})
        values["name"] = required_text(values["name"], "Vehicle name")
        values["vehicle_type"] = required_text(values["vehicle_type"], "Vehicle type")
        values["registration_number"] = required_text(values["registration_number"], "Registration number").upper()
        values["model"] = required_text(values["model"], "Model")
        values["price_per_day"] = valid_price(str(values["price_per_day"]))
        if any(
            other.vehicle_id != vehicle.vehicle_id
            and other.registration_number.casefold() == values["registration_number"].casefold()
            for other in self._vehicles.values()
        ):
            raise ValueError("A vehicle with this registration number already exists.")
        updated_vehicle = Vehicle(
            vehicle.vehicle_id,
            values["name"],
            values["vehicle_type"],
            values["registration_number"],
            values["model"],
            values["price_per_day"],
            vehicle.is_available,
        )
        updated = dict(self._vehicles)
        updated[vehicle_id.upper()] = updated_vehicle
        self._save(updated)
        return updated_vehicle

    def delete_vehicle(self, vehicle_id: str) -> None:
        vehicle = self.get_vehicle(vehicle_id)
        if not vehicle.is_available:
            raise ValueError("A rented vehicle cannot be deleted.")
        updated = dict(self._vehicles)
        del updated[vehicle.vehicle_id]
        self._save(updated)

    def set_availability(self, vehicle_id: str, is_available: bool) -> Vehicle:
        vehicle = self.get_vehicle(vehicle_id)
        updated_vehicle = Vehicle(
            vehicle.vehicle_id,
            vehicle.name,
            vehicle.vehicle_type,
            vehicle.registration_number,
            vehicle.model,
            vehicle.price_per_day,
            is_available,
        )
        updated = dict(self._vehicles)
        updated[vehicle.vehicle_id] = updated_vehicle
        self._save(updated)
        return updated_vehicle
