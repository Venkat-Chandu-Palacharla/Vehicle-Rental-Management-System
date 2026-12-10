"""Customer record."""


class Customer:
    """A registered customer with private contact and licence details."""

    def __init__(
        self,
        customer_id: str,
        full_name: str,
        email: str,
        mobile_number: str,
        driving_licence_number: str,
    ) -> None:
        self._customer_id = customer_id
        self._full_name = full_name
        self._email = email
        self._mobile_number = mobile_number
        self._driving_licence_number = driving_licence_number

    @property
    def customer_id(self) -> str:
        return self._customer_id

    @property
    def full_name(self) -> str:
        return self._full_name

    @full_name.setter
    def full_name(self, value: str) -> None:
        self._full_name = value

    @property
    def email(self) -> str:
        return self._email

    @email.setter
    def email(self, value: str) -> None:
        self._email = value

    @property
    def mobile_number(self) -> str:
        return self._mobile_number

    @mobile_number.setter
    def mobile_number(self, value: str) -> None:
        self._mobile_number = value

    @property
    def driving_licence_number(self) -> str:
        return self._driving_licence_number

    @driving_licence_number.setter
    def driving_licence_number(self, value: str) -> None:
        self._driving_licence_number = value

    def to_dict(self) -> dict:
        return {
            "customer_id": self.customer_id,
            "full_name": self.full_name,
            "email": self.email,
            "mobile_number": self.mobile_number,
            "driving_licence_number": self.driving_licence_number,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Customer":
        return cls(
            customer_id=data["customer_id"],
            full_name=data["full_name"],
            email=data["email"],
            mobile_number=data["mobile_number"],
            driving_licence_number=data["driving_licence_number"],
        )
