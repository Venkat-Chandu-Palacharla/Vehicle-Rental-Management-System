"""Reusable input validation functions."""

import re
from decimal import Decimal, InvalidOperation
from typing import Optional


EMAIL_PATTERN = re.compile(r"^[A-Za-z0-9.!#$%&'*+/=?^_`{|}~-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+$")
MOBILE_PATTERN = re.compile(r"^\+?[1-9]\d{7,14}$")
LICENCE_PATTERN = re.compile(r"^[A-Za-z0-9/-]{6,20}$")
NAME_PATTERN = re.compile(r"^[^\W\d_][\w .'-]*$", re.UNICODE)
ID_PATTERNS = {
    "vehicle": re.compile(r"^V\d{4,}$"),
    "customer": re.compile(r"^C\d{4,}$"),
    "rental": re.compile(r"^R\d{4,}$"),
    "payment": re.compile(r"^P\d{4,}$"),
}


def required_text(value: str, label: str) -> str:
    cleaned = value.strip()
    if not cleaned:
        raise ValueError(f"{label} cannot be empty.")
    return cleaned


def valid_name(value: str) -> str:
    cleaned = required_text(value, "Name")
    if not NAME_PATTERN.fullmatch(cleaned):
        raise ValueError("Name must contain letters and may include spaces, periods, apostrophes, or hyphens.")
    return cleaned


def valid_email(value: str) -> str:
    cleaned = required_text(value, "Email").lower()
    if not EMAIL_PATTERN.fullmatch(cleaned):
        raise ValueError("Enter a valid email address.")
    return cleaned


def valid_mobile(value: str) -> str:
    cleaned = required_text(value, "Mobile number").replace(" ", "")
    if not MOBILE_PATTERN.fullmatch(cleaned):
        raise ValueError("Enter a valid mobile number with 8 to 15 digits (optional leading +).")
    return cleaned


def valid_licence(value: str) -> str:
    cleaned = required_text(value, "Driving licence number").upper()
    if not LICENCE_PATTERN.fullmatch(cleaned):
        raise ValueError("Driving licence must be 6-20 letters, digits, slashes, or hyphens.")
    return cleaned


def valid_identifier(value: str, entity: str) -> str:
    cleaned = required_text(value, f"{entity.title()} ID").upper()
    pattern = ID_PATTERNS[entity]
    if not pattern.fullmatch(cleaned):
        raise ValueError(f"Invalid {entity} ID format.")
    return cleaned


def valid_positive_integer(value: str, label: str = "Value") -> int:
    try:
        number = int(value)
    except (TypeError, ValueError) as error:
        raise ValueError(f"{label} must be a whole number.") from error
    if number <= 0:
        raise ValueError(f"{label} must be greater than zero.")
    return number


def valid_price(value: str, label: str = "Price per day") -> Decimal:
    try:
        amount = Decimal(value)
    except (InvalidOperation, TypeError, ValueError) as error:
        raise ValueError(f"{label} must be a valid amount.") from error
    if not amount.is_finite() or amount <= 0:
        raise ValueError(f"{label} must be greater than zero.")
    try:
        return amount.quantize(Decimal("0.01"))
    except InvalidOperation as error:
        raise ValueError(f"{label} is outside the supported amount range.") from error


def optional_text(value: str, current: str) -> str:
    """Use the current field value when the user submits a blank update."""
    cleaned: Optional[str] = value.strip()
    return cleaned if cleaned else current
