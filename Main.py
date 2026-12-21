"""
IT Support Assistant - Version 3.0
A beginner-friendly, menu-driven help-desk ticket manager.

Features:
- Create IT support tickets
- Validate ticket priority
- Save ticket history in a CSV file
- View all saved tickets
- Search tickets by ticket ID
- Change a ticket's status
- Provide basic password, software, and hardware guidance

This is a rule-based Python console application. It does not connect to
an AI model or automatically diagnose devices.
"""

import csv
import os
from datetime import datetime

FILE_NAME = "tickets.csv"
PRIORITIES = ("Low", "Medium", "High", "Critical")
STATUSES = ("Open", "In Progress", "Resolved", "Closed")
CATEGORIES = ("Password", "Software", "Hardware", "Network", "Other")


def ensure_ticket_file():
    """Create the CSV file with headings if it does not already exist."""
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow([
                "ticket_id", "created_at", "name", "category",
                "description", "priority", "status"
            ])


def next_ticket_id():
    """Return the next ticket number based on the saved CSV records."""
    ensure_ticket_file()
    highest_number = 0

    with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            ticket_id = row.get("ticket_id", "")
            if ticket_id.startswith("IT-"):
                try:
                    number = int(ticket_id[3:])
                    highest_number = max(highest_number, number)
                except ValueError:
                    pass

    return f"IT-{highest_number + 1:04d}"


def choose_from_list(prompt, options):
    """Ask until the user enters one of the displayed options."""
    while True:
        print(f"\n{prompt}")
        for number, option in enumerate(options, start=1):
            print(f"{number}. {option}")

        choice = input("Enter option number: ").strip()
        if choice.isdigit():
            index = int(choice) - 1
            if 0 <= index < len(options):
                return options[index]

        print("Invalid choice. Please select a listed option.")


def create_ticket():
    """Collect ticket details, validate priority, and save the ticket."""
    print("\n--- CREATE IT SUPPORT TICKET ---")
    name = input("Enter your name: ").strip()
    while not name:
        print("Name cannot be empty.")
        name = input("Enter your name: ").strip()

    category = choose_from_list("Select issue category:", CATEGORIES)

    description = input("Describe the issue: ").strip()
    while not description:
        print("Issue description cannot be empty.")
        description = input("Describe the issue: ").strip()

    priority = choose_from_list("Select ticket priority:", PRIORITIES)
    ticket_id = next_ticket_id()
    created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(FILE_NAME, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([
            ticket_id, created_at, name, category,
            description, priority, "Open"
        ])

    print("\nTicket created successfully.")
    print(f"Ticket ID: {ticket_id}")
    print("Status: Open")
    print(f"Saved in: {os.path.abspath(FILE_NAME)}")


def read_tickets():
    """Return all ticket records from the CSV file."""
    ensure_ticket_file()
    with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def display_ticket(ticket):
    """Print one ticket in a readable format."""
    print("-" * 45)
    print(f"Ticket ID : {ticket['ticket_id']}")
    print(f"Created   : {ticket['created_at']}")
    print(f"Name      : {ticket['name']}")
    print(f"Category  : {ticket['category']}")
    print(f"Issue     : {ticket['description']}")
    print(f"Priority  : {ticket['priority']}")
    print(f"Status    : {ticket['status']}")


def view_tickets():
    """Display all tickets currently stored in the CSV file."""
    tickets = read_tickets()
    print("\n--- TICKET HISTORY ---")
    if not tickets:
        print("No tickets found.")
        return

    for ticket in tickets:
        display_ticket(ticket)
    print("-" * 45)
    print(f"Total tickets: {len(tickets)}")


def search_ticket():
    """Find and display a ticket using its ticket ID."""
    target_id = input("Enter ticket ID (example: IT-0001): ").strip().upper()
    for ticket in read_tickets():
        if ticket["ticket_id"].upper() == target_id:
            display_ticket(ticket)
            return

    print("Ticket not found. Check the ticket ID and try again.")


def update_ticket_status():
    """Update the status of a selected ticket in the CSV file."""
    target_id = input("Enter ticket ID to update: ").strip().upper()
    tickets = read_tickets()

    for ticket in tickets:
        if ticket["ticket_id"].upper() == target_id:
            new_status = choose_from_list("Select new status:", STATUSES)
            ticket["status"] = new_status

            fieldnames = [
                "ticket_id", "created_at", "name", "category",
                "description", "priority", "status"
            ]
            with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
                writer = csv.DictWriter(file, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(tickets)

            print(f"{target_id} status updated to {new_status}.")
            return

    print("Ticket not found. No record was changed.")


def support_guidance():
    """Display basic self-help steps for common IT issues."""
    print("\n--- BASIC IT SUPPORT GUIDANCE ---")
    category = choose_from_list(
        "Choose a support topic:",
        ("Password reset", "Software installation", "Hardware troubleshooting")
    )

    if category == "Password reset":
        print("1. Open your organisation's official password portal.")
        print("2. Choose the password-reset option.")
        print("3. Complete the identity-verification process.")
        print("4. Follow the official reset instructions.")
        print("5. Contact authorised IT support if access is still unavailable.")
    elif category == "Software installation":
        print("1. Identify the software required.")
        print("2. Check your organisation's software policy.")
        print("3. Submit an installation request to IT if approval is required.")
        print("4. Install only from an approved source.")
    else:
        print("1. Check that the device is connected to power.")
        print("2. Restart the device if appropriate.")
        print("3. Check cables and connected peripherals.")
        print("4. Contact IT support if the problem continues.")


def show_menu():
    """Display the application's main menu."""
    print("\n" + "=" * 45)
    print("        IT SUPPORT ASSISTANT - V3.0")
    print("=" * 45)
    print("1. Create support ticket")
    print("2. View ticket history")
    print("3. Search ticket by ID")
    print("4. Update ticket status")
    print("5. Basic IT support guidance")
    print("6. Exit")


def main():
    """Run the application until the user chooses Exit."""
    ensure_ticket_file()

    while True:
        show_menu()
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            create_ticket()
        elif choice == "2":
            view_tickets()
        elif choice == "3":
            search_ticket()
        elif choice == "4":
            update_ticket_status()
        elif choice == "5":
            support_guidance()
        elif choice == "6":
            print("Thank you for using IT Support Assistant.")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()
    
