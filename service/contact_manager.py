
from models.contact import Contact
from service.phone_utils import normalize_phone


class ContactManager:

    def __init__(self):
        self.contacts = [] # Contact List
        self.contact_lookup = {} # Contact ID => Contact object
        self.search_index = {} # Searchable word/number => Set of Contact IDs
    # Create search index entries
    def _add_to_search_index(self, contact):
        searchable_items = contact.name.lower().split()

        # International phone format without +
        searchable_items.append(contact.phone_number.replace("+", ""))

        # Pakistani local phone format: 0307...
        if contact.phone_number.startswith("+92"):
            local_phone = "0" + contact.phone_number[3:]
            searchable_items.append(local_phone)

        for item in searchable_items:
            if item not in self.search_index:
                self.search_index[item] = set()

            self.search_index[item].add(contact.id)

    # Remove old search index entries
    def _remove_from_search_index(self, contact):
        searchable_items = contact.name.lower().split()
        searchable_items.append(contact.phone_number.replace("+", ""))

        if contact.phone_number.startswith("+92"):
            local_phone = "0" + contact.phone_number[3:]
            searchable_items.append(local_phone)

        for item in searchable_items:
            if item in self.search_index:
                self.search_index[item].discard(contact.id)

                if not self.search_index[item]:
                    del self.search_index[item]

    # Rebuild indexes after CSV loading
    def rebuild_indexes(self):
        self.contact_lookup.clear()
        self.search_index.clear()

        for contact in self.contacts:
            self.contact_lookup[contact.id] = contact
            self._add_to_search_index(contact)

    # Create
    def add_contact(self, contact):
        if not isinstance(contact, Contact):
            raise TypeError("Expected a Contact object")

        contact.phone_number = normalize_phone(contact.phone_number)

        if contact.id in self.contact_lookup:
            raise ValueError("Contact ID already exists.")

        for existing_contact in self.contacts:
            if existing_contact.phone_number == contact.phone_number:
                raise ValueError("Phone number already exists.")

        self.contacts.append(contact)
        self.contact_lookup[contact.id] = contact
        self._add_to_search_index(contact)

    # Read all
    def get_all_contacts(self):
        return self.contacts

    # Read by ID
    def get_contact_by_id(self, contact_id):
        return self.contact_lookup.get(contact_id)

    # Update
    def update_contact(self, contact_id, new_name, new_phone):
        contact = self.get_contact_by_id(contact_id)

        if contact is None:
            return False

        new_phone = normalize_phone(new_phone)

        for existing_contact in self.contacts:
            if existing_contact.id != contact_id:
                if existing_contact.phone_number == new_phone:
                    raise ValueError("Phone number already exists.")

        self._remove_from_search_index(contact)

        contact.name = new_name
        contact.phone_number = new_phone

        self._add_to_search_index(contact)

        return True

    # Delete
    def delete_contact(self, contact_id):
        contact = self.get_contact_by_id(contact_id)

        if contact is None:
            return False

        self._remove_from_search_index(contact)

        self.contacts.remove(contact)
        del self.contact_lookup[contact_id]

        return True

    # Search
    def search_contacts(self, query):
        query = query.lower().strip().replace("+", "")
        if not query:
            return []
        
        matching_ids = set()

        for item, contact_ids in self.search_index.items():
            if query in item:
                matching_ids.update(contact_ids)

        return [
            self.contact_lookup[contact_id]
            for contact_id in sorted(matching_ids)
        ]
