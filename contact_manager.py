import os

CONTACTS_FILE = "contacts.txt"

def load_contacts():
    contacts = []
    if os.path.exists(CONTACTS_FILE):
        with open(CONTACTS_FILE, "r") as file:
            for line in file:
                name, phone, email = line.strip().split(",")
                contacts.append({"name": name, "phone": phone, "email": email})
    return contacts


def save_contacts(contacts):
    with open(CONTACTS_FILE, "w") as file:
        for contact in contacts:
            file.write(f"{contact['name']},{contact['phone']},{contact['email']}\n")


def add_contact():
    name = input("Enter Name: ")
    phone = input("Enter Phone Number: ")
    email = input("Enter Email Address: ")

    contacts = load_contacts()
    contacts.append({"name": name, "phone": phone, "email": email})
    save_contacts(contacts)

    print("✅ Contact added successfully!")


def view_contacts():
    contacts = load_contacts()
    if not contacts:
        print("No contacts found.")
        return

    print("\n--- Contact List ---")
    for index, contact in enumerate(contacts, start=1):
        print(f"{index}. {contact['name']} - {contact['phone']} - {contact['email']}")
    print()


def edit_contact():
    contacts = load_contacts()
    view_contacts()

    if not contacts:
        return

    try:
        index = int(input("Enter contact number to edit: ")) - 1
        if index < 0 or index >= len(contacts):
            print("Invalid selection.")
            return

        print("Leave empty if you don't want to change value.")

        new_name = input(f"New Name ({contacts[index]['name']}): ") or contacts[index]['name']
        new_phone = input(f"New Phone ({contacts[index]['phone']}): ") or contacts[index]['phone']
        new_email = input(f"New Email ({contacts[index]['email']}): ") or contacts[index]['email']

        contacts[index] = {"name": new_name, "phone": new_phone, "email": new_email}
        save_contacts(contacts)

        print("✅ Contact updated successfully!")
    except ValueError:
        print("Invalid input.")


def delete_contact():
    contacts = load_contacts()
    view_contacts()

    if not contacts:
        return

    try:
        index = int(input("Enter contact number to delete: ")) - 1
        if index < 0 or index >= len(contacts):
            print("Invalid selection.")
            return

        contacts.pop(index)
        save_contacts(contacts)

        print("🗑️ Contact deleted successfully!")
    except ValueError:
        print("Invalid input.")


def main():
    while True:
        print("""
====== Contact Management System ======
1. Add Contact
2. View Contacts
3. Edit Contact
4. Delete Contact
5. Exit
        """)

        choice = input("Enter your choice: ")

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            edit_contact()
        elif choice == "4":
            delete_contact()
        elif choice == "5":
            print("Exiting program...")
            break
        else:
            print("❌ Invalid choice. Try again.")


if __name__ == "__main__":
    main()
