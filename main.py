from models.contact import Contact
from service.contact_manager import ContactManager
from storage.csv_storage import CSVStorage

manager = ContactManager()
storage = CSVStorage()

FILENAME = "contacts.csv"

# Load previously saved contacts
manager.contacts = storage.load_contacts(FILENAME)
manager.rebuild_indexes() 


def show_menu():
    print("\n========== CONTACT MANAGEMENT SYSTEM ==========")
    print("1. Add Contact")
    print("2. View All Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")


while True:
    show_menu()
    choice = input("Enter your choice: ").strip()

    try:
        if choice == "1":
            name = input("Enter name: (Hasnat Ahmad) ")
            phone = input("Enter phone number: (+923071234567) ")
            # Implement Dynamic ID generation based on existing contacts
            next_id = max(
                (contact.id for contact in manager.contacts),
                default=0
            ) + 1

            contact = Contact(next_id, name, phone)
            manager.add_contact(contact)

            storage.save_contacts(manager.contacts, FILENAME)
            print("Contact added successfully!")

        elif choice == "2":
            contacts = manager.get_all_contacts()

            if not contacts:
                print("No contacts found.")
            else:
                for contact in contacts:
                    print(contact)

        elif choice == "3":
            query = input("Enter name or phone to search: ")
            results = manager.search_contacts(query)

            if results:
                for contact in results:
                    print(contact)
            else:
                print("No matching contacts found.")

        elif choice == "4":
            contact_id = int(input("Enter contact ID: "))
            name = input("Enter new name: (Ali Ahmad) ")
            phone = input("Enter new phone number: (+923071234567) ")

            if manager.update_contact(contact_id, name, phone):
                storage.save_contacts(manager.contacts, FILENAME)
                print("Contact updated successfully!")
            else:
                print("Contact not found.")

        elif choice == "5":
            contact_id = int(input("Enter contact ID: "))

            if manager.delete_contact(contact_id):
                storage.save_contacts(manager.contacts, FILENAME)
                print("Contact deleted successfully!")
            else:
                print("Contact not found.")

        elif choice == "6":
            print("Thank you for using Contact Management System!")
            break

        else:
            print("Invalid choice. Please select 1-6.")

    except (ValueError, TypeError) as error:
        print(f"Error: {error}")
