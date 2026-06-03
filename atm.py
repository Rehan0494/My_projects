#!/usr/bin/env python3
"""
Simple ATM (Automated Teller Machine) Simulation
"""

import os
import time
from typing import Dict, Tuple

class ATM:
    def __init__(self):
        # Sample user database: {account_number: (pin, balance)}
        self.users: Dict[str, Tuple[str, float]] = {
            "1001": ("1234", 5000.00),
            "1002": ("5678", 3000.00),
            "1003": ("9012", 7500.00),
        }
        self.current_user = None
        self.current_account = None
        
    def clear_screen(self):
        """Clear the console screen"""
        os.system('clear' if os.name == 'posix' else 'cls')
    
    def display_welcome(self):
        """Display welcome message"""
        self.clear_screen()
        print("=" * 50)
        print(" " * 12 + "WELCOME TO ATM")
        print("=" * 50)
        print()
    
    def login(self) -> bool:
        """Handle user login"""
        self.display_welcome()
        
        max_attempts = 3
        attempts = 0
        
        while attempts < max_attempts:
            account = input("Enter Account Number: ").strip()
            
            if account not in self.users:
                print("❌ Account not found!")
                attempts += 1
                print(f"Attempts remaining: {max_attempts - attempts}\n")
                continue
            
            pin = input("Enter PIN: ").strip()
            
            if self.users[account][0] != pin:
                print("❌ Invalid PIN!")
                attempts += 1
                print(f"Attempts remaining: {max_attempts - attempts}\n")
                continue
            
            self.current_user = account
            self.current_account = account
            print("✅ Login successful!\n")
            time.sleep(1)
            return True
        
        print("❌ Maximum attempts exceeded. Card blocked!")
        return False
    
    def get_balance(self) -> float:
        """Get current balance"""
        return self.users[self.current_account][1]
    
    def set_balance(self, amount: float):
        """Update balance"""
        pin = self.users[self.current_account][0]
        self.users[self.current_account] = (pin, amount)
    
    def check_balance(self):
        """Display account balance"""
        balance = self.get_balance()
        self.clear_screen()
        print("=" * 50)
        print("CHECK BALANCE")
        print("=" * 50)
        print(f"Account: {self.current_account}")
        print(f"Balance: ${balance:.2f}\n")
        input("Press Enter to continue...")
    
    def withdraw(self):
        """Handle withdrawal"""
        self.clear_screen()
        print("=" * 50)
        print("WITHDRAW CASH")
        print("=" * 50)
        
        current_balance = self.get_balance()
        print(f"Current Balance: ${current_balance:.2f}\n")
        
        try:
            amount = float(input("Enter amount to withdraw: $"))
            
            if amount <= 0:
                print("❌ Amount must be positive!\n")
                input("Press Enter to continue...")
                return
            
            if amount > current_balance:
                print("❌ Insufficient funds!\n")
                input("Press Enter to continue...")
                return
            
            # Check for ATM denominations
            if amount % 10 != 0:
                print("❌ Amount must be in multiples of $10!\n")
                input("Press Enter to continue...")
                return
            
            

            new_balance = current_balance - amount
            self.set_balance(new_balance)
            
            self.clear_screen()
            print("=" * 50)
            print("TRANSACTION SUCCESSFUL")
            print("=" * 50)
            print(f"Withdrawn: ${amount:.2f}")
            print(f"New Balance: ${new_balance:.2f}")
            print("\n💵 Please take your cash\n")
            input("Press Enter to continue...")
            
        except ValueError:
            print("❌ Invalid amount!\n")
            input("Press Enter to continue...")
    
    def deposit(self):
        """Handle deposit"""
        self.clear_screen()
        print("=" * 50)
        print("DEPOSIT CASH")
        print("=" * 50)
        
        current_balance = self.get_balance()
        print(f"Current Balance: ${current_balance:.2f}\n")
        
        try:
            amount = float(input("Enter amount to deposit: $"))
            
            if amount <= 0:
                print("❌ Amount must be positive!\n")
                input("Press Enter to continue...")
                return
            
            new_balance = current_balance + amount
            self.set_balance(new_balance)
            
            self.clear_screen()
            print("=" * 50)
            print("DEPOSIT SUCCESSFUL")
            print("=" * 50)
            print(f"Deposited: ${amount:.2f}")
            print(f"New Balance: ${new_balance:.2f}\n")
            input("Press Enter to continue...")
            
        except ValueError:
            print("❌ Invalid amount!\n")
            input("Press Enter to continue...")
    
    def change_pin(self):
        """Handle PIN change"""
        self.clear_screen()
        print("=" * 50)
        print("CHANGE PIN")
        print("=" * 50)
        
        current_pin = input("Enter current PIN: ").strip()
        
        if current_pin != self.users[self.current_account][0]:
            print("❌ Incorrect PIN!\n")
            input("Press Enter to continue...")
            return
        
        while True:
            new_pin = input("Enter new PIN (4 digits): ").strip()
            
            if len(new_pin) != 4 or not new_pin.isdigit():
                print("❌ PIN must be 4 digits!\n")
                continue
            
            confirm_pin = input("Confirm new PIN: ").strip()
            
            if new_pin != confirm_pin:
                print("❌ PINs don't match!\n")
                continue
            
            balance = self.get_balance()
            self.users[self.current_account] = (new_pin, balance)
            print("✅ PIN changed successfully!\n")
            input("Press Enter to continue...")
            break
    
    def display_menu(self):
        """Display main menu"""
        self.clear_screen()
        print("=" * 50)
        print(f"ACCOUNT: {self.current_account}")
        print("=" * 50)
        print("1. Check Balance")
        print("2. Withdraw Cash")
        print("3. Deposit Cash")
        print("4. Change PIN")
        print("5. Exit")
        print("=" * 50)
    
    def run(self):
        """Main ATM program loop"""
        if not self.login():
            return
        
        while True:
            self.display_menu()
            choice = input("Select an option (1-5): ").strip()
            
            if choice == "1":
                self.check_balance()
            elif choice == "2":
                self.withdraw()
            elif choice == "3":
                self.deposit()
            elif choice == "4":
                self.change_pin()
            elif choice == "5":
                self.clear_screen()
                print("=" * 50)
                print("Thank you for using our ATM!")
                print("Please take your card.")
                print("=" * 50)
                break
            else:
                print("❌ Invalid option! Please try again.\n")
                input("Press Enter to continue...")


def main():
    """Entry point"""
    atm = ATM()
    atm.run()


if __name__ == "__main__":
    main()
