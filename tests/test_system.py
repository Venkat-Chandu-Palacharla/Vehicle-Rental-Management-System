"""Service-level tests for valid, invalid, boundary, and persistent workflows."""

import json
import tempfile
import unittest
from decimal import Decimal
from pathlib import Path

from main import build_application
from utils.file_handler import JsonFileStore, StorageError


class VehicleRentalSystemTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)
        self.data_dir = Path(self.temp_dir.name)
        self.vehicles, self.customers, self.rentals, self.payments = build_application(self.data_dir)

    def make_customer(self):
        return self.customers.register_customer(
            "Ravi Kumar", "ravi@example.com", "+919876543210", "DL-1234567890"
        )

    def make_vehicle(self, registration="KA01AB1234", rate="1250.00"):
        return self.vehicles.add_vehicle("City Car", "Car", registration, "2024", Decimal(rate))

    def test_customer_and_vehicle_registration_and_duplicate_registration(self):
        customer = self.make_customer()
        self.assertEqual(customer.customer_id, "C0001")
        self.assertEqual(self.make_vehicle().vehicle_id, "V0001")
        with self.assertRaisesRegex(ValueError, "already exists"):
            self.make_vehicle(registration="ka01ab1234")

    def test_customer_input_validation(self):
        with self.assertRaisesRegex(ValueError, "valid email"):
            self.customers.register_customer("Ravi", "not-an-email", "9876543210", "DL123456")
        with self.assertRaisesRegex(ValueError, "valid mobile"):
            self.customers.register_customer("Ravi", "ravi@example.com", "12", "DL123456")
        with self.assertRaisesRegex(ValueError, "licence"):
            self.customers.register_customer("Ravi", "ravi@example.com", "9876543210", "bad")

    def test_rent_return_payment_and_history(self):
        customer = self.make_customer()
        vehicle = self.make_vehicle()
        rental = self.rentals.rent_vehicle(customer.customer_id, vehicle.vehicle_id, 3)
        self.assertEqual(rental.total_amount, Decimal("3750.00"))
        self.assertFalse(self.vehicles.get_vehicle(vehicle.vehicle_id).is_available)
        with self.assertRaisesRegex(ValueError, "not available"):
            self.rentals.rent_vehicle(customer.customer_id, vehicle.vehicle_id, 1)

        with self.assertRaisesRegex(ValueError, "must equal"):
            self.payments.collect_payment(rental.rental_id, Decimal("1"), "Cash")
        payment = self.payments.collect_payment(rental.rental_id, rental.total_amount, "UPI")
        self.assertEqual(payment.amount, Decimal("3750.00"))
        with self.assertRaisesRegex(ValueError, "already been paid"):
            self.payments.collect_payment(rental.rental_id, rental.total_amount, "Card")

        returned = self.rentals.return_vehicle(rental.rental_id)
        self.assertEqual(returned.status, "Returned")
        self.assertIsNotNone(returned.return_date)
        self.assertTrue(self.vehicles.get_vehicle(vehicle.vehicle_id).is_available)
        with self.assertRaisesRegex(ValueError, "Only a currently rented"):
            self.rentals.return_vehicle(rental.rental_id)
        self.assertEqual(len(self.rentals.customer_history(customer.customer_id)), 1)

    def test_missing_ids_and_nonpositive_duration_or_price(self):
        customer = self.make_customer()
        vehicle = self.make_vehicle()
        with self.assertRaisesRegex(ValueError, "not found"):
            self.rentals.rent_vehicle("C9999", vehicle.vehicle_id, 1)
        with self.assertRaisesRegex(ValueError, "not found"):
            self.rentals.rent_vehicle(customer.customer_id, "V9999", 1)
        for days in (0, -1):
            with self.assertRaisesRegex(ValueError, "greater than zero"):
                self.rentals.rent_vehicle(customer.customer_id, vehicle.vehicle_id, days)
        with self.assertRaisesRegex(ValueError, "greater than zero"):
            self.make_vehicle(registration="KA01AB9999", rate="0")

    def test_empty_files_and_restart_persistence(self):
        for filename in ("vehicles.json", "customers.json", "rentals.json", "payments.json"):
            (self.data_dir / filename).write_text("", encoding="utf-8")
        vehicles, customers, rentals, payments = build_application(self.data_dir)
        self.assertEqual(vehicles.list_vehicles(), [])
        customer = customers.register_customer("Asha Rao", "asha@example.com", "9876543210", "KA12345678")
        vehicle = vehicles.add_vehicle("Hatchback", "Car", "KA02CD1234", "2023", Decimal("900"))
        rental = rentals.rent_vehicle(customer.customer_id, vehicle.vehicle_id, 2)
        payments.collect_payment(rental.rental_id, rental.total_amount, "Cash")

        restarted = build_application(self.data_dir)
        self.assertEqual(len(restarted[0].list_vehicles()), 1)
        self.assertFalse(restarted[0].get_vehicle(vehicle.vehicle_id).is_available)
        self.assertEqual(len(restarted[1].list_customers()), 1)
        self.assertEqual(restarted[2].get_rental(rental.rental_id).total_amount, Decimal("1800.00"))
        self.assertEqual(len(restarted[3].list_payments()), 1)

    def test_no_available_vehicle_boundary(self):
        customer = self.make_customer()
        vehicle = self.make_vehicle()
        self.rentals.rent_vehicle(customer.customer_id, vehicle.vehicle_id, 1)
        self.assertEqual(self.vehicles.list_vehicles(available_only=True), [])
        self.assertEqual(self.rentals.unpaid_rentals(self.payments)[0].rental_id, "R0001")

    def test_startup_reconciles_vehicle_state_with_rentals(self):
        customer = self.make_customer()
        vehicle = self.make_vehicle()
        rental = self.rentals.rent_vehicle(customer.customer_id, vehicle.vehicle_id, 1)
        self.vehicles.set_availability(vehicle.vehicle_id, True)

        restarted = build_application(self.data_dir)
        self.assertFalse(restarted[0].get_vehicle(vehicle.vehicle_id).is_available)
        restarted[2].return_vehicle(rental.rental_id)
        restarted[0].set_availability(vehicle.vehicle_id, False)

        restarted_again = build_application(self.data_dir)
        self.assertTrue(restarted_again[0].get_vehicle(vehicle.vehicle_id).is_available)

    def test_corrupt_json_is_reported_not_overwritten(self):
        path = self.data_dir / "broken.json"
        path.write_text("{bad json", encoding="utf-8")
        with self.assertRaises(StorageError):
            JsonFileStore(path).load()
        self.assertEqual(path.read_text(encoding="utf-8"), "{bad json")

    def test_vehicle_ids_are_unique_for_registered_records(self):
        first = self.make_vehicle()
        second = self.make_vehicle(registration="KA02AB1234")
        self.assertNotEqual(first.vehicle_id, second.vehicle_id)
        self.assertEqual(len({v.vehicle_id for v in self.vehicles.list_vehicles()}), 2)

    def test_vehicle_update_and_delete(self):
        vehicle = self.make_vehicle()
        updated = self.vehicles.update_vehicle(vehicle.vehicle_id, model="2025", price_per_day="1500")
        self.assertEqual(updated.model, "2025")
        self.assertEqual(updated.price_per_day, Decimal("1500.00"))
        self.vehicles.delete_vehicle(vehicle.vehicle_id)
        self.assertEqual(self.vehicles.list_vehicles(), [])

    def test_extreme_payment_amount_is_validation_error(self):
        with self.assertRaisesRegex(ValueError, "supported amount range"):
            self.make_vehicle(rate="1e99999")


if __name__ == "__main__":
    unittest.main()
