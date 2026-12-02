import os
import json
from pathlib import Path
import time
import math
from datetime import datetime

from colorama import init, Fore, Style

# Enable colors (autoreset=True also makes colors work on Windows terminals)
init(autoreset=True)

# Color palette: calm and minimal, color is only used where it carries meaning
C_LINE = Fore.LIGHTBLACK_EX            # borders and separators (subtle gray)
C_BRAND = Fore.CYAN                    # brand name and menu numbers (the only accent color)
C_TITLE = Style.BRIGHT + Fore.WHITE    # titles and table headers
C_LABEL = Fore.WHITE                   # normal text and labels
C_VALUE = Style.BRIGHT + Fore.WHITE    # numbers and values
C_OK = Fore.GREEN                      # money in, success messages
C_ERR = Fore.RED                       # money out, errors
C_WARN = Fore.YELLOW                   # notices
RESET = Style.RESET_ALL

# App info
app_name = "TyciannBank"
version = "v1.0.0"

# Data files are stored in the user's home directory so the path works on every PC
DATA_DIR = Path.home() / "TyciannBank"
USER_FILE = DATA_DIR / "user_details.json"
TX_FILE = DATA_DIR / "transaction_history.json"

# Width of every screen (change this one number to resize all menus)
WIDTH = 53


def print_line():
    # Thin horizontal separator
    print(f"{C_LINE}{'─' * WIDTH}{RESET}")


def print_header(title):
    # Screen header: brand name on the left, screen title on the right
    print_line()
    print(f" {C_BRAND}{app_name}{RESET}{C_TITLE}{title:>{WIDTH - len(app_name) - 2}}{RESET} ")
    print_line()


def print_row(label, value, value_color=C_VALUE):
    # Label on the left, value aligned to the right edge (value must be a string)
    label_w = WIDTH // 2
    print(f" {C_LABEL}{label:<{label_w}}{RESET}{value_color}{value:>{WIDTH - label_w - 2}}{RESET} ")


def print_msg(label, text, color):
    # Status message such as "Error  Please enter a number."
    print(f"\n {color}{label}{RESET}  {C_LABEL}{text}{RESET}")


class BankApp:
    def __init__(self):
        # Holds the logged-in user's data (filled in by login_signup_menu)
        self.user = None

    def login_signup_menu(self):
        # No account file found -> sign up flow
        if not USER_FILE.exists():
            os.system("cls" if os.name == "nt" else "clear")
            print_header("Sign Up")
            print_msg("Notice", "Can't find your account, you need to sign up.", C_WARN)
            time.sleep(2)
            DATA_DIR.mkdir(parents=True, exist_ok=True)

            os.system("cls" if os.name == "nt" else "clear")
            print_header("Sign Up")
            firstname = input(f" {C_LABEL}First Name: {RESET}")
            os.system("cls" if os.name == "nt" else "clear")
            print_header("Sign Up")
            surname = input(f" {C_LABEL}Surname: {RESET}")
            os.system("cls" if os.name == "nt" else "clear")
            print_header("Sign Up")
            pin = input(f" {C_LABEL}Choose a 4-digit pin: {RESET}")

            # Keep asking until the pin is exactly 4 digits
            while not (pin.isdigit() and len(pin) == 4):
                print_msg("Error", "Pin must be exactly 4 digits.", C_ERR)
                time.sleep(2)  # give the user time to read the error
                os.system("cls" if os.name == "nt" else "clear")
                print_header("Sign Up")
                pin = input(f" {C_LABEL}Choose a 4-digit pin: {RESET}")

            self.user = {
                "name": firstname,
                "surname": surname,
                "pin": pin,
                "balance": 0.0
            }

            # Save user details
            with open(USER_FILE, "w", encoding="utf-8") as f:
                json.dump(self.user, f, ensure_ascii=False, indent=4)

            # Create an empty transaction history
            with open(TX_FILE, "w", encoding="utf-8") as f:
                json.dump([], f)

            os.system("cls" if os.name == "nt" else "clear")
            print_header("Sign Up")
            print_msg("Success", f"Account created! Welcome {firstname}", C_OK)
            time.sleep(2)  # show the message before clearing
            os.system("cls" if os.name == "nt" else "clear")
            print_header("Sign Up")
            print_msg("Notice", "Opening Main Menu...", C_WARN)
            time.sleep(2)
            os.system("cls" if os.name == "nt" else "clear")
            return self.main_menu()

        # Account file exists -> login flow
        else:
            with open(USER_FILE, "r", encoding="utf-8") as f:
                self.user = json.load(f)

            os.system("cls" if os.name == "nt" else "clear")
            print_header("Sign In")
            print_msg("Success", "Account Found!", C_OK)
            time.sleep(2)

            # Give the user 3 tries to enter the correct pin
            pin_times = 3
            while pin_times > 0:
                os.system("cls" if os.name == "nt" else "clear")
                print_header("Sign In")
                print_row("Welcome", self.user["name"])
                print_line()
                ask_pin = input(f" {C_LABEL}Enter your pin: {RESET}")
                if ask_pin == self.user["pin"]:
                    os.system("cls" if os.name == "nt" else "clear")
                    return self.main_menu()
                pin_times -= 1
                print_msg("Error", f"Wrong pin, try again. ({pin_times} tries left)", C_ERR)
                time.sleep(2)

            os.system("cls" if os.name == "nt" else "clear")
            print_header("Sign In")
            print_msg("Error", "Too many tries.", C_ERR)
            time.sleep(2)

    def deposit(self):
        # Loop until the user enters a valid amount
        while True:
            # Clear the screen on every attempt so old error messages don't pile up
            os.system("cls" if os.name == "nt" else "clear")

            # Menu header
            print_header("Deposit")
            print_row("Available balance", f"{self.user['balance']:,.2f}")
            print_line()

            try:
                deposit_amount = float(input(f" {C_LABEL}Amount to deposit: {RESET}"))
            except ValueError:
                # Input was not a number
                print_msg("Error", "Please enter a number.", C_ERR)
                time.sleep(2)
                continue

            # Reject nan/inf, zero and negative amounts
            if not math.isfinite(deposit_amount) or deposit_amount <= 0:
                print_msg("Error", "Enter a valid positive amount.", C_ERR)
                time.sleep(2)
                continue

            # Valid amount, leave the loop
            break

        # Update the balance in memory (rounded to 2 decimals to avoid float errors)
        self.user["balance"] = round(self.user["balance"] + deposit_amount, 2)

        # Save the user details
        with open(USER_FILE, "w", encoding="utf-8") as f:
            json.dump(self.user, f, ensure_ascii=False, indent=4)

        # Take the time once so the receipt and the log show the same value
        now = datetime.now()

        # Read the history, add the new record, write it back
        with open(TX_FILE, "r", encoding="utf-8") as f:
            transactions = json.load(f)
        transactions.append({
            "type": "deposit",
            "amount": deposit_amount,
            "balance_after": self.user["balance"],
            "date": now.strftime("%Y-%m-%d %H:%M:%S")
        })
        with open(TX_FILE, "w", encoding="utf-8") as f:
            json.dump(transactions, f, ensure_ascii=False, indent=4)

        # Receipt screen (shown only after everything is saved)
        os.system("cls" if os.name == "nt" else "clear")
        print_header("Deposit")
        print_msg("Success", "Your deposit was completed.", C_OK)
        print()
        print_line()
        print_row("Date", now.strftime("%d-%m-%Y %H:%M"))
        print_row("Amount deposited", f"+{deposit_amount:,.2f}", C_OK)
        print_line()
        print_row("New balance", f"{self.user['balance']:,.2f}")
        print_line()

        input(f"\n {C_LABEL}Press ENTER to return{RESET}")
        os.system("cls" if os.name == "nt" else "clear")

    def withdraw(self):
        os.system("cls" if os.name == "nt" else "clear")

        # Menu header
        print_header("Withdraw")
        print_row("Available balance", f"{self.user['balance']:,.2f}")
        print_line()

        # Placeholder until the withdraw logic is written
        print_msg("Notice", "Processing...", C_WARN)

        input(f"\n {C_LABEL}Press ENTER to return{RESET}")  # without this the menu is cleared instantly
        os.system("cls" if os.name == "nt" else "clear")

    def view_account_details(self):
        # Column widths (used for both the header and the rows so they line up)
        # 8 + 10 + 12 + 12 + 9 (three " │ " separators) = 51, plus 1 space margin on each side = WIDTH
        time_w = 8
        type_w = 10
        amount_w = 12
        balance_w = 12

        # Vertical separator between the columns
        sep = f" {C_LINE}│{RESET} "

        os.system("cls" if os.name == "nt" else "clear")
        print_header("Account Details")

        # Account summary
        print_row("Account holder", f"{self.user['name']} {self.user['surname']}")
        print_row("Available balance", f"{self.user['balance']:,.2f}")
        print_line()

        # Read the transaction history
        with open(TX_FILE, "r", encoding="utf-8") as f:
            transactions = json.load(f)

        # Nothing to show yet
        if not transactions:
            print_msg("Notice", "No transactions yet.", C_WARN)
            input(f"\n {C_LABEL}Press ENTER to return{RESET}")
            os.system("cls" if os.name == "nt" else "clear")
            return

        # Remembers the last date we printed, so we only print a new title on a new day
        last_date = None

        for tx in transactions:
            # Split "2026-12-02 23:58:39" into the day and the clock time
            day, clock = tx["date"].split(" ")

            # New day -> print the date title and a fresh table header
            if day != last_date:
                # Convert "2026-12-02" to "02-12-2026" only for display (the saved format stays the same)
                pretty_day = datetime.strptime(day, "%Y-%m-%d").strftime("%d-%m-%Y")
                print(f"\n {C_TITLE}{pretty_day}{RESET}")
                print(
                    f" {C_LABEL}{'Time':<{time_w}}{RESET}{sep}"
                    f"{C_LABEL}{'Type':<{type_w}}{RESET}{sep}"
                    f"{C_LABEL}{'Amount':>{amount_w}}{RESET}{sep}"
                    f"{C_LABEL}{'Balance':>{balance_w}}{RESET}"
                )
                print_line()
                last_date = day  # update the memory, otherwise the title repeats every row

            # Money in is green, money out (withdraw) is red
            amount_color = C_OK if tx["type"] == "deposit" else C_ERR

            # Print the transaction row with the same widths as the header
            # (colors sit outside the padded fields so the columns stay aligned)
            print(
                f" {C_LABEL}{clock:<{time_w}}{RESET}{sep}"
                f"{C_LABEL}{tx['type'].capitalize():<{type_w}}{RESET}{sep}"
                f"{amount_color}{tx['amount']:>{amount_w},.2f}{RESET}{sep}"
                f"{C_VALUE}{tx['balance_after']:>{balance_w},.2f}{RESET}"
            )

        print_line()
        input(f"\n {C_LABEL}Press ENTER to return{RESET}")
        os.system("cls" if os.name == "nt" else "clear")

    def main_menu(self):
        while True:
            # Menu header with the account holder
            print_header("Main Menu")
            print_row("Account holder", f"{self.user['name']} {self.user['surname']}")
            print_line()

            # Menu options
            print(f" {C_BRAND}[1]{RESET}  {C_LABEL}Deposit{RESET}")
            print(f" {C_BRAND}[2]{RESET}  {C_LABEL}Withdraw{RESET}")
            print(f" {C_BRAND}[3]{RESET}  {C_LABEL}View Account Details{RESET}")
            print(f" {C_BRAND}[4]{RESET}  {C_LABEL}Exit{RESET}")
            print_line()

            # Make sure the input is a number so the app doesn't crash
            try:
                des = int(input(f" {C_LABEL}Your Choice Here: {RESET}"))
            except ValueError:
                des = 0

            if des == 1:
                self.deposit()
            elif des == 2:
                self.withdraw()
            elif des == 3:
                self.view_account_details()
            elif des == 4:
                os.system("cls" if os.name == "nt" else "clear")
                print_header("Sign Out")
                # Print the message without a newline so the dots appear on the same line
                print(f"\n {C_LABEL}Exiting, Have a good day {self.user['name']}", end="", flush=True)

                # Add one dot every 0.5 seconds
                for _ in range(3):
                    time.sleep(0.5)
                    print(".", end="", flush=True)  # flush=True shows the dot immediately

                time.sleep(0.5)
                print(RESET)  # reset the color and move to the next line
                break
            else:
                print_msg("Error", "Choose an Accepted Action...", C_ERR)
                time.sleep(2)
                os.system("cls" if os.name == "nt" else "clear")


# Startup screen
os.system("cls" if os.name == "nt" else "clear")
print_header(version)
print(f"\n {C_LABEL}Welcome, Checking your Account...{RESET}")
time.sleep(5)
os.system("cls" if os.name == "nt" else "clear")

# Create an instance of the class, then start with login/signup
bank_app = BankApp()
bank_app.login_signup_menu()