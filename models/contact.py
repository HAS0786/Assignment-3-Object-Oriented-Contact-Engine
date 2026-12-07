class Contact:
    def __init__(self, id, name, phone_number):
        self.id = id
        self.name = name
        self.phone_number = phone_number
        
    # String representation of the Contact object
    def __str__(self):
        return f"ID: {self.id}, Name: {self.name}, Phone: {self.phone_number}"
    
    
    