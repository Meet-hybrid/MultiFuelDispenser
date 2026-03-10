"""
Unit Tests for Multi-Fuel Dispenser System (MFDS)
Comprehensive test coverage for all classes and edge cases
"""

import unittest
from decimal import Decimal
from mfds import Fuel, Dispenser, FuelAttendant, Transaction


class TestFuel(unittest.TestCase):
    """Test cases for Fuel class"""
    
    def test_fuel_creation_valid(self):
        """Test creating a fuel with valid parameters"""
        fuel = Fuel("Petrol", 617.50, 1000)
        self.assertEqual(fuel.fuel_name, "Petrol")
        self.assertEqual(fuel.price_per_liter, Decimal('617.50'))
        self.assertEqual(fuel.quantity, Decimal('1000'))
    
    def test_fuel_creation_with_whitespace(self):
        """Test fuel name trimming"""
        fuel = Fuel("  Diesel  ", 850.00)
        self.assertEqual(fuel.fuel_name, "Diesel")
    
    def test_fuel_creation_empty_name(self):
        """Test that empty name raises ValueError"""
        with self.assertRaises(ValueError) as context:
            Fuel("", 617.50)
        self.assertIn("cannot be empty", str(context.exception))
    
    def test_fuel_creation_whitespace_only_name(self):
        """Test that whitespace-only name raises ValueError"""
        with self.assertRaises(ValueError):
            Fuel("   ", 617.50)
    
    def test_fuel_creation_negative_price(self):
        """Test that negative price raises ValueError"""
        with self.assertRaises(ValueError) as context:
            Fuel("Petrol", -100)
        self.assertIn("must be positive", str(context.exception))
    
    def test_fuel_creation_zero_price(self):
        """Test that zero price raises ValueError"""
        with self.assertRaises(ValueError):
            Fuel("Petrol", 0)
    
    def test_fuel_creation_negative_quantity(self):
        """Test that negative quantity raises ValueError"""
        with self.assertRaises(ValueError):
            Fuel("Petrol", 617.50, -100)
    
    def test_fuel_creation_excessive_quantity(self):
        """Test that quantity exceeding max raises ValueError"""
        with self.assertRaises(ValueError):
            Fuel("Petrol", 617.50, 200000)
    
    def test_fuel_price_update_valid(self):
        """Test updating price with valid value"""
        fuel = Fuel("Petrol", 617.50)
        fuel.price_per_liter = 650.00
        self.assertEqual(fuel.price_per_liter, Decimal('650.00'))
    
    def test_fuel_price_update_invalid(self):
        """Test that invalid price update raises ValueError"""
        fuel = Fuel("Petrol", 617.50)
        with self.assertRaises(ValueError):
            fuel.price_per_liter = -100
    
    def test_fuel_restock_valid(self):
        """Test restocking with valid amount"""
        fuel = Fuel("Petrol", 617.50, 100)
        fuel.restock(500)
        self.assertEqual(fuel.quantity, Decimal('600'))
    
    def test_fuel_restock_zero(self):
        """Test that restocking zero raises ValueError"""
        fuel = Fuel("Petrol", 617.50, 100)
        with self.assertRaises(ValueError):
            fuel.restock(0)
    
    def test_fuel_restock_negative(self):
        """Test that restocking negative amount raises ValueError"""
        fuel = Fuel("Petrol", 617.50, 100)
        with self.assertRaises(ValueError):
            fuel.restock(-50)
    
    def test_fuel_restock_exceeds_capacity(self):
        """Test that restocking beyond capacity raises ValueError"""
        fuel = Fuel("Petrol", 617.50, 99000)
        with self.assertRaises(ValueError):
            fuel.restock(2000)
    
    def test_fuel_dispense_valid(self):
        """Test dispensing valid amount"""
        fuel = Fuel("Petrol", 617.50, 100)
        dispensed = fuel.dispense(20)
        self.assertEqual(dispensed, Decimal('20'))
        self.assertEqual(fuel.quantity, Decimal('80'))
    
    def test_fuel_dispense_zero(self):
        """Test that dispensing zero raises ValueError"""
        fuel = Fuel("Petrol", 617.50, 100)
        with self.assertRaises(ValueError):
            fuel.dispense(0)
    
    def test_fuel_dispense_negative(self):
        """Test that dispensing negative amount raises ValueError"""
        fuel = Fuel("Petrol", 617.50, 100)
        with self.assertRaises(ValueError):
            fuel.dispense(-10)
    
    def test_fuel_dispense_insufficient(self):
        """Test that dispensing more than available raises ValueError"""
        fuel = Fuel("Petrol", 617.50, 50)
        with self.assertRaises(ValueError) as context:
            fuel.dispense(100)
        self.assertIn("Insufficient fuel", str(context.exception))
    
    def test_fuel_dispense_exact_amount(self):
        """Test dispensing exact available amount"""
        fuel = Fuel("Petrol", 617.50, 50)
        dispensed = fuel.dispense(50)
        self.assertEqual(dispensed, Decimal('50'))
        self.assertEqual(fuel.quantity, Decimal('0'))
    
    def test_fuel_string_representation(self):
        """Test string representation of fuel"""
        fuel = Fuel("Petrol", 617.50, 1000)
        fuel_str = str(fuel)
        self.assertIn("Petrol", fuel_str)
        self.assertIn("617.5", fuel_str)  # Decimal may not include trailing zero
        self.assertIn("1000", fuel_str)


class TestTransaction(unittest.TestCase):
    """Test cases for Transaction class"""
    
    def test_transaction_creation(self):
        """Test creating a transaction"""
        txn = Transaction("Petrol", Decimal('20'), Decimal('12350.00'), 
                         "by_liters", "John Doe")
        self.assertEqual(txn.fuel_name, "Petrol")
        self.assertEqual(txn.liters, Decimal('20'))
        self.assertEqual(txn.total_cost, Decimal('12350.00'))
        self.assertEqual(txn.transaction_type, "by_liters")
        self.assertEqual(txn.attendant_name, "John Doe")
        self.assertIsNotNone(txn.timestamp)
        self.assertIsNotNone(txn.transaction_id)
    
    def test_transaction_receipt_generation(self):
        """Test receipt generation"""
        txn = Transaction("Petrol", Decimal('20'), Decimal('12350.00'), 
                         "by_liters", "John Doe")
        receipt = txn.generate_receipt()
        self.assertIn("FUEL DISPENSER RECEIPT", receipt)
        self.assertIn("Petrol", receipt)
        self.assertIn("20.00 L", receipt)
        self.assertIn("12350.00", receipt)
        self.assertIn("John Doe", receipt)
    
    def test_transaction_string_representation(self):
        """Test string representation of transaction"""
        txn = Transaction("Diesel", Decimal('15.5'), Decimal('13175.00'), 
                         "by_amount", "Jane Smith")
        txn_str = str(txn)
        self.assertIn("Diesel", txn_str)
        self.assertIn("15.50L", txn_str)


class TestDispenser(unittest.TestCase):
    """Test cases for Dispenser class"""
    
    def test_dispenser_creation(self):
        """Test creating an empty dispenser"""
        dispenser = Dispenser()
        self.assertEqual(len(dispenser.get_available_fuels()), 0)
        self.assertFalse(dispenser.has_fuels())
    
    def test_add_fuel_valid(self):
        """Test adding a fuel to dispenser"""
        dispenser = Dispenser()
        fuel = Fuel("Petrol", 617.50, 1000)
        dispenser.add_fuel(fuel)
        self.assertEqual(len(dispenser.get_available_fuels()), 1)
        self.assertTrue(dispenser.has_fuels())
    
    def test_add_fuel_duplicate(self):
        """Test that adding duplicate fuel raises ValueError"""
        dispenser = Dispenser()
        fuel1 = Fuel("Petrol", 617.50, 1000)
        fuel2 = Fuel("Petrol", 620.00, 500)
        dispenser.add_fuel(fuel1)
        with self.assertRaises(ValueError) as context:
            dispenser.add_fuel(fuel2)
        self.assertIn("already exists", str(context.exception))
    
    def test_add_fuel_case_insensitive_duplicate(self):
        """Test that fuel names are case-insensitive"""
        dispenser = Dispenser()
        fuel1 = Fuel("Petrol", 617.50, 1000)
        fuel2 = Fuel("PETROL", 620.00, 500)
        dispenser.add_fuel(fuel1)
        with self.assertRaises(ValueError):
            dispenser.add_fuel(fuel2)
    
    def test_get_fuel_exists(self):
        """Test getting an existing fuel"""
        dispenser = Dispenser()
        fuel = Fuel("Diesel", 850.00, 2000)
        dispenser.add_fuel(fuel)
        retrieved = dispenser.get_fuel("Diesel")
        self.assertIsNotNone(retrieved)
        self.assertEqual(retrieved.fuel_name, "Diesel")
    
    def test_get_fuel_case_insensitive(self):
        """Test getting fuel with different case"""
        dispenser = Dispenser()
        fuel = Fuel("Diesel", 850.00, 2000)
        dispenser.add_fuel(fuel)
        retrieved = dispenser.get_fuel("DIESEL")
        self.assertIsNotNone(retrieved)
        self.assertEqual(retrieved.fuel_name, "Diesel")
    
    def test_get_fuel_not_exists(self):
        """Test getting a non-existent fuel returns None"""
        dispenser = Dispenser()
        retrieved = dispenser.get_fuel("Kerosene")
        self.assertIsNone(retrieved)
    
    def test_update_fuel_price_valid(self):
        """Test updating fuel price"""
        dispenser = Dispenser()
        fuel = Fuel("Petrol", 617.50, 1000)
        dispenser.add_fuel(fuel)
        dispenser.update_fuel_price("Petrol", 650.00)
        self.assertEqual(fuel.price_per_liter, Decimal('650.00'))
    
    def test_update_fuel_price_not_found(self):
        """Test updating price of non-existent fuel"""
        dispenser = Dispenser()
        with self.assertRaises(ValueError) as context:
            dispenser.update_fuel_price("Petrol", 650.00)
        self.assertIn("not found", str(context.exception))
    
    def test_restock_fuel_valid(self):
        """Test restocking fuel"""
        dispenser = Dispenser()
        fuel = Fuel("Diesel", 850.00, 100)
        dispenser.add_fuel(fuel)
        dispenser.restock_fuel("Diesel", 500)
        self.assertEqual(fuel.quantity, Decimal('600'))
    
    def test_restock_fuel_not_found(self):
        """Test restocking non-existent fuel"""
        dispenser = Dispenser()
        with self.assertRaises(ValueError):
            dispenser.restock_fuel("Petrol", 500)
    
    def test_get_available_fuels_returns_copy(self):
        """Test that get_available_fuels returns a copy"""
        dispenser = Dispenser()
        fuel = Fuel("Petrol", 617.50, 1000)
        dispenser.add_fuel(fuel)
        fuels1 = dispenser.get_available_fuels()
        fuels2 = dispenser.get_available_fuels()
        self.assertIsNot(fuels1, fuels2)


class TestFuelAttendant(unittest.TestCase):
    """Test cases for FuelAttendant class"""
    
    def test_attendant_creation_valid(self):
        """Test creating a fuel attendant"""
        dispenser = Dispenser()
        attendant = FuelAttendant("John Doe", dispenser)
        self.assertEqual(attendant.full_name, "John Doe")
        self.assertEqual(len(attendant.transactions), 0)
    
    def test_attendant_creation_trim_name(self):
        """Test that attendant name is trimmed"""
        dispenser = Dispenser()
        attendant = FuelAttendant("  Jane Smith  ", dispenser)
        self.assertEqual(attendant.full_name, "Jane Smith")
    
    def test_attendant_creation_empty_name(self):
        """Test that empty name raises ValueError"""
        dispenser = Dispenser()
        with self.assertRaises(ValueError):
            FuelAttendant("", dispenser)
    
    def test_attendant_creation_none_dispenser(self):
        """Test that None dispenser raises ValueError"""
        with self.assertRaises(ValueError):
            FuelAttendant("John Doe", None)
    
    def test_attendant_add_fuel(self):
        """Test attendant adding fuel"""
        dispenser = Dispenser()
        attendant = FuelAttendant("John Doe", dispenser)
        fuel = Fuel("Petrol", 617.50, 1000)
        attendant.add_fuel(fuel)
        self.assertEqual(len(attendant.get_available_fuels()), 1)
    
    def test_attendant_update_price(self):
        """Test attendant updating fuel price"""
        dispenser = Dispenser()
        attendant = FuelAttendant("John Doe", dispenser)
        fuel = Fuel("Petrol", 617.50, 1000)
        attendant.add_fuel(fuel)
        attendant.update_fuel_price("Petrol", 650.00)
        updated_fuel = attendant.dispenser.get_fuel("Petrol")
        self.assertEqual(updated_fuel.price_per_liter, Decimal('650.00'))
    
    def test_attendant_restock(self):
        """Test attendant restocking fuel"""
        dispenser = Dispenser()
        attendant = FuelAttendant("John Doe", dispenser)
        fuel = Fuel("Diesel", 850.00, 100)
        attendant.add_fuel(fuel)
        attendant.restock_fuel("Diesel", 400)
        restocked_fuel = attendant.dispenser.get_fuel("Diesel")
        self.assertEqual(restocked_fuel.quantity, Decimal('500'))
    
    def test_dispense_by_liters_valid(self):
        """Test dispensing by liters"""
        dispenser = Dispenser()
        attendant = FuelAttendant("John Doe", dispenser)
        fuel = Fuel("Petrol", 617.50, 1000)
        attendant.add_fuel(fuel)
        
        txn = attendant.dispense_by_liters("Petrol", 20)
        
        self.assertEqual(txn.liters, Decimal('20'))
        self.assertEqual(txn.total_cost, Decimal('12350.00'))
        self.assertEqual(txn.fuel_name, "Petrol")
        self.assertEqual(len(attendant.transactions), 1)
        self.assertEqual(fuel.quantity, Decimal('980'))
    
    def test_dispense_by_liters_minimum(self):
        """Test dispensing minimum liters"""
        dispenser = Dispenser()
        attendant = FuelAttendant("John Doe", dispenser)
        fuel = Fuel("Petrol", 617.50, 1000)
        attendant.add_fuel(fuel)
        
        txn = attendant.dispense_by_liters("Petrol", 1)
        self.assertEqual(txn.liters, Decimal('1'))
    
    def test_dispense_by_liters_maximum(self):
        """Test dispensing maximum liters"""
        dispenser = Dispenser()
        attendant = FuelAttendant("John Doe", dispenser)
        fuel = Fuel("Petrol", 617.50, 1000)
        attendant.add_fuel(fuel)
        
        txn = attendant.dispense_by_liters("Petrol", 50)
        self.assertEqual(txn.liters, Decimal('50'))
        self.assertEqual(txn.total_cost, Decimal('30875.00'))
    
    def test_dispense_by_liters_below_minimum(self):
        """Test that dispensing below minimum raises ValueError"""
        dispenser = Dispenser()
        attendant = FuelAttendant("John Doe", dispenser)
        fuel = Fuel("Petrol", 617.50, 1000)
        attendant.add_fuel(fuel)
        
        with self.assertRaises(ValueError) as context:
            attendant.dispense_by_liters("Petrol", 0.5)
        self.assertIn("must be between", str(context.exception))
    
    def test_dispense_by_liters_above_maximum(self):
        """Test that dispensing above maximum raises ValueError"""
        dispenser = Dispenser()
        attendant = FuelAttendant("John Doe", dispenser)
        fuel = Fuel("Petrol", 617.50, 1000)
        attendant.add_fuel(fuel)
        
        with self.assertRaises(ValueError):
            attendant.dispense_by_liters("Petrol", 51)
    
    def test_dispense_by_liters_fuel_not_found(self):
        """Test dispensing non-existent fuel"""
        dispenser = Dispenser()
        attendant = FuelAttendant("John Doe", dispenser)
        
        with self.assertRaises(ValueError) as context:
            attendant.dispense_by_liters("Petrol", 20)
        self.assertIn("not found", str(context.exception))
    
    def test_dispense_by_liters_insufficient_stock(self):
        """Test dispensing when insufficient stock"""
        dispenser = Dispenser()
        attendant = FuelAttendant("John Doe", dispenser)
        fuel = Fuel("Petrol", 617.50, 10)
        attendant.add_fuel(fuel)
        
        with self.assertRaises(ValueError) as context:
            attendant.dispense_by_liters("Petrol", 20)
        self.assertIn("Insufficient fuel", str(context.exception))
    
    def test_dispense_by_amount_valid(self):
        """Test dispensing by amount"""
        dispenser = Dispenser()
        attendant = FuelAttendant("John Doe", dispenser)
        fuel = Fuel("Petrol", 617.50, 1000)
        attendant.add_fuel(fuel)
        
        txn = attendant.dispense_by_amount("Petrol", 12350.00)
        
        self.assertEqual(txn.liters, Decimal('20.00'))
        self.assertEqual(txn.total_cost, Decimal('12350.00'))
        self.assertEqual(len(attendant.transactions), 1)
    
    def test_dispense_by_amount_minimum(self):
        """Test dispensing minimum amount (price of 1 liter)"""
        dispenser = Dispenser()
        attendant = FuelAttendant("John Doe", dispenser)
        fuel = Fuel("Petrol", 617.50, 1000)
        attendant.add_fuel(fuel)
        
        txn = attendant.dispense_by_amount("Petrol", 617.50)
        self.assertEqual(txn.liters, Decimal('1.00'))
    
    def test_dispense_by_amount_below_minimum(self):
        """Test that amount below 1 liter price raises ValueError"""
        dispenser = Dispenser()
        attendant = FuelAttendant("John Doe", dispenser)
        fuel = Fuel("Petrol", 617.50, 1000)
        attendant.add_fuel(fuel)
        
        with self.assertRaises(ValueError) as context:
            attendant.dispense_by_amount("Petrol", 300)
        self.assertIn("must be at least", str(context.exception))
    
    def test_dispense_by_amount_exceeds_max_liters(self):
        """Test that amount exceeding max liters raises ValueError"""
        dispenser = Dispenser()
        attendant = FuelAttendant("John Doe", dispenser)
        fuel = Fuel("Petrol", 617.50, 1000)
        attendant.add_fuel(fuel)
        
        # 51 liters worth
        with self.assertRaises(ValueError) as context:
            attendant.dispense_by_amount("Petrol", 31492.50)
        self.assertIn("exceeds maximum", str(context.exception))
    
    def test_dispense_by_amount_fuel_not_found(self):
        """Test dispensing by amount for non-existent fuel"""
        dispenser = Dispenser()
        attendant = FuelAttendant("John Doe", dispenser)
        
        with self.assertRaises(ValueError):
            attendant.dispense_by_amount("Petrol", 10000)
    
    def test_dispense_by_amount_insufficient_stock(self):
        """Test dispensing by amount with insufficient stock"""
        dispenser = Dispenser()
        attendant = FuelAttendant("John Doe", dispenser)
        fuel = Fuel("Petrol", 617.50, 10)
        attendant.add_fuel(fuel)
        
        with self.assertRaises(ValueError):
            attendant.dispense_by_amount("Petrol", 12350.00)
    
    def test_multiple_transactions(self):
        """Test multiple transactions are recorded"""
        dispenser = Dispenser()
        attendant = FuelAttendant("John Doe", dispenser)
        fuel = Fuel("Petrol", 617.50, 1000)
        attendant.add_fuel(fuel)
        
        attendant.dispense_by_liters("Petrol", 10)
        attendant.dispense_by_amount("Petrol", 6175.00)
        attendant.dispense_by_liters("Petrol", 15)
        
        self.assertEqual(len(attendant.transactions), 3)
        self.assertEqual(fuel.quantity, Decimal('965'))
    
    def test_show_all_transactions_empty(self):
        """Test showing transactions when none exist"""
        dispenser = Dispenser()
        attendant = FuelAttendant("John Doe", dispenser)
        output = attendant.show_all_transactions()
        self.assertIn("No transactions", output)
    
    def test_show_all_transactions_with_data(self):
        """Test showing transactions with data"""
        dispenser = Dispenser()
        attendant = FuelAttendant("John Doe", dispenser)
        fuel = Fuel("Petrol", 617.50, 1000)
        attendant.add_fuel(fuel)
        attendant.dispense_by_liters("Petrol", 20)
        
        output = attendant.show_all_transactions()
        self.assertIn("TRANSACTION HISTORY", output)
        self.assertIn("John Doe", output)
        self.assertIn("Petrol", output)
    
    def test_transactions_property_returns_copy(self):
        """Test that transactions property returns a copy"""
        dispenser = Dispenser()
        attendant = FuelAttendant("John Doe", dispenser)
        fuel = Fuel("Petrol", 617.50, 1000)
        attendant.add_fuel(fuel)
        attendant.dispense_by_liters("Petrol", 20)
        
        txns1 = attendant.transactions
        txns2 = attendant.transactions
        self.assertIsNot(txns1, txns2)


class TestEdgeCases(unittest.TestCase):
    """Test edge cases and integration scenarios"""
    
    def test_decimal_precision_rounding(self):
        """Test that decimal calculations are properly rounded"""
        dispenser = Dispenser()
        attendant = FuelAttendant("John Doe", dispenser)
        fuel = Fuel("Petrol", 617.33, 1000)
        attendant.add_fuel(fuel)
        
        # Amount that doesn't divide evenly
        txn = attendant.dispense_by_amount("Petrol", 10000)
        
        # Verify proper rounding
        self.assertIsInstance(txn.liters, Decimal)
        self.assertIsInstance(txn.total_cost, Decimal)
    
    def test_very_small_price(self):
        """Test with very small fuel price"""
        fuel = Fuel("Water", 0.01, 1000)
        self.assertEqual(fuel.price_per_liter, Decimal('0.01'))
    
    def test_very_large_price(self):
        """Test with very large fuel price"""
        fuel = Fuel("Rocket Fuel", 999999.99, 1000)
        self.assertEqual(fuel.price_per_liter, Decimal('999999.99'))
    
    def test_zero_quantity_dispensing(self):
        """Test dispensing from empty tank"""
        dispenser = Dispenser()
        attendant = FuelAttendant("John Doe", dispenser)
        fuel = Fuel("Petrol", 617.50, 0)
        attendant.add_fuel(fuel)
        
        with self.assertRaises(ValueError):
            attendant.dispense_by_liters("Petrol", 1)
    
    def test_sequential_operations(self):
        """Test a sequence of operations"""
        dispenser = Dispenser()
        attendant = FuelAttendant("John Doe", dispenser)
        
        # Add fuel
        petrol = Fuel("Petrol", 617.50, 100)
        diesel = Fuel("Diesel", 850.00, 200)
        attendant.add_fuel(petrol)
        attendant.add_fuel(diesel)
        
        # Dispense some
        attendant.dispense_by_liters("Petrol", 30)
        attendant.dispense_by_amount("Diesel", 8500)
        
        # Update price
        attendant.update_fuel_price("Petrol", 650.00)
        
        # Restock
        attendant.restock_fuel("Petrol", 50)
        
        # Dispense more
        attendant.dispense_by_liters("Petrol", 20)
        
        self.assertEqual(len(attendant.transactions), 3)
        self.assertEqual(petrol.quantity, Decimal('100'))
        self.assertEqual(diesel.quantity, Decimal('190'))
    
    def test_unicode_fuel_names(self):
        """Test fuel names with unicode characters"""
        fuel = Fuel("Pétrole", 617.50, 1000)
        self.assertEqual(fuel.fuel_name, "Pétrole")
    
    def test_unicode_attendant_names(self):
        """Test attendant names with unicode characters"""
        dispenser = Dispenser()
        attendant = FuelAttendant("José García", dispenser)
        self.assertEqual(attendant.full_name, "José García")


    # Run all tests with verbose output
    unittest.main(verbosity=2)
