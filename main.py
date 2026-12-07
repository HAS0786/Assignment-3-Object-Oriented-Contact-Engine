from models.contact import Contact
from service.contact_manager import ContactManager

manager = ContactManager()

contact1 = Contact(1, "John Doe", "1234567890")
contact2 = Contact(2,"Hasnat","0987654321")


manager.add_contact(contact1)
manager.add_contact(contact2)
# manager.add_contact("Ali")

allContact = manager.get_all_contact()

for contact in allContact:
    print(contact)

getcontact = manager.get_contact_by_id(1)

print(getcontact)

