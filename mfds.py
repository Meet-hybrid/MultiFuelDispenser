"""
Multi-Fuel Dispenser System (MFDS)
A simulation of a fuel dispensing system with OOP principles
"""

from datetime import datetime
from typing import Dict, List, Optional, Tuple
from decimal import Decimal, ROUND_HALF_UP


class Fuel:
    """Represents a fuel type with name, price, and quantity"""
    
    MIN_QUANTITY = 0
    MAX_QUANTITY = 100000  # Maximum liters in storage
    
    def __init__(self, fuel_name: str, price_per_liter: float, quantity: float = 0):
        """
        Initialize a Fuel object
        
        Args:
            fuel_name: Name of the fuel type
            price_per_liter: Price per liter (must be positive)
            quantity: Available quantity in liters (must be non-negative)
            
        Raises:
            ValueError: If validation fails
        """
        if not fuel_name or not fuel_name.strip():
            raise ValueError("Fuel name cannot be empty")
        
        if price_per_liter <= 0:
            raise ValueError("Price per liter must be positive")
        
        if quantity < self.MIN_QUANTITY or quantity > self.MAX_QUANTITY:
            raise ValueError(f"Quantity must be between {self.MIN_QUANTITY} and {self.MAX_QUANTITY} liters")
        
        self._fuel_name = fuel_name.strip()
        self._price_per_liter = Decimal(str(price_per_liter))
        self._quantity = Decimal(str(quantity))
    
    @property
    def fuel_name(self) -> str:
        """Get fuel name"""
        return self._fuel_name
    
    @property
    def price_per_liter(self) -> Decimal:
        """Get price per liter"""
        return self._price_per_liter
    
    @price_per_liter.setter
    def price_per_liter(self, new_price: float):
        """
        Update price per liter
        
        Args:
            new_price: New price (must be positive)
            
        Raises:
            ValueError: If price is not positive
        """
        if new_price <= 0:
            raise ValueError("Price per liter must be positive")
        self._price_per_liter = Decimal(str(new_price))
    
    @property
    def quantity(self) -> Decimal:
        """Get available quantity"""
        return self._quantity
    
    def restock(self, amount: float):
        """
        Add fuel to inventory
        
        Args:
            amount: Amount to add in liters (must be positive)
            
        Raises:
            ValueError: If amount is invalid or exceeds capacity
        """
        if amount <= 0:
            raise ValueError("Restock amount must be positive")
        
        new_quantity = self._quantity + Decimal(str(amount))
        if new_quantity > self.MAX_QUANTITY:
            raise ValueError(f"Restock would exceed maximum capacity of {self.MAX_QUANTITY} liters")
        
        self._quantity = new_quantity
    
    def dispense(self, amount: float) -> Decimal:
        """
        Remove fuel from inventory
        
        Args:
            amount: Amount to dispense in liters (must be positive)
            
        Returns:
            Actual amount dispensed
            
        Raises:
            ValueError: If amount is invalid or insufficient fuel
        """
        if amount <= 0:
            raise ValueError("Dispense amount must be positive")
        
        amount_decimal = Decimal(str(amount))
        if amount_decimal > self._quantity:
            raise ValueError(f"Insufficient fuel. Available: {self._quantity} liters")
        
        self._quantity -= amount_decimal
        return amount_decimal
    
    def __str__(self) -> str:
        """String representation of Fuel"""
        return f"{self._fuel_name}: ₦{self._price_per_liter}/L (Available: {self._quantity}L)"
    
    def __repr__(self) -> str:
        """Developer representation of Fuel"""
        return f"Fuel('{self._fuel_name}', {self._price_per_liter}, {self._quantity})"


class Transaction:
    """Represents a fuel dispensing transaction"""
    
    def __init__(self, fuel_name: str, liters: Decimal, total_cost: Decimal, 
                 transaction_type: str, attendant_name: str):
        """
        Initialize a Transaction
        
        Args:
            fuel_name: Name of fuel dispensed
            liters: Liters dispensed
            total_cost: Total cost of transaction
            transaction_type: Type of transaction (by_liters or by_amount)
            attendant_name: Name of attendant who processed transaction
        """
        self.fuel_name = fuel_name
        self.liters = liters
        self.total_cost = total_cost
        self.transaction_type = transaction_type
        self.attendant_name = attendant_name
        self.timestamp = datetime.now()
        self.transaction_id = f"TXN{self.timestamp.strftime('%Y%m%d%H%M%S')}"
    
    def generate_receipt(self) -> str:
        """
        Generate a formatted receipt
        
        Returns:
            Formatted receipt string
        """
        receipt = [
            "=" * 50,
            "           FUEL DISPENSER RECEIPT",
            "=" * 50,
            f"Transaction ID: {self.transaction_id}",
            f"Date & Time: {self.timestamp.strftime('%Y-%m-%d %H:%M:%S')}",
            f"Attendant: {self.attendant_name}",
            "-" * 50,
            f"Fuel Type: {self.fuel_name}",
            f"Liters Dispensed: {self.liters:.2f} L",
            f"Total Cost: ₦{self.total_cost:.2f}",
            f"Transaction Type: {self.transaction_type.replace('_', ' ').title()}",
            "-" * 50,
            "        Thank you for your patronage!",
            "=" * 50
        ]
        return "\n".join(receipt)
    
    def __str__(self) -> str:
        """String representation of Transaction"""
        return (f"[{self.timestamp.strftime('%Y-%m-%d %H:%M')}] {self.fuel_name}: "
                f"{self.liters:.2f}L @ ₦{self.total_cost:.2f}")


class Dispenser:
    """Manages a collection of fuels"""
    
    def __init__(self):
        """Initialize an empty Dispenser"""
        self._fuels: Dict[str, Fuel] = {}
    
    def add_fuel(self, fuel: Fuel):
        """
        Add a new fuel type to the dispenser
        
        Args:
            fuel: Fuel object to add
            
        Raises:
            ValueError: If fuel with same name already exists
        """
        if fuel.fuel_name.lower() in [name.lower() for name in self._fuels.keys()]:
            raise ValueError(f"Fuel '{fuel.fuel_name}' already exists in dispenser")
        
        self._fuels[fuel.fuel_name] = fuel
    
    def get_fuel(self, fuel_name: str) -> Optional[Fuel]:
        """
        Get a fuel by name (case-insensitive)
        
        Args:
            fuel_name: Name of fuel to retrieve
            
        Returns:
            Fuel object if found, None otherwise
        """
        for name, fuel in self._fuels.items():
            if name.lower() == fuel_name.lower():
                return fuel
        return None
    
    def get_available_fuels(self) -> Dict[str, Fuel]:
        """
        Get all available fuels
        
        Returns:
            Dictionary of fuel name to Fuel object
        """
        return self._fuels.copy()
    
    def update_fuel_price(self, fuel_name: str, new_price: float):
        """
        Update the price of a fuel
        
        Args:
            fuel_name: Name of fuel to update
            new_price: New price per liter
            
        Raises:
            ValueError: If fuel not found or price is invalid
        """
        fuel = self.get_fuel(fuel_name)
        if fuel is None:
            raise ValueError(f"Fuel '{fuel_name}' not found in dispenser")
        
        fuel.price_per_liter = new_price
    
    def restock_fuel(self, fuel_name: str, amount: float):
        """
        Restock a fuel type
        
        Args:
            fuel_name: Name of fuel to restock
            amount: Amount to add in liters
            
        Raises:
            ValueError: If fuel not found or amount is invalid
        """
        fuel = self.get_fuel(fuel_name)
        if fuel is None:
            raise ValueError(f"Fuel '{fuel_name}' not found in dispenser")
        
        fuel.restock(amount)
    
    def has_fuels(self) -> bool:
        """Check if dispenser has any fuels"""
        return len(self._fuels) > 0
    
    def __str__(self) -> str:
        """String representation of Dispenser"""
        if not self._fuels:
            return "Dispenser: No fuels available"
        
        fuel_list = "\n".join([f"  - {fuel}" for fuel in self._fuels.values()])
        return f"Dispenser:\n{fuel_list}"


class FuelAttendant:
    """Manages fuel dispensing operations and transactions"""
    
    MIN_LITERS = 1
    MAX_LITERS = 50
    
    def __init__(self, full_name: str, dispenser: Dispenser):
        """
        Initialize a FuelAttendant
        
        Args:
            full_name: Full name of the attendant
            dispenser: Dispenser to manage
            
        Raises:
            ValueError: If name is empty or dispenser is None
        """
        if not full_name or not full_name.strip():
            raise ValueError("Attendant name cannot be empty")
        
        if dispenser is None:
            raise ValueError("Dispenser cannot be None")
        
        self._full_name = full_name.strip()
        self._dispenser = dispenser
        self._transactions: List[Transaction] = []
    
    @property
    def full_name(self) -> str:
        """Get attendant's full name"""
        return self._full_name
    
    @property
    def dispenser(self) -> Dispenser:
        """Get the dispenser"""
        return self._dispenser
    
    @property
    def transactions(self) -> List[Transaction]:
        """Get all transactions"""
        return self._transactions.copy()
    
    def add_fuel(self, fuel: Fuel):
        """Add a new fuel to the dispenser"""
        self._dispenser.add_fuel(fuel)
    
    def get_available_fuels(self) -> Dict[str, Fuel]:
        """Get all available fuels from the dispenser"""
        return self._dispenser.get_available_fuels()
    
    def update_fuel_price(self, fuel_name: str, new_price: float):
        """Update the price of a fuel"""
        self._dispenser.update_fuel_price(fuel_name, new_price)
    
    def restock_fuel(self, fuel_name: str, amount: float):
        """Restock a fuel type"""
        self._dispenser.restock_fuel(fuel_name, amount)
    
    def dispense_by_liters(self, fuel_name: str, liters: float) -> Transaction:
        """
        Dispense fuel by specifying liters
        
        Args:
            fuel_name: Name of fuel to dispense
            liters: Number of liters to dispense (1-50)
            
        Returns:
            Transaction object
            
        Raises:
            ValueError: If validation fails
        """
        if liters < self.MIN_LITERS or liters > self.MAX_LITERS:
            raise ValueError(f"Liters must be between {self.MIN_LITERS} and {self.MAX_LITERS}")
        
        fuel = self._dispenser.get_fuel(fuel_name)
        if fuel is None:
            raise ValueError(f"Fuel '{fuel_name}' not found")
        
        # Calculate cost
        liters_decimal = Decimal(str(liters))
        total_cost = (fuel.price_per_liter * liters_decimal).quantize(
            Decimal('0.01'), rounding=ROUND_HALF_UP
        )
        
        # Dispense fuel
        actual_liters = fuel.dispense(float(liters))
        
        # Create transaction
        transaction = Transaction(
            fuel_name=fuel.fuel_name,
            liters=actual_liters,
            total_cost=total_cost,
            transaction_type="by_liters",
            attendant_name=self._full_name
        )
        
        self._transactions.append(transaction)
        return transaction
    
    def dispense_by_amount(self, fuel_name: str, amount: float) -> Transaction:
        """
        Dispense fuel by specifying amount to spend
        
        Args:
            fuel_name: Name of fuel to dispense
            amount: Amount in Naira to spend
            
        Returns:
            Transaction object
            
        Raises:
            ValueError: If validation fails
        """
        fuel = self._dispenser.get_fuel(fuel_name)
        if fuel is None:
            raise ValueError(f"Fuel '{fuel_name}' not found")
        
        if amount < float(fuel.price_per_liter):
            raise ValueError(f"Amount must be at least ₦{fuel.price_per_liter} (price of 1 liter)")
        
        # Calculate liters
        amount_decimal = Decimal(str(amount))
        liters = (amount_decimal / fuel.price_per_liter).quantize(
            Decimal('0.01'), rounding=ROUND_HALF_UP
        )
        
        # Validate liter range
        if liters < self.MIN_LITERS:
            raise ValueError(f"Calculated liters ({liters}) is below minimum of {self.MIN_LITERS}L")
        
        if liters > self.MAX_LITERS:
            raise ValueError(f"Calculated liters ({liters}) exceeds maximum of {self.MAX_LITERS}L")
        
        # Dispense fuel
        actual_liters = fuel.dispense(float(liters))
        
        # Recalculate actual cost based on actual liters dispensed
        actual_cost = (fuel.price_per_liter * actual_liters).quantize(
            Decimal('0.01'), rounding=ROUND_HALF_UP
        )
        
        # Create transaction
        transaction = Transaction(
            fuel_name=fuel.fuel_name,
            liters=actual_liters,
            total_cost=actual_cost,
            transaction_type="by_amount",
            attendant_name=self._full_name
        )
        
        self._transactions.append(transaction)
        return transaction
    
    def show_all_transactions(self) -> str:
        """
        Get a formatted string of all transactions
        
        Returns:
            Formatted transaction history
        """
        if not self._transactions:
            return "No transactions recorded."
        
        output = [
            "=" * 50,
            "         TRANSACTION HISTORY",
            "=" * 50,
            f"Attendant: {self._full_name}",
            f"Total Transactions: {len(self._transactions)}",
            "=" * 50,
            ""
        ]
        
        for i, txn in enumerate(self._transactions, 1):
            output.append(f"{i}. {txn}")
        
        return "\n".join(output)
    
    def __str__(self) -> str:
        """String representation of FuelAttendant"""
        return (f"FuelAttendant: {self._full_name} "
                f"(Transactions: {len(self._transactions)})")
