import json
import os

FILE = "contacts.json"

def load_contacts():
    if not os.path.exists(FILE):
        return []
    try:
        with open(FILE, "r") as f:
            data = json.load(f)
            if not isinstance(data, list):
                return []
            return data
    except:
        return []

def save_contacts(contacts):
    with open(FILE, "w") as f:
        json.dump(contacts, f, indent=4)

def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone: ")
    email = input("Enter email: ")
    contacts = load_contacts()
    contacts.append({"name": name, "phone": phone, "email": email})
    save_contacts(contacts)
    print("Contact added!")

def list_contacts():
    contacts = load_contacts()
    if not contacts:
        print("No contacts found!")
        return
    for i, c in enumerate(contacts, 1):
        print(f"{i}. {c['name']} - {c['phone']} - {c['email']}")

def search_contact():
    keyword = input("Enter name to search: ").lower()
    contacts = load_contacts()
    found = False
    for c in contacts:
        if keyword in c["name"].lower():
            print(f"{c['name']} - {c['phone']} - {c['email']}")
            found = True
    if not found:
        print("No contact found!")

def edit_contact():
    name = input("Enter name to edit: ").lower()
    contacts = load_contacts()
    for c in contacts:
        if name in c["name"].lower():
            print(f"Found: {c}")
            c["phone"] = input("Enter new phone: ")
            c["email"] = input("Enter new email: ")
            save_contacts(contacts)
            print("Contact updated!")
            return
    print("Contact not found!")

def delete_contact():
    name = input("Enter name to delete: ").lower()
    contacts = load_contacts()
    new_list = [c for c in contacts if name not in c["name"].lower()]
    if len(new_list) != len(contacts):
        save_contacts(new_list)
        print("Contact deleted!")
    else:
        print("Contact not found!")

while True:
    print("\n1. Add Contact")
    print("2. List Contacts")
    print("3. Search Contact")
    print("4. Edit Contact")
    print("5. Delete Contact")
    print("6. Exit")
    choice = input("Choose (1-6): ")

    if choice == "1":
        add_contact()
    elif choice == "2":
        list_contacts()
    elif choice == "3":
        search_contact()
    elif choice == "4":
        edit_contact()
    elif choice == "5":
        delete_contact()
    elif choice == "6":
        print("Bye!")
        break
    else:
        print("Invalid choice!")
