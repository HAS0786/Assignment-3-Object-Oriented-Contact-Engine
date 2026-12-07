from models.contact import Contact
from service.contact_manager import ContactManager

manager = ContactManager()

contact1 = Contact(1, "John Doe", "1234567890")
contact2 = Contact(2,"Hasnat","0987654321")


manager.add_contact(contact1)
manager.add_contact(contact2)
# manager.add_contact("Ali")

allContact = manager.get_all_contacts()

for contact in allContact:
    print(contact)

getcontact = manager.get_contact_by_id(1)

print(getcontact)


updateContact = manager.update_contact(2, "Ali","324233333324")

# check updated Contacts
# allContact = manager.get_all_contacts()

# for contact in allContact:
#     print(contact)
    
    
deleteContact = manager.delete_contact(1)
print(manager.get_contact_by_id(1))



