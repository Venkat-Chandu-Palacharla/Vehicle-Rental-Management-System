"""Vehicle record and its basic availability behavior."""

from decimal import Decimal


class Vehicle:
    """A rentable vehicle; fields are private and exposed through properties."""

    def __init__(
        self,
        vehicle_id: str,
        name: str,
        vehicle_type: str,
        registration_number: str,
        model: str,
        price_per_day: Decimal,
        is_available: bool = True,
    ) -> None:
        self._vehicle_id = vehicle_id
        self._name = name
        self._vehicle_type = vehicle_type
        self._registration_number = registration_number
        self._model = model
        self._price_per_day = Decimal(str(price_per_day))
        self._is_available = bool(is_available)

    @property
    def vehicle_id(self) -> str:
        return self._vehicle_id

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        self._name = value

    @property
    def vehicle_type(self) -> str:
        return self._vehicle_type

    @vehicle_type.setter
    def vehicle_type(self, value: str) -> None:
        self._vehicle_type = value

    @property
    def registration_number(self) -> str:
        return self._registration_number

    @registration_number.setter
    def registration_number(self, value: str) -> None:
        self._registration_number = value

    @property
    def model(self) -> str:
        return self._model

    @model.setter
    def model(self, value: str) -> None:
        self._model = value

    @property
    def price_per_day(self) -> Decimal:
        return self._price_per_day

    @price_per_day.setter
    def price_per_day(self, value: Decimal) -> None:
        self._price_per_day = Decimal(str(value))

    @property
    def is_available(self) -> bool:
        return self._is_available

    def mark_rented(self) -> None:
        if not self._is_available:
            raise ValueError("This vehicle is already rented.")
        self._is_available = False

    def mark_available(self) -> None:
        self._is_available = True

    def to_dict(self) -> dict:
        return {
            "vehicle_id": self.vehicle_id,
            "name": self.name,
            "vehicle_type": self.vehicle_type,
            "registration_number": self.registration_number,
            "model": self.model,
            "price_per_day": str(self.price_per_day),
            "is_available": self.is_available,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Vehicle":
        return cls(
            vehicle_id=data["vehicle_id"],
            name=data["name"],
            vehicle_type=data["vehicle_type"],
            registration_number=data["registration_number"],
            model=data["model"],
            price_per_day=Decimal(str(data["price_per_day"])),
            is_available=data["is_available"],
        )
