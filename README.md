# Multi-Fuel Dispenser System (MFDS)

A comprehensive Object-Oriented Programming (OOP) simulation of a fuel dispensing system built with Python.

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Architecture](#architecture)
- [Installation](#installation)
- [Usage](#usage)
- [Testing](#testing)
- [Code Quality](#code-quality)
- [API Reference](#api-reference)

## 🎯 Overview

The Multi-Fuel Dispenser System (MFDS) simulates a digital fuel dispenser that handles multiple fuel types. Users can purchase fuel by specifying either the number of liters or the amount of money they want to spend.

## ✨ Features

### Core Functionality
- ✅ **Multi-Fuel Support**: Handle different fuel types (Petrol, Diesel, Kerosene, etc.)
- ✅ **Dual Purchase Modes**: Buy by liters (1-50L) or by amount (₦)
- ✅ **Inventory Management**: Add, update, and restock fuels
- ✅ **Transaction Tracking**: Complete history of all dispensing operations
- ✅ **Receipt Generation**: Professional formatted receipts for each transaction

### Technical Excellence
- ✅ **100% OOP Design**: Clean separation of concerns with proper encapsulation
- ✅ **Input Validation**: Comprehensive edge case handling
- ✅ **Decimal Precision**: Accurate financial calculations using Decimal type
- ✅ **66 Unit Tests**: Thorough test coverage (100% pass rate)
- ✅ **Type Hints**: Enhanced code readability and IDE support
- ✅ **Docstrings**: Complete documentation for all classes and methods

## 🏗️ Architecture

### Class Structure

```
┌─────────────────────────────────────────────────────────┐
│                    FuelAttendant                        │
│  - full_name: str                                       │
│  - dispenser: Dispenser                                 │
│  - transactions: List[Transaction]                      │
│                                                         │
│  + add_fuel(fuel)                                       │
│  + update_fuel_price(name, price)                       │
│  + restock_fuel(name, amount)                           │
│  + dispense_by_liters(name, liters) -> Transaction     │
│  + dispense_by_amount(name, amount) -> Transaction     │
│  + show_all_transactions() -> str                       │
└────────────────┬────────────────────────────────────────┘
                 │
                 │ manages
                 ▼
┌─────────────────────────────────────────────────────────┐
│                     Dispenser                           │
│  - fuels: Dict[str, Fuel]                               │
│                                                         │
│  + add_fuel(fuel)                                       │
│  + get_fuel(name) -> Fuel                               │
│  + get_available_fuels() -> Dict                        │
│  + update_fuel_price(name, price)                       │
│  + restock_fuel(name, amount)                           │
└────────────────┬────────────────────────────────────────┘
                 │
                 │ contains
                 ▼
┌─────────────────────────────────────────────────────────┐
│                        Fuel                             │
│  - fuel_name: str                                       │
│  - price_per_liter: Decimal                             │
│  - quantity: Decimal                                    │
│                                                         │
│  + restock(amount)                                      │
│  + dispense(amount) -> Decimal                          │
└─────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────┐
│                    Transaction                          │
│  - transaction_id: str                                  │
│  - fuel_name: str                                       │
│  - liters: Decimal                                      │
│  - total_cost: Decimal                                  │
│  - transaction_type: str                                │
│  - attendant_name: str                                  │
│  - timestamp: datetime                                  │
│                                                         │
│  + generate_receipt() -> str                            │
└─────────────────────────────────────────────────────────┘
```

### Design Patterns Used

1. **Encapsulation**: Private attributes with property accessors
2. **Single Responsibility**: Each class has one clear purpose
3. **Composition**: FuelAttendant has-a Dispenser, Dispenser has-many Fuels
4. **Immutability**: Transaction data is immutable after creation
5. **Defensive Copying**: Methods return copies to prevent external modification

## 🚀 Installation

### Prerequisites
- Python 3.7 or higher

### Setup
```bash
# Clone or download the project files
# No external dependencies required - uses only Python standard library

# Verify installation
python --version
```

## 💻 Usage

### Interactive Demo Application

```bash
python demo_app.py
```

The demo provides an interactive menu with the following options:
1. Display Available Fuels
2. Add New Fuel
3. Update Fuel Price
4. Restock Fuel
5. Dispense Fuel by Liters
6. Dispense Fuel by Amount
7. Show All Transactions
8. Exit

### Programmatic Usage

```python
from mfds import Fuel, Dispenser, FuelAttendant

# Create a dispenser and attendant
dispenser = Dispenser()
attendant = FuelAttendant("John Doe", dispenser)

# Add fuels
petrol = Fuel("Petrol", 617.50, 5000)
diesel = Fuel("Diesel", 850.00, 4000)
attendant.add_fuel(petrol)
attendant.add_fuel(diesel)

# Dispense by liters
transaction = attendant.dispense_by_liters("Petrol", 20)
print(transaction.generate_receipt())

# Dispense by amount
transaction = attendant.dispense_by_amount("Diesel", 10000)
print(transaction.generate_receipt())

# View all transactions
print(attendant.show_all_transactions())
```

## 🧪 Testing

### Run All Tests

```bash
# Run with verbose output
python -m unittest test_mfds -v

# Run specific test class
python -m unittest test_mfds.TestFuel -v

# Run specific test method
python -m unittest test_mfds.TestFuel.test_fuel_creation_valid -v
```

### Test Coverage

The test suite includes 66 comprehensive tests covering:

#### Fuel Class Tests (20 tests)
- ✅ Valid and invalid creation scenarios
- ✅ Price updates
- ✅ Restocking with boundary conditions
- ✅ Dispensing with edge cases
- ✅ String representations

#### Dispenser Class Tests (12 tests)
- ✅ Adding fuels with duplicate detection
- ✅ Case-insensitive fuel retrieval
- ✅ Price updates
- ✅ Restocking operations
- ✅ Defensive copying

#### FuelAttendant Class Tests (24 tests)
- ✅ Attendant creation validation
- ✅ Dispense by liters (min, max, boundary cases)
- ✅ Dispense by amount (min, max, boundary cases)
- ✅ Transaction recording
- ✅ Multiple transaction scenarios
- ✅ Error handling

#### Transaction Class Tests (3 tests)
- ✅ Transaction creation
- ✅ Receipt generation
- ✅ String representation

#### Edge Cases Tests (7 tests)
- ✅ Decimal precision and rounding
- ✅ Very small and very large prices
- ✅ Zero quantity dispensing
- ✅ Sequential operations
- ✅ Unicode support

### Test Results
```
Ran 66 tests in 0.004s

OK
```

## 📊 Code Quality

### Naming Conventions

The codebase follows PEP 8 and uses clear, descriptive names:

- **Classes**: PascalCase (e.g., `FuelAttendant`, `Dispenser`)
- **Methods**: snake_case (e.g., `dispense_by_liters`, `update_fuel_price`)
- **Private attributes**: Leading underscore (e.g., `_fuel_name`, `_transactions`)
- **Constants**: UPPER_SNAKE_CASE (e.g., `MIN_LITERS`, `MAX_QUANTITY`)
- **Variables**: snake_case (e.g., `total_cost`, `transaction_type`)

### Code Organization

```
mfds/
├── mfds.py           # Main implementation (4 classes)
├── test_mfds.py      # Comprehensive test suite
├── demo_app.py       # Interactive demonstration
└── README.md         # This file
```

### Key Design Decisions

1. **Decimal for Money**: Used `Decimal` instead of `float` for accurate financial calculations
2. **Immutable Transactions**: Transactions cannot be modified after creation
3. **Defensive Copying**: Properties return copies to prevent external modification
4. **Case-Insensitive Names**: Fuel names are case-insensitive for better UX
5. **Comprehensive Validation**: All inputs validated with clear error messages
6. **Self-Documenting Code**: Clear naming and docstrings reduce need for comments

##  API Reference

### Fuel Class

```python
Fuel(fuel_name: str, price_per_liter: float, quantity: float = 0)
```

**Properties:**
- `fuel_name` (str): Name of the fuel
- `price_per_liter` (Decimal): Price per liter (settable)
- `quantity` (Decimal): Available quantity in liters

**Methods:**
- `restock(amount: float)`: Add fuel to inventory
- `dispense(amount: float) -> Decimal`: Remove fuel from inventory

**Constraints:**
- Price must be positive
- Quantity: 0 - 100,000 liters
- Fuel name cannot be empty

---

### Dispenser Class

```python
Dispenser()
```

**Methods:**
- `add_fuel(fuel: Fuel)`: Add a new fuel type
- `get_fuel(fuel_name: str) -> Optional[Fuel]`: Retrieve fuel by name
- `get_available_fuels() -> Dict[str, Fuel]`: Get all fuels
- `update_fuel_price(fuel_name: str, new_price: float)`: Update price
- `restock_fuel(fuel_name: str, amount: float)`: Restock fuel
- `has_fuels() -> bool`: Check if dispenser has any fuels

**Features:**
- Case-insensitive fuel lookup
- Duplicate prevention
- Defensive copying

---

### FuelAttendant Class

```python
FuelAttendant(full_name: str, dispenser: Dispenser)
```

**Properties:**
- `full_name` (str): Attendant's name
- `dispenser` (Dispenser): Managed dispenser
- `transactions` (List[Transaction]): Transaction history (read-only copy)

**Methods:**
- `add_fuel(fuel: Fuel)`: Add fuel to dispenser
- `get_available_fuels() -> Dict[str, Fuel]`: Get available fuels
- `update_fuel_price(fuel_name: str, new_price: float)`: Update price
- `restock_fuel(fuel_name: str, amount: float)`: Restock fuel
- `dispense_by_liters(fuel_name: str, liters: float) -> Transaction`: Dispense by liters (1-50L)
- `dispense_by_amount(fuel_name: str, amount: float) -> Transaction`: Dispense by amount
- `show_all_transactions() -> str`: Get formatted transaction history

**Constraints:**
- Liters: 1-50 range
- Amount: Must be ≥ price of 1 liter
- Name cannot be empty

---

### Transaction Class

```python
Transaction(fuel_name: str, liters: Decimal, total_cost: Decimal, 
            transaction_type: str, attendant_name: str)
```

**Properties:**
- `transaction_id` (str): Unique transaction ID
- `fuel_name` (str): Fuel dispensed
- `liters` (Decimal): Liters dispensed
- `total_cost` (Decimal): Total cost
- `transaction_type` (str): "by_liters" or "by_amount"
- `attendant_name` (str): Attendant who processed
- `timestamp` (datetime): When transaction occurred

**Methods:**
- `generate_receipt() -> str`: Create formatted receipt

---

## 🎓 Learning Outcomes

This project demonstrates:

1. **OOP Principles**: Encapsulation, abstraction, composition
2. **Error Handling**: Comprehensive validation and exception handling
3. **Testing**: Unit testing best practices with edge case coverage
4. **Clean Code**: PEP 8, naming conventions, documentation
5. **Type Safety**: Type hints for better code clarity
6. **Financial Computing**: Decimal precision for money calculations
7. **User Experience**: Input validation with helpful error messages

## 👨‍💻 Development Notes

### Thought Process

The implementation prioritizes:
1. **Correctness**: Accurate calculations using Decimal
2. **Robustness**: Extensive validation and error handling
3. **Maintainability**: Clean code with proper documentation
4. **Testability**: High test coverage with clear test cases
5. **Usability**: Clear error messages and intuitive API

### Edge Cases Handled

- Empty/whitespace-only names
- Negative/zero values
- Boundary conditions (min/max liters)
- Insufficient inventory
- Duplicate fuel names (case-insensitive)
- Decimal precision and rounding
- Unicode characters
- Very large/small numbers

## 📄 License

This project is created for educational purposes.

## 🙏 Acknowledgments

Built with clean OOP principles and comprehensive testing practices.
