from models.contact import Contact
from service.contact_manager import ContactManager

manager = ContactManager()

contact1 = Contact(1, "John Doe", "+923071234567")
contact2 = Contact(2, "Hasnat", "+923001234567")


manager.add_contact(contact1)
manager.add_contact(contact2)
# manager.add_contact("Ali")

allContact = manager.get_all_contacts()

for contact in allContact:
    print(contact)

getcontact = manager.get_contact_by_id(1)

print(getcontact)


updateContact = manager.update_contact(2, "Ali","+923071234577")

# check updated Contacts
# allContact = manager.get_all_contacts()

# for contact in allContact:
#     print(contact)
    
    
# deleteContact = manager.delete_contact(1)
# print(manager.get_contact_by_id(1))

from storage.csv_storage import CSVStorage

storage = CSVStorage()

contacts = [
    Contact(1, "Ali", "+923071234567"),
    Contact(2, "Ahmed", "+923001234567")
]

storage.save_contacts(contacts, "contacts.csv")

loaded_contacts = storage.load_contacts("contacts.csv")

for contact in loaded_contacts:
    print(contact)


