🚗 Vehicle Rental Management System
Python Console-Based Application

A menu-driven Python console application that manages the daily operations of a vehicle rental business, including vehicle inventory, customer registration, rentals, returns, and bill payments. Records are stored locally in JSON files, so no database server is required.
📑 Table of Contents
- Project Description
- Project Objectives
- Key Features
- Technologies Used
- System Architecture
- Project Folder Structure
- Installation and Setup
- How to Run the Project
- Application Screenshots
- Modules Explanation
- JSON Data Storage
- Validation and Exception Handling
- Testing
- Demo Login Credentials
- Future Enhancements
- Limitations
- Author
- License
📌 Project Description
The Vehicle Rental Management System is a menu-driven Python console application designed to simplify vehicle rental operations. It helps an administrator manage vehicle records, customer details, rental bookings, vehicle returns, payments, and rental history.

The application uses Object-Oriented Programming (OOP) to organize the code into models and management modules. It stores information in local JSON files, allowing records to remain available between application runs without requiring a database server.
🎯 Project Objectives
- Replace manual rental record keeping with a simple digital system.
- Prevent an already-rented vehicle from being rented again.
- Calculate rental bills based on the rental duration and daily rate.
- Preserve application data between runs.
- Demonstrate Python concepts such as OOP, file handling, JSON serialization, and input validation.
✨ Key Features
- Customer registration, search, and update.
- Add, view, search, update, and delete vehicles.
- Duplicate vehicle registration number detection.
- Vehicle rental and return with availability tracking.
- Rental bill calculation using rental days × daily rate.
- Payment recording through Cash, UPI, or Card.
- Payment receipts.
- Rental history, unpaid bills, and payment history.
- Admin login for protected management menus.
🛠️ Technologies Used
Technology	Purpose
Python 3.10+	Core programming language
json	JSON data serialization and deserialization
pathlib, tempfile, os	File paths and safe file operations
decimal	Currency calculations
datetime	Rental, due, return, and payment dates
re	Input validation using regular expressions
unittest	Unit testing


The application is a Python console project. It does not use a web framework or a database server.

🏗️ System Architecture
The application follows a modular structure. The main program receives user input and passes operations to the management modules. These modules apply the application rules, use model classes to represent records, call utility functions, and store information in JSON files.
```mermaid
flowchart TD
    A[User] --> B[main.py<br/>Console Menus]
    B --> C[Management Layer]
    C --> D[Models Layer]
    C --> E[Utility Layer]
    E --> F[JsonFileStore]
    F --> G[(JSON Data Files)]
    H[Unittest Module] -. Tests .-> C
    H -. Tests .-> F

    subgraph Management
        C1[Vehicle Management]
        C2[Customer Management]
        C3[Rental Management]
        C4[Payment Management]
    end

    subgraph Models
        D1[Vehicle]
        D2[Customer]
        D3[Rental]
        D4[Payment]
    end

    subgraph Utilities
        E1[Validation]
        E2[ID Generator]
        E3[File Handler]
    end

    subgraph Storage
        G1[vehicles.json]
        G2[customers.json]
        G3[rentals.json]
        G4[payments.json]
    end

    C --> C1
    C --> C2
    C --> C3
    C --> C4
    D --> D1
    D --> D2
    D --> D3
    D --> D4
    E --> E1
    E --> E2
    E --> E3
    G --> G1
    G --> G2
    G --> G3
    G --> G4
```
📂 Project Folder Structure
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
⚙️ Installation & Setup
Prerequisites
- Python 3.10 or later.
- Git (to clone the repository).
Clone the repository
git clone https://github.com/Venkat-Chandu-Palacharla/Vehicle-Rental-Management-System.git
cd Vehicle-Rental-Management-System
No third-party Python packages are required if the project uses only the Python standard library.
▶️ How to Run the Project
From the project root directory, run:
python main.py
On some macOS or Linux systems, use:
python3 main.py
Typical workflow:

Admin login → Add vehicle → Register customer → Rent vehicle → Record payment → Return vehicle.
📸 Application Screenshots
Add screenshots of the application running in your terminal. Store the image files in a folder named screenshots in the project root.

Suggested folder layout:
screenshots/
├── main-menu.png
├── vehicle-management.png
├── customer-registration.png
├── rental-booking.png
├── payment-receipt.png
├── vehicle-return.png
└── unit-test-results.png
Replace or keep the image references below to match the screenshot files you actually add.
Main Menu and Admin Login

Vehicle Management

Customer Registration

Rental Booking

Payment Receipt

Vehicle Return

Unit Test Results

The screenshot links will display images after the corresponding files are added to the screenshots/ folder and pushed to GitHub. Use sample data only; do not include real customer personal information.

📦 Modules Explanation
Module	Responsibility
main.py	Application entry point, menus, and user interaction
models/vehicle.py	Vehicle details and availability
models/customer.py	Customer contact and licence details
models/rental.py	Rental dates, amount, and status
models/payment.py	Payment details and supported payment methods
management/vehicle_management.py	Vehicle management operations
management/customer_management.py	Customer registration and updates
management/rental_management.py	Rental bookings, returns, and history
management/payment_management.py	Bill payments and payment records
utils/validation.py	Reusable input validation functions
utils/file_handler.py	JSON data loading and saving
utils/identifiers.py	Sequential ID generation


💾 JSON Data Storage
The application stores records in four JSON files.
File	Contents	Example ID
vehicles.json	Vehicle records	V0001
customers.json	Customer records	C0001
rentals.json	Rental records	R0001
payments.json	Payment records	P0001


Example Vehicle Record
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
The file handler writes data to a temporary file before replacing the target file. This helps reduce the risk of leaving a partially written JSON file if a write operation fails. Missing data files can be created by the application.
🛡️ Validation & Exception Handling
The application validates user input before processing operations.
Input	Validation rule
Customer name	Must start with a letter
Email	Must follow the accepted email format
Mobile number	8–15 digits, optional +, and cannot start with 0
Driving licence	6–20 letters, digits, /, or -
Price	Must be greater than zero
Rental days	Must be a positive whole number
Payment	Must match the bill total and is accepted once per rental


Additional error-handling behavior:
- Invalid input raises ValueError and is displayed as a readable message.
- File-related problems use the custom StorageError.
- Corrupt JSON is reported rather than silently overwritten.
- Pressing Ctrl+C at a menu exits without displaying a traceback.
- At startup, vehicle availability is reconciled with active rentals.
🧪 Testing
The project uses Python's built-in unittest framework.

Run the tests from the project root directory:
python -m unittest discover -s tests -v
The test suite is intended to cover areas such as:
- Customer registration and validation.
- Vehicle management.
- Rental booking and return operations.
- Payment processing.
- Data persistence.
- Handling corrupt JSON data.
If reporting a test count or successful test result, update this section to match the latest output from your own test run.
🔐 Demo Login Credentials
If the default demonstration credentials are enabled in your copy of the project:
Username	Password
admin	admin123


⚠️ These credentials are for demonstration only. Do not use default credentials in a real deployment.

The application can also be configured using the following environment variables, if supported by the project:
- VEHICLE_RENTAL_ADMIN_USER
- VEHICLE_RENTAL_ADMIN_PASSWORD
🚀 Future Enhancements
Possible future improvements include:
- Add a graphical user interface.
- Add database storage, such as SQLite.
- Introduce late-return charges.
- Store passwords securely using password hashing.
- Add user roles and a logout option.
- Support advance vehicle booking.
- Generate PDF invoices and revenue reports.
⚠️ Limitations
- The application is console-based.
- Data is stored locally in JSON files.
- It is designed for single-user operation and does not provide protection for simultaneous access.
- Late-return charges are not implemented.
- A vehicle can be returned before payment.
- Deleting a vehicle with past rentals can affect the display of those rental details.
- The latest vehicle ID may be reused after deletion, depending on the ID-generation logic.
- Rental details may show the current daily rate rather than the rate originally charged.
- Customers cannot be deleted.
- A logout option is not available.
👨‍💻 Author
Venkat Chandu Palacharla
- GitHub: @Venkat-Chandu-Palacharla
- Repository: Vehicle Rental Management System
📄 License
No license has been specified for this project. Unless a license is added to the repository, reuse and redistribution permissions are not explicitly granted.
