"""
Multi-Fuel Dispenser System (MFDS) - Demo Application
Interactive demonstration of the fuel dispensing system
"""

from mfds import Fuel, Dispenser, FuelAttendant


def display_menu():
    print("""
          =============================================================
          ===============FUEL DISPENSER MENU
          =============================================================
            1. Display Available Fuels
            2. Add New Fuel
            3. Update Fuel Price
            4. Restock Fuel
            5. Dispense Fuel by Liters
            6. Dispense Fuel by Amount
            7. Show All Transactions
            8. Exit
        ================================================================
        """)


def display_fuels(attendant):
    """Display all available fuels"""
    fuels = attendant.get_available_fuels()
    
    if not fuels:
        print("\n No fuels available in the dispenser.")
        return

    print("\n" + "=" * 60)
    print(" " * 18 + "AVAILABLE FUELS")
    print("=" * 60)
    for fuel in fuels.values():
        print(f"  {fuel}")
    print("=" * 60)


def add_fuel_interactive(attendant):
    """Add a new fuel interactively"""
    print("\n--- Add New Fuel ---")
    
    try:
        name = input("Enter fuel name: ").strip()
        price = float(input("Enter price per liter (₦): "))
        quantity = float(input("Enter initial quantity (liters): "))
        
        fuel = Fuel(name, price, quantity)
        attendant.add_fuel(fuel)
        
        print(f"\n Successfully added {name} to the dispenser!")
    except ValueError as e:
        print(f"\n Error: {e}")
    except Exception as e:
        print(f"\n Unexpected error: {e}")


def update_price_interactive(attendant):
    """Update fuel price interactively"""
    display_fuels(attendant)
    
    if not attendant.get_available_fuels():
        return
    
    print("\n--- Update Fuel Price ---")
    
    try:
        fuel_name = input("Enter fuel name: ").strip()
        new_price = float(input("Enter new price per liter (₦): "))
        
        attendant.update_fuel_price(fuel_name, new_price)
        
        print(f"\n Successfully updated {fuel_name} price to ₦{new_price}/L")
    except ValueError as e:
        print(f"\n Error: {e}")
    except Exception as e:
        print(f"\n Unexpected error: {e}")


def restock_fuel_interactive(attendant):
    """Restock fuel interactively"""
    display_fuels(attendant)
    
    if not attendant.get_available_fuels():
        return
    
    print("\n--- Restock Fuel ---")
    
    try:
        fuel_name = input("Enter fuel name: ").strip()
        amount = float(input("Enter amount to restock (liters): "))
        
        attendant.restock_fuel(fuel_name, amount)
        
        print(f"\n Successfully restocked {fuel_name} with {amount}L")
    except ValueError as e:
        print(f"\n Error: {e}")
    except Exception as e:
        print(f"\n Unexpected error: {e}")


def dispense_by_liters_interactive(attendant):
    """Dispense fuel by liters interactively"""
    display_fuels(attendant)
    
    if not attendant.get_available_fuels():
        return
    
    print("\n--- Dispense Fuel by Liters ---")
    print("Note: You can dispense between 1 and 50 liters")
    
    try:
        fuel_name = input("Enter fuel name: ").strip()
        liters = float(input("Enter number of liters (1-50): "))
        
        transaction = attendant.dispense_by_liters(fuel_name, liters)
        
        print("\n" + transaction.generate_receipt())
    except ValueError as e:
        print(f"\n Error: {e}")
    except Exception as e:
        print(f"\n Unexpected error: {e}")


def dispense_by_amount_interactive(attendant):
    """Dispense fuel by amount interactively"""
    display_fuels(attendant)
    
    if not attendant.get_available_fuels():
        return
    
    print("\n--- Dispense Fuel by Amount ---")
    
    try:
        fuel_name = input("Enter fuel name: ").strip()
        
        # Get fuel to show minimum amount
        fuel = attendant.dispenser.get_fuel(fuel_name)
        if fuel:
            print(f"Note: Minimum amount is ₦{fuel.price_per_liter} (price of 1 liter)")
        
        amount = float(input("Enter amount to spend (₦): "))
        
        transaction = attendant.dispense_by_amount(fuel_name, amount)
        
        print("\n" + transaction.generate_receipt())
    except ValueError as e:
        print(f"\n Error: {e}")
    except Exception as e:
        print(f"\n Unexpected error: {e}")


def show_transactions(attendant):
    """Show all transactions"""
    print("\n" + attendant.show_all_transactions())


def initialize_demo_data(attendant):
    """Initialize with some demo data"""
    try:
        # Add some common fuels
        petrol = Fuel("Petrol", 617.50, 5000)
        diesel = Fuel("Diesel", 850.00, 4000)
        kerosene = Fuel("Kerosene", 450.00, 3000)
        
        attendant.add_fuel(petrol)
        attendant.add_fuel(diesel)
        attendant.add_fuel(kerosene)
        
        print("\nDemo data initialized successfully!")
    except Exception as e:
        print(f"\n Failed to initialize demo data: {e}")


def main():
    """Main application entry point"""
    print("\n" + "=" * 60)
    print(" " * 10 + "MULTI-FUEL DISPENSER SYSTEM")
    print(" " * 18 + "Welcome!")
    print("=" * 60)
    
    # Get attendant name
    attendant_name = input("\nEnter your name (Fuel Attendant): ").strip()
    if not attendant_name:
        attendant_name = "Default Attendant"
    
    # Create dispenser and attendant
    dispenser = Dispenser()
    attendant = FuelAttendant(attendant_name, dispenser)
    
    print(f"\nWelcome, {attendant_name}!")
    
    # Ask if user wants demo data
    demo = input("Would you like to initialize with demo data? (yes/no): ").strip().lower()
    if demo in ['yes', 'y']:
        initialize_demo_data(attendant)
    
    # Main loop
    while True:
        display_menu()
        
        try:
            choice = input("\nEnter your choice (1-8): ").strip()
            
            if choice == '1':
                display_fuels(attendant)
            elif choice == '2':
                add_fuel_interactive(attendant)
            elif choice == '3':
                update_price_interactive(attendant)
            elif choice == '4':
                restock_fuel_interactive(attendant)
            elif choice == '5':
                dispense_by_liters_interactive(attendant)
            elif choice == '6':
                dispense_by_amount_interactive(attendant)
            elif choice == '7':
                show_transactions(attendant)
            elif choice == '8':
                print("\n" + "=" * 60)
                print(" " * 15 + "Thank you for using MFDS!")
                print(" " * 18 + "Goodbye!")
                print("=" * 60 + "\n")
                break
            else:
                print("\n Invalid choice. Please enter a number between 1 and 8.")
        
        except KeyboardInterrupt:
            print("\n\n" + "=" * 60)
            print(" " * 18 + "Program interrupted")
            print(" " * 18 + "Goodbye!")
            print("=" * 60 + "\n")
            break
        except Exception as e:
            print(f"\n Unexpected error: {e}")


if __name__ == "__main__":
    main()
