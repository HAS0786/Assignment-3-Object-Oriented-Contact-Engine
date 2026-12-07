from models.contact import Contact
class ContactManager:
    def __init__(self):
        self.contacts = []
    
    # Add the Contact in List
    def add_contact(self, contact):
        if isinstance(contact, Contact):        
                self.contacts.append(contact)
        else:
            raise TypeError("Expected a Contact object")
        
    # read all Contact
    def get_all_contact(self):
        return self.contacts
    
    