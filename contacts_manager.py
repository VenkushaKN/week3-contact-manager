
import json
import os

FILE_NAME = "contacts_data.json"

# ---------------- FILE HANDLING ----------------

def load_contacts():
    if not os.path.exists(FILE_NAME):
        return {}

    with open(FILE_NAME, "r") as file:
        return json.load(file)


def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)


# ---------------- VALIDATION ----------------

def validate_phone(phone):
    phone = phone.strip()
    return phone.isdigit() and len(phone) == 10


# ---------------- ADD CONTACT ----------------

def add_contact(contacts):
    name = input("Enter name: ").strip()

    if name in contacts:
        print("Contact already exists!")
        return

    phone = input("Enter 10 digit phone number: ")

    if not validate_phone(phone):
        print("Invalid phone number!")
        return

    email = input("Enter email (optional): ").strip()

    contacts[name] = {
        "phone": phone,
        "email": email
    }

    save_contacts(contacts)
    print("Contact added successfully!")


# ---------------- SEARCH ----------------

def search_contact(contacts):
    search = input("Enter name to search: ").lower()

    found = False
    for name in contacts:
        if search in name.lower():
            print("\nName:", name)
            print("Phone:", contacts[name]["phone"])
            print("Email:", contacts[name]["email"])
            found = True

    if not found:
        print("No contact found.")


# ---------------- UPDATE ----------------

def update_contact(contacts):
    name = input("Enter contact name to update: ")

    if name not in contacts:
        print("Contact not found.")
        return

    phone = input("Enter new phone: ")
    email = input("Enter new email: ")

    if validate_phone(phone):
        contacts[name]["phone"] = phone
    else:
        print("Invalid phone! Not updated.")

    contacts[name]["email"] = email

    save_contacts(contacts)
    print("Contact updated.")


# ---------------- DELETE ----------------

def delete_contact(contacts):
    name = input("Enter name to delete: ")

    if name in contacts:
        confirm = input("Are you sure? (y/n): ")
        if confirm.lower() == "y":
            del contacts[name]
            save_contacts(contacts)
            print("Deleted successfully!")
    else:
        print("Contact not found.")


# ---------------- DISPLAY ALL ----------------

def display_contacts(contacts):
    if not contacts:
        print("No contacts saved.")
        return

    print("\n--- ALL CONTACTS ---")
    for name, info in contacts.items():
        print("\nName:", name)
        print("Phone:", info["phone"])
        print("Email:", info["email"])


# ---------------- MENU ----------------

def menu():
    contacts = load_contacts()

    while True:
        print("\n===== CONTACT MANAGEMENT SYSTEM =====")
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. Update Contact")
        print("4. Delete Contact")
        print("5. View All Contacts")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            search_contact(contacts)
        elif choice == "3":
            update_contact(contacts)
        elif choice == "4":
            delete_contact(contacts)
        elif choice == "5":
            display_contacts(contacts)
        elif choice == "6":
            save_contacts(contacts)
            print("Thank you for using program!")
            break
        else:
            print("Invalid choice!")


# Run program
menu()

