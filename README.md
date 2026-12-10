Vehicle Rental Management System
A beginner-friendly, modular, console-based application built with
Python 3. The system manages vehicle inventory, customer
registration, vehicle rentals, returns, rental bills, and payments. All
records are stored locally in JSON files, so a database server is not
required.
Table of Contents
- Project Overview
- Objectives
- Features
- Technologies Used
- Python Concepts Demonstrated
- Project Structure
- Requirements
- Installation and Setup
- How to Run
- Admin Login
- Application Workflow
- Rental Calculation
- Data Storage
- Validation and Exception
  Handling
- Testing
- Limitations
- Future Enhancements
Project Overview
The Vehicle Rental Management System is a console-based Python project
designed to simplify basic vehicle rental operations. An administrator
can manage vehicle records, while customers can register and rent
available vehicles. The system records rental details, calculates bills,
accepts payment records, and updates vehicle availability when a rental
is returned.

The application uses Object-Oriented Programming (OOP) and a modular
folder structure to keep the code organized and maintainable.
Objectives
- Manage vehicle information in one application.
- Register and maintain customer details.
- Display available vehicles.
- Create and track vehicle rentals.
- Calculate rental charges based on rental duration and daily price.
- Record payments and generate receipts.
- Maintain rental and payment history.
- Store records permanently using JSON files.
- Demonstrate core Python programming concepts.
Features
Vehicle Management
- Add new vehicles.
- View all registered vehicles.
- View available vehicles.
- Search for a vehicle by its ID.
- Update vehicle details.
- Delete vehicle records.
- Reject duplicate vehicle registration numbers.
- Track whether a vehicle is available or rented.
Customer Management
- Register customers.
- View registered customers.
- Search customers by customer ID.
- Update customer details.
- Validate email, mobile number, and driving licence information.
Rental Management
- Rent an available vehicle to a registered customer.
- Generate a rental ID.
- Record rental date, due date, rental duration, and rental status.
- Calculate the rental amount.
- Prevent a vehicle from being rented while it is already rented.
- Return a currently rented vehicle.
- Make the vehicle available again after return.
- View rental details and customer rental history.
Payment Management
- View unpaid rental bills.
- Record payment using Cash, UPI, or Card.
- Require the payment amount to match the rental bill.
- Prevent a rental bill from being paid more than once.
- Generate and display a payment receipt.
- View payment history.
Data Persistence
- Store vehicles, customers, rentals, and payments in separate JSON
  files.
- Load saved records when the application starts.
- Preserve data after the application is closed.
- Use temporary-file writing and atomic replacement when saving
  records.
Technologies Used
  Technology                          Purpose
  Python 3.10 or later                Main programming language

  JSON                                Local data storage

  Python standard library             File handling, dates, decimal
calculations, regular expressions,
and testing
VS Code / PyCharm                   Code editor or IDE
No third-party Python packages or database server are required. The
application uses Python's standard library.
Python Concepts Demonstrated
- Variables and data types
- Operators and expressions
- Conditional statements
- for and while loops
- Functions and methods
- String operations
- Lists, dictionaries, and sets
- Classes and objects
- Constructors using __init__()
- Encapsulation using private attributes and properties
- Exception handling
- File handling
- JSON serialization and deserialization
- Regular expressions for input validation
- Unit testing with unittest
- Decimal for currency calculations
Inheritance is not used because the current project entities do not
require a meaningful parent-child relationship. It is better not to add
inheritance only to demonstrate the concept.
Project Structure
Vehicle_Rental_Management_System/
│
├── main.py
├── README.md
│
├── models/
│   ├── __init__.py
│   ├── vehicle.py
│   ├── customer.py
│   ├── rental.py
│   └── payment.py
│
├── management/
│   ├── __init__.py
│   ├── vehicle_management.py
│   ├── customer_management.py
│   ├── rental_management.py
│   └── payment_management.py
│
├── utils/
│   ├── __init__.py
│   ├── validation.py
│   ├── file_handler.py
│   └── identifiers.py
│
├── data/
│   ├── vehicles.json
│   ├── customers.json
│   ├── rentals.json
│   └── payments.json
│
└── tests/
    ├── __init__.py
    └── test_system.py
Important Files and Folders
  File / Folder                       Responsibility
  main.py                           Application entry point, menus, and
user interaction

  models/                           Defines the Vehicle, Customer,
Rental, and Payment classes

  management/                       Contains operations for vehicles,
customers, rentals, and payments

  utils/validation.py               Contains reusable input validation
functions

  utils/file_handler.py             Loads and saves JSON data

  utils/identifiers.py              Supports generation of record
identifiers

  data/                             Stores application records in JSON
format

  tests/test_system.py              Contains automated tests for the
system
README.md                         Project documentation
Requirements
- Python 3.10 or later
- Visual Studio Code or PyCharm (any Python-compatible editor can be
  used)
- A terminal or command prompt
To check your Python version:
python --version
On some systems, use:
python3 --version
Installation and Setup
1. Download or copy the project folder to your computer.
2. Extract the ZIP file if the project is compressed.
3. Open the Vehicle_Rental_Management_System folder in VS Code or
   PyCharm.
4. Open the integrated terminal in the project folder.
5. Confirm that Python 3.10 or later is installed.
No package installation is needed because the project uses only the
Python standard library.
How to Run
From the project root directory, run:
python main.py
If your system uses python3, run:
python3 main.py
The application creates missing JSON data files as empty collections
when required.
Admin Login
The demonstration admin credentials are:
Username: admin
Password: admin123
The application also supports changing the demonstration credentials
through environment variables before starting it.
Windows PowerShell
$env:VEHICLE_RENTAL_ADMIN_USER = "your-admin"
$env:VEHICLE_RENTAL_ADMIN_PASSWORD = "your-password"
python main.py
These credentials are intended only for a classroom demonstration. This
simple console login is not production-grade authentication.
Application Workflow
1. Register a customer: Enter the customer's name, email, mobile
   number, and driving licence details. The system generates a customer
   ID.
2. Log in as admin: Use the demonstration admin login to access
   administrative operations.
3. Add a vehicle: Enter the vehicle name, type, registration
   number, model, and daily rental price. The system generates a
   vehicle ID.
4. View available vehicles: Check which vehicles can currently be
   rented.
5. Rent a vehicle: Provide a registered customer ID, an available
   vehicle ID, and the number of rental days. The system generates a
   rental ID and calculates the bill.
6. Make payment: Open Payment Management, enter the rental ID,
   provide the bill amount, and select Cash, UPI, or Card.
7. Return the vehicle: Enter the rental ID. The system records the
   return and makes the vehicle available again.
8. Review records: View rental details, customer rental history,
   unpaid bills, and payment history.
The main menu includes Admin Login, Register Customer, View Available
Vehicles, Vehicle Management, Customer Management, Rent a Vehicle,
Return a Vehicle, View Rental Details, View Rental History, Payment
Management, and Exit.
Rental Calculation
The rental charge is calculated using:
Total Rental Amount = Number of Rental Days × Price Per Day
Example:
Vehicle daily price:  ₹1,250
Number of rental days: 3

Total amount = 1,250 × 3
             = ₹3,750
The project uses Python's Decimal type for currency calculations to
avoid common floating-point rounding issues.
Data Storage
The application stores records in the following JSON files:

  JSON file               Stored information
  data/vehicles.json    Vehicle details and availability
data/customers.json   Customer contact and driving licence details
data/rentals.json     Rental dates, duration, amount, and status
data/payments.json    Payment amount, method, and related rental

The files are loaded when the application starts and updated when
records change. The data remains available after the application is
closed and reopened.

Important: Keep the data/ folder when moving or submitting the
project. Do not delete JSON files if you need to preserve the records.
Validation and Exception Handling
The application validates required fields and checks important business
rules, including:
- Required text fields cannot be empty.
- Email addresses must follow the expected format.
- Mobile numbers and driving licence numbers are validated.
- IDs must follow the expected format and refer to existing records.
- Vehicle registration numbers must be unique.
- Rental duration and daily rental price must be greater than zero.
- Only available vehicles can be rented.
- Only active rentals can be returned.
- A rental payment must match the bill amount.
- A rental bill cannot be paid more than once.
The file-handling utility reports storage problems such as invalid JSON
and permission errors. Saving uses a temporary file and atomic
replacement so that an incomplete write does not simply replace the
previous valid file.
Testing
The project includes automated tests using Python's built-in unittest
framework.

Run the tests from the project root directory:
python -m unittest discover -v
The tests cover:
- Customer and vehicle registration.
- Duplicate vehicle registration checks.
- Invalid email, mobile, and licence details.
- Rental creation and vehicle availability.
- Rental amount calculation.
- Payment amount validation and duplicate payment prevention.
- Vehicle return and rental history.
- Invalid IDs and non-positive rental duration or price.
- Empty JSON files.
- No-available-vehicle conditions.
- Data persistence after restarting the application.
- Reconciliation of vehicle availability with active rentals.
- Corrupt JSON handling without overwriting the original content.
- Vehicle update and deletion.
- Large invalid payment amounts.
Tests use temporary directories so that the project's normal data/
files are not changed by the test run.
Limitations
- This is a console-based educational project, not a web or mobile
  application.
- Data is stored locally in JSON files.
- The admin login is a demonstration mechanism and is not intended for
  production security.
- Payments are recorded locally; the application does not connect to a
  real payment gateway.
- Due dates are recorded, but late-return charges are not implemented
  in this version.
- The application is intended for local, single-user use rather than
  simultaneous multi-user access.
Future Enhancements
Possible future improvements include:
- Add late-return fee calculation.
- Add vehicle categories and more detailed search filters.
- Add reports for rental and payment summaries.
- Add stronger authentication and password hashing.
- Add a graphical interface or web application as a separate version.
- Move from JSON files to a database if the project requirements are
  expanded.
Author
Project Name: Vehicle Rental Management System
Project Type: Intermediate Python Project
Application Type: Console-Based Application
Storage: JSON File Handling
Language: Python 3