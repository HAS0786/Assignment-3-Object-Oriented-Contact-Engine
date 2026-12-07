from models.contact import Contact
from service.phone_utils import normalize_phone

class ContactManager:
    def __init__(self):
        self.contacts = []
    
    # Add the Contact in List
    def add_contact(self, contact):
        if isinstance(contact, Contact):        
                contact.phone_number = normalize_phone(contact.phone_number)
                
                for existing_contact in self.contacts:
                    if existing_contact.phone_number == contact.phone_number:
                        raise ValueError("Phone number already exists in the contact list.")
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
        if contact is None:
            return False
        else: 
            new_phone = normalize_phone(new_phone)
            for existing_contact in self.contacts:
                if existing_contact.id != contact_id:
                    if existing_contact.phone_number == new_phone:
                    raise ValueError("Phone number already exists in the contact list.")
            
            contact.name = new_name
            contact.phone_number = new_phone
            return True
        
    # Delete Contact
    def delete_contact(self, contact_id):
        contact = self.get_contact_by_id(contact_id)
        if contact is not None:
            self.contacts.remove(contact)
            return True
        else:
            return False
        
    def search_contacts(self,query):
        matching_contacts = []
        query = query.lower()
        for contact in self.contacts:
            if query in contact.name.lower() or query in contact.phone_number:
                matching_contacts.append(contact)
        return matching_contacts
    