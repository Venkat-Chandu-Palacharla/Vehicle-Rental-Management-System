"""Entry point and text user interface for the vehicle rental system."""

import os
from decimal import Decimal
from pathlib import Path

from management.customer_management import CustomerManagement
from management.payment_management import PaymentManagement
from management.rental_management import RentalManagement
from management.vehicle_management import VehicleManagement
from utils.file_handler import JsonFileStore, StorageError
from utils.validation import valid_identifier, valid_positive_integer, valid_price


DATA_DIR = Path(__file__).resolve().parent / "data"
ADMIN_USERNAME = os.environ.get("VEHICLE_RENTAL_ADMIN_USER", "admin")
ADMIN_PASSWORD = os.environ.get("VEHICLE_RENTAL_ADMIN_PASSWORD", "admin123")


def build_application(data_dir: Path = DATA_DIR):
    """Build managers from the configured JSON data directory."""
    vehicles = VehicleManagement(JsonFileStore(data_dir / "vehicles.json"))
    customers = CustomerManagement(JsonFileStore(data_dir / "customers.json"))
    rentals = RentalManagement(JsonFileStore(data_dir / "rentals.json"), vehicles, customers)
    payments = PaymentManagement(JsonFileStore(data_dir / "payments.json"), rentals, customers)
    return vehicles, customers, rentals, payments


def prompt(label: str) -> str:
    return input(label).strip()


def prompt_validated(label: str, validator, *args):
    while True:
        try:
            return validator(prompt(label), *args)
        except ValueError as error:
            print(f"Invalid input: {error}")


def money(amount: Decimal) -> str:
    return f"{amount:.2f}"


def show_vehicles(vehicles, available_only: bool = False) -> None:
    records = vehicles.list_vehicles(available_only)
    if not records:
        print("No available vehicles." if available_only else "No vehicles have been registered.")
        return
    print("\nID     Name                 Type       Registration  Model       Per day   Status")
    print("-" * 84)
    for vehicle in records:
        status = "Available" if vehicle.is_available else "Rented"
        print(
            f"{vehicle.vehicle_id:<6}  {vehicle.name[:20]:<20} "
            f"{vehicle.vehicle_type[:10]:<10} {vehicle.registration_number:<13} "
            f"{vehicle.model[:10]:<10} {money(vehicle.price_per_day):>8}  {status}"
        )


def show_customers(customers) -> None:
    records = customers.list_customers()
    if not records:
        print("No customers have been registered.")
        return
    for customer in records:
        print(
            f"{customer.customer_id} | {customer.full_name} | {customer.email} | "
            f"{customer.mobile_number} | Licence: {customer.driving_licence_number}"
        )


def show_rental(rental, vehicles, customers, payments=None) -> None:
    vehicle = vehicles.get_vehicle(rental.vehicle_id)
    customer = customers.get_customer(rental.customer_id)
    print(f"\nRental: {rental.rental_id} ({rental.status})")
    print(f"Customer: {customer.full_name} ({customer.customer_id})")
    print(f"Vehicle: {vehicle.name} - {vehicle.registration_number} ({vehicle.vehicle_id})")
    print(f"Rented: {rental.rental_date} | Due: {rental.due_date} | Returned: {rental.return_date or 'Not returned'}")
    print(f"{rental.number_of_days} day(s) x {money(vehicle.price_per_day)} = {money(rental.total_amount)}")
    if payments is not None:
        payment = payments.rental_payment(rental.rental_id)
        print("Payment: " + (f"{payment.payment_id} - {payment.method}" if payment else "Unpaid"))


def register_customer(customers) -> None:
    print("\nCustomer registration")
    try:
        customer = customers.register_customer(
            prompt("Full name: "),
            prompt("Email: "),
            prompt("Mobile number (include country code if needed): "),
            prompt("Driving licence number: "),
        )
        print(f"Customer registered successfully. Your customer ID is {customer.customer_id}.")
    except ValueError as error:
        print(f"Could not register customer: {error}")
    except StorageError as error:
        print(f"Could not save customer: {error}")


def vehicle_menu(vehicles) -> None:
    while True:
        print("\nVehicle Management\n1. Add vehicle\n2. View all vehicles\n3. Search vehicle\n4. Update vehicle\n5. Delete vehicle\n0. Back")
        choice = prompt("Choose an option: ")
        try:
            if choice == "1":
                vehicle = vehicles.add_vehicle(
                    prompt("Vehicle name: "),
                    prompt("Vehicle type: "),
                    prompt("Registration number: "),
                    prompt("Model: "),
                    valid_price(prompt("Rental price per day: ")),
                )
                print(f"Vehicle added with ID {vehicle.vehicle_id}.")
            elif choice == "2":
                show_vehicles(vehicles)
            elif choice == "3":
                vehicle_id = prompt_validated("Vehicle ID: ", valid_identifier, "vehicle")
                vehicle = vehicles.get_vehicle(vehicle_id)
                print(f"{vehicle.vehicle_id}: {vehicle.name}, {vehicle.registration_number}, {money(vehicle.price_per_day)} per day")
            elif choice == "4":
                vehicle_id = prompt_validated("Vehicle ID to update: ", valid_identifier, "vehicle")
                print("Leave a field blank to keep its current value.")
                changes = {
                    "name": prompt("Name: ") or None,
                    "vehicle_type": prompt("Type: ") or None,
                    "registration_number": prompt("Registration number: ") or None,
                    "model": prompt("Model: ") or None,
                }
                price = prompt("Price per day: ")
                changes["price_per_day"] = valid_price(price) if price else None
                vehicle = vehicles.update_vehicle(vehicle_id, **changes)
                print(f"Vehicle {vehicle.vehicle_id} updated.")
            elif choice == "5":
                vehicle_id = prompt_validated("Vehicle ID to delete: ", valid_identifier, "vehicle")
                vehicles.delete_vehicle(vehicle_id)
                print("Vehicle deleted.")
            elif choice == "0":
                return
            else:
                print("Invalid menu choice. Choose one of the listed options.")
        except (ValueError, StorageError) as error:
            print(f"Could not complete vehicle operation: {error}")


def customer_menu(customers) -> None:
    while True:
        print("\nCustomer Management\n1. Display customers\n2. Search customer\n3. Update customer\n0. Back")
        choice = prompt("Choose an option: ")
        try:
            if choice == "1":
                show_customers(customers)
            elif choice == "2":
                customer_id = prompt_validated("Customer ID: ", valid_identifier, "customer")
                customer = customers.get_customer(customer_id)
                print(f"{customer.customer_id}: {customer.full_name}, {customer.email}, {customer.mobile_number}, Licence {customer.driving_licence_number}")
            elif choice == "3":
                customer_id = prompt_validated("Customer ID to update: ", valid_identifier, "customer")
                print("Leave a field blank to keep its current value.")
                customer = customers.update_customer(
                    customer_id,
                    full_name=prompt("Full name: ") or None,
                    email=prompt("Email: ") or None,
                    mobile_number=prompt("Mobile number: ") or None,
                    driving_licence_number=prompt("Driving licence: ") or None,
                )
                print(f"Customer {customer.customer_id} updated.")
            elif choice == "0":
                return
            else:
                print("Invalid menu choice. Choose one of the listed options.")
        except (ValueError, StorageError) as error:
            print(f"Could not complete customer operation: {error}")


def payment_menu(payments, rentals, vehicles, customers) -> None:
    while True:
        print("\nPayment Management\n1. View unpaid bills\n2. Pay a bill\n3. View payment history\n4. View receipt\n0. Back")
        choice = prompt("Choose an option: ")
        try:
            if choice == "1":
                unpaid = rentals.unpaid_rentals(payments)
                if not unpaid:
                    print("There are no unpaid bills.")
                for rental in unpaid:
                    show_rental(rental, vehicles, customers)
            elif choice == "2":
                rental_id = prompt_validated("Rental ID: ", valid_identifier, "rental")
                rental = rentals.get_rental(rental_id)
                print(f"Bill total: {money(rental.total_amount)}")
                amount = valid_price(prompt("Payment amount: "), "Payment amount")
                method_choice = prompt("Payment method (1. Cash, 2. UPI, 3. Card): ")
                methods = {"1": "Cash", "2": "UPI", "3": "Card"}
                if method_choice not in methods:
                    raise ValueError("Choose Cash, UPI, or Card.")
                payment = payments.collect_payment(rental_id, amount, methods[method_choice])
                print_receipt(payment, rental)
            elif choice == "3":
                history = payments.list_payments()
                if not history:
                    print("No payments have been recorded.")
                for payment in history:
                    print(f"{payment.payment_id} | {payment.rental_id} | {money(payment.amount)} | {payment.method} | {payment.payment_date}")
            elif choice == "4":
                payment_id = prompt_validated("Payment ID: ", valid_identifier, "payment")
                payment = payments.get_payment(payment_id)
                print_receipt(payment, rentals.get_rental(payment.rental_id))
            elif choice == "0":
                return
            else:
                print("Invalid menu choice. Choose one of the listed options.")
        except (ValueError, StorageError) as error:
            print(f"Could not complete payment operation: {error}")


def print_receipt(payment, rental) -> None:
    print("\n========== PAYMENT RECEIPT ==========")
    print(f"Payment ID: {payment.payment_id}")
    print(f"Rental ID:  {payment.rental_id}")
    print(f"Customer:   {payment.customer_id}")
    print(f"Amount:     {money(payment.amount)}")
    print(f"Method:     {payment.method}")
    print(f"Paid at:    {payment.payment_date}")
    print(f"Bill days:  {rental.number_of_days}")
    print("=====================================")


def main() -> None:
    try:
        vehicles, customers, rentals, payments = build_application()
    except (StorageError, ValueError, KeyError, TypeError) as error:
        print(f"Application could not start because its data is invalid: {error}")
        return

    admin_logged_in = False
    print("Welcome to the Vehicle Rental Management System")
    while True:
        print(
            "\n1. Admin Login\n2. Register Customer\n3. View Available Vehicles\n"
            "4. Vehicle Management\n5. Customer Management\n6. Rent a Vehicle\n"
            "7. Return a Vehicle\n8. View Rental Details\n9. View Rental History\n"
            "10. Payment Management\n11. Exit"
        )
        choice = prompt("Enter your choice: ")
        try:
            if choice == "1":
                username, password = prompt("Admin username: "), prompt("Admin password: ")
                admin_logged_in = username == ADMIN_USERNAME and password == ADMIN_PASSWORD
                print("Admin login successful." if admin_logged_in else "Invalid admin credentials.")
            elif choice == "2":
                register_customer(customers)
            elif choice == "3":
                show_vehicles(vehicles, available_only=True)
            elif choice == "4":
                if admin_logged_in:
                    vehicle_menu(vehicles)
                else:
                    print("Please log in as admin first.")
            elif choice == "5":
                if admin_logged_in:
                    customer_menu(customers)
                else:
                    print("Please log in as admin first.")
            elif choice == "6":
                available = vehicles.list_vehicles(available_only=True)
                if not available:
                    print("No vehicles are currently available.")
                    continue
                show_vehicles(vehicles, available_only=True)
                customer_id = prompt_validated("Customer ID: ", valid_identifier, "customer")
                vehicle_id = prompt_validated("Vehicle ID: ", valid_identifier, "vehicle")
                days = valid_positive_integer(prompt("Rental duration in days: "), "Rental duration")
                rental = rentals.rent_vehicle(customer_id, vehicle_id, days)
                print(f"Rental created: {rental.rental_id}. Total due: {money(rental.total_amount)}")
                print("Pay this bill through Payment Management.")
            elif choice == "7":
                rental_id = prompt_validated("Rental ID to return: ", valid_identifier, "rental")
                rental = rentals.return_vehicle(rental_id)
                print(f"Rental {rental.rental_id} returned on {rental.return_date}. Vehicle is available again.")
            elif choice == "8":
                rental_id = prompt_validated("Rental ID: ", valid_identifier, "rental")
                show_rental(rentals.get_rental(rental_id), vehicles, customers, payments)
            elif choice == "9":
                customer_id = prompt_validated("Customer ID: ", valid_identifier, "customer")
                history = rentals.customer_history(customer_id)
                if not history:
                    print("No rental history for this customer.")
                for rental in history:
                    show_rental(rental, vehicles, customers, payments)
            elif choice == "10":
                if admin_logged_in:
                    payment_menu(payments, rentals, vehicles, customers)
                else:
                    print("Please log in as admin first.")
            elif choice == "11":
                print("Thank you for using the Vehicle Rental Management System.")
                break
            else:
                print("Invalid menu choice. Enter a number from 1 to 11.")
        except (ValueError, StorageError) as error:
            print(f"Could not complete the request: {error}")
        except (EOFError, KeyboardInterrupt):
            print("\nInput ended. Exiting safely.")
            break


if __name__ == "__main__":
    main()
