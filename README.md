# 🚗 Vehicle Rental Management System

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Interface](https://img.shields.io/badge/Interface-Console-lightgrey)
![Storage](https://img.shields.io/badge/Storage-JSON-orange)
![Dependencies](https://img.shields.io/badge/Dependencies-None-brightgreen)

<a id="description"></a>

## 📌 Project Description

A menu-driven Python console application that manages the daily work of a vehicle rental business: vehicle inventory, customer registration, rentals, returns and bill payments. Records are stored locally in JSON files, so no database server is needed.

## 📑 Table of Contents

- [Project Description](#description)
- [Project Objectives](#objectives)
- [Key Features](#features)
- [Technologies Used](#technologies)
- [System Architecture](#architecture)
- [Project Folder Structure](#structure)
- [Installation & Setup](#installation)
- [How to Run the Project](#run)
- [Application Screenshots](#screenshots)
- [Modules Explanation](#modules)
- [JSON Data Storage](#storage)
- [Validation & Exception Handling](#validation)
- [Testing](#testing)
- [Demo Login Credentials](#login)
- [Future Enhancements](#future)
- [Limitations](#limitations)
- [Author](#author)
- [License](#license)

<a id="objectives"></a>

## 🎯 Project Objectives

- Replace manual rental record keeping with a simple digital system.
- Prevent a rented vehicle from being rented again.
- Calculate rental bills accurately.
- Keep data between application runs.
- Demonstrate object-oriented programming, file handling and validation in Python.

<a id="features"></a>

## ✨ Key Features

- Customer registration, search and update
- Vehicle add, view, search, update and delete
- Duplicate registration number detection
- Vehicle rental and return with availability tracking
- Bill calculation (`days × daily rate`)
- Payment by Cash, UPI or Card, with receipts
- Rental history, unpaid bills and payment history
- Admin login for management menus

<a id="technologies"></a>

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python 3.10+ | Programming language |
| `json`, `pathlib`, `tempfile`, `os` | Data storage and safe file writing |
| `decimal` | Currency calculations |
| `datetime` | Rental, due, return and payment dates |
| `re` | Input validation |
| `unittest` | Testing |

<a id="architecture"></a>

## 🏗️ System Architecture

```mermaid
flowchart TD
    User([User]) <--> Main["main.py<br/>menus, input and output"]
    Main --> Mgmt
    subgraph Mgmt["management/"]
        VM[VehicleManagement]
        CM[CustomerManagement]
        RM[RentalManagement]
        PM[PaymentManagement]
    end
    RM --> VM
    RM --> CM
    PM --> RM
    PM --> CM
    Mgmt --> Models["models/<br/>Vehicle, Customer, Rental, Payment"]
    Main -->|validates input| Utils
    Mgmt -->|validation and IDs| Utils["utils/<br/>validation.py, identifiers.py"]
    Mgmt -->|load and save| Store["utils/file_handler.py<br/>JsonFileStore"]
    Store <--> Data[("data/<br/>vehicles, customers,<br/>rentals, payments .json")]
```

`main.py` passes each request to a management class. The management classes apply the business rules, use model objects to represent records, and save changes through `JsonFileStore`.

<a id="structure"></a>

## 📂 Project Folder Structure

```text
Vehicle-Rental-Management-System/
├── main.py
├── README.md
├── models/
│   ├── __init__.py
│   ├── vehicle.py
│   ├── customer.py
│   ├── rental.py
│   └── payment.py
├── management/
│   ├── __init__.py
│   ├── vehicle_management.py
│   ├── customer_management.py
│   ├── rental_management.py
│   └── payment_management.py
├── utils/
│   ├── __init__.py
│   ├── validation.py
│   ├── file_handler.py
│   └── identifiers.py
├── data/
│   ├── vehicles.json
│   ├── customers.json
│   ├── rentals.json
│   └── payments.json
└── tests/
    ├── __init__.py
    └── test_system.py
```

<a id="installation"></a>

## ⚙️ Installation & Setup

1. Install [Python 3.10 or later](https://www.python.org/downloads/).
2. Clone the repository and open the project folder:

   ```bash
   git clone https://github.com/Venkat-Chandu-Palacharla/Vehicle-Rental-Management-System.git
   cd Vehicle-Rental-Management-System
   ```

No packages need to be installed.

<a id="run"></a>

## ▶️ How to Run the Project

```bash
python main.py
```

On macOS or Linux, you may need `python3`.

**Typical workflow:** Admin login → add vehicle → register customer → rent vehicle → collect payment → return vehicle.

<a id="screenshots"></a>

## 📸 Application Screenshots

Images of the application's terminal output, using sample data.

### Main menu and admin login

![Main menu and admin login](screenshots/01-main-menu-login.png)

### Add a vehicle

![Add a vehicle](screenshots/02-add-vehicle.png)

### Register a customer

![Register a customer](screenshots/03-register-customer.png)

### Rent a vehicle

![Rent a vehicle](screenshots/04-rent-vehicle.png)

### Payment receipt

![Payment receipt](screenshots/05-payment-receipt.png)

### Return a vehicle

![Return a vehicle](screenshots/06-return-vehicle.png)

### Unit test results

![Unit test results](screenshots/07-unit-tests.png)

<a id="modules"></a>

## 📦 Modules Explanation

| Module | Responsibility |
|--------|----------------|
| `main.py` | Entry point, menus and user input |
| `models/vehicle.py` | Vehicle details and availability |
| `models/customer.py` | Customer contact and licence details |
| `models/rental.py` | Rental dates, amount and status |
| `models/payment.py` | Payment details and allowed methods |
| `management/vehicle_management.py` | Vehicle operations |
| `management/customer_management.py` | Customer registration and updates |
| `management/rental_management.py` | Renting, returning and history |
| `management/payment_management.py` | Bill payment and payment records |
| `utils/validation.py` | Reusable input validators |
| `utils/file_handler.py` | Safe JSON loading and saving |
| `utils/identifiers.py` | Sequential ID generation |

<a id="storage"></a>

## 💾 JSON Data Storage

| File | Contents | ID format |
|------|----------|-----------|
| `vehicles.json` | Vehicle records | `V0001` |
| `customers.json` | Customer records | `C0001` |
| `rentals.json` | Rental records | `R0001` |
| `payments.json` | Payment records | `P0001` |

Example vehicle record:

```json
[
  {
    "vehicle_id": "V0001",
    "name": "City Car",
    "vehicle_type": "Car",
    "registration_number": "KA01AB1234",
    "model": "2024",
    "price_per_day": "1250.00",
    "is_available": true
  }
]
```

Each file is written to a temporary file first and then replaced atomically. Missing files are created automatically.

<a id="validation"></a>

## 🛡️ Validation & Exception Handling

| Input | Rule |
|-------|------|
| Customer name | Starts with a letter |
| Email | Valid email format |
| Mobile number | 8 to 15 digits, optional `+`, cannot start with 0 |
| Driving licence | 6 to 20 letters, digits, `/` or `-` |
| Price | Greater than zero |
| Rental days | Positive whole number |
| Payment | Must equal the bill total, once per rental |

- Invalid input raises `ValueError`, shown as a readable message.
- File problems raise the custom `StorageError`.
- Corrupt JSON is reported and not overwritten.
- `Ctrl+C` at a menu exits without a traceback.
- At startup, vehicle availability is corrected to match active rentals.

<a id="testing"></a>

## 🧪 Testing

```bash
python -m unittest discover -v
```

All 11 tests pass on Python 3.12. They cover registration, validation, renting, returning, payments, persistence and corrupt data. Temporary folders are used, so project data is not changed.

<a id="login"></a>

## 🔐 Demo Login Credentials

| Username | Password |
|----------|----------|
| `admin` | `admin123` |

Admin login is required for Vehicle Management, Customer Management and Payment Management. Override the defaults with the `VEHICLE_RENTAL_ADMIN_USER` and `VEHICLE_RENTAL_ADMIN_PASSWORD` environment variables.

> ⚠️ These credentials are for demonstration only.

<a id="future"></a>

## 🚀 Future Enhancements

- Graphical or web interface
- Database storage such as SQLite
- Late-return fees
- Hashed passwords, user roles and logout
- Advance booking
- PDF invoices and revenue reports

<a id="limitations"></a>

## ⚠️ Limitations

- Single-user application with no protection for simultaneous access
- No late-return fees
- A vehicle can be returned before payment
- Deleting a vehicle with past rentals stops those rental details from displaying
- Deleting the latest vehicle allows its ID to be reused
- Rental details show the current daily rate, which may not match an older bill
- Customers cannot be deleted
- No logout option

<a id="author"></a>

## 👨‍💻 Author

**Venkat Chandu Palacharla**  
GitHub: [@Venkat-Chandu-Palacharla](https://github.com/Venkat-Chandu-Palacharla)  
Repository: [Vehicle-Rental-Management-System](https://github.com/Venkat-Chandu-Palacharla/Vehicle-Rental-Management-System)

<a id="license"></a>

## 📄 License

No license has been specified for this project.
