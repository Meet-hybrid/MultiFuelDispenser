"""
Quick Usage Example - Multi-Fuel Dispenser System
Demonstrates basic functionality of the MFDS
"""

from mfds import Fuel, Dispenser, FuelAttendant


def main():
    print("""
          =======================================================================
          ===============MULTI-FUEL DISPENSER SYSTEM - QUICK DEMO
          =======================================================================
          """)
    
    # Step 1: Create a dispenser and attendant
    print("\n Step 1: Setting up the system...")
    dispenser = Dispenser()
    attendant = FuelAttendant("Sarah Johnson", dispenser)
    print(f" Fuel Attendant '{attendant.full_name}' is ready!")
    
    # Step 2: Add fuels
    print("\n Step 2: Adding fuel types...")
    petrol = Fuel("Petrol", 617.50, 5000)
    diesel = Fuel("Diesel", 850.00, 4000)
    kerosene = Fuel("Kerosene", 450.00, 3000)
    
    attendant.add_fuel(petrol)
    attendant.add_fuel(diesel)
    attendant.add_fuel(kerosene)
    print(" Added Petrol, Diesel, and Kerosene")
    
    # Step 3: Display available fuels
    print("\n Step 3: Displaying available fuels...")
    print("-" * 70)
    for fuel in attendant.get_available_fuels().values():
        print(f"  {fuel}")
    print("-" * 70)
    
    # Step 4: Dispense by liters
    print("\n Step 4: Dispensing 25 liters of Petrol...")
    transaction1 = attendant.dispense_by_liters("Petrol", 25)
    print(transaction1.generate_receipt())
    
    # Step 5: Dispense by amount
    print("\n Step 5: Dispensing ₦10,000 worth of Diesel...")
    transaction2 = attendant.dispense_by_amount("Diesel", 10000)
    print(transaction2.generate_receipt())
    
    # Step 6: Update fuel price
    print("\n Step 6: Updating Petrol price to ₦650.00/L...")
    attendant.update_fuel_price("Petrol", 650.00)
    print(" Price updated successfully!")
    
    # Step 7: Restock fuel
    print("\n Step 7: Restocking Kerosene with 1000 liters...")
    attendant.restock_fuel("Kerosene", 1000)
    print(" Kerosene restocked successfully!")
    
    # Step 8: Dispense more fuel with new price
    print("\n Step 8: Dispensing 30 liters of Petrol at new price...")
    transaction3 = attendant.dispense_by_liters("Petrol", 30)
    print(transaction3.generate_receipt())
    
    # Step 9: Display updated fuel status
    print("\n Step 9: Current fuel status...")
    print("-" * 70)
    for fuel in attendant.get_available_fuels().values():
        print(f"  {fuel}")
    print("-" * 70)
    
    # Step 10: Show all transactions
    print("\n Step 10: Transaction History...")
    print(attendant.show_all_transactions())
    
    # Summary
    print("\n" + "=" * 70)
    print(" " * 25 + "DEMO COMPLETED")
    print("=" * 70)
    print(f"\n Summary:")
    print(f"  • Total Transactions: {len(attendant.transactions)}")
    print(f"  • Fuels Available: {len(attendant.get_available_fuels())}")
    print(f"  • Attendant: {attendant.full_name}")
    print("\n" + "=" * 70 + "\n")


    main()
