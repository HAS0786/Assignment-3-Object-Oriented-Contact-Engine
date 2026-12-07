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
    def get_all_contacts(self):
        return self.contacts
    
    # read (get) contact via ID
    def get_contact_by_id(self, contact_id):
        for contact in self.contacts:
            if contact.id == contact_id:
                return contact
        return None
    
    # Update Contact
    def update_contact(self, contact_id, new_name,new_phone):
        contact = self.get_contact_by_id(contact_id)
        if contact is not None: 
            contact.name = new_name
            contact.phone_number = new_phone
            return True
        else:
            return False 
        
    # Delete Contact
    def delete_contact(self, contact_id):
        contact = self.get_contact_by_id(contact_id)
        if contact is not None:
            self.contacts.remove(contact)
            return True
        else:
            return False