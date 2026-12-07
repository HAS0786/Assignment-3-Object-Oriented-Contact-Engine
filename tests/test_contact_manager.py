import pytest

from models.contact import Contact
from service.contact_manager import ContactManager


@pytest.fixture
def manager():
    return ContactManager()

def test_add_contact(manager):
    contact = Contact(1, "Hasnat Ahmad", "03071234567")

    manager.add_contact(contact)

    assert len(manager.contacts) == 1
    assert manager.contacts[0].name == "Hasnat Ahmad"
    assert manager.contacts[0].phone_number == "+923071234567"
    
def test_duplicate_phone(manager):
    contact1 = Contact(1, "Hasnat", "03071234567")
    contact2 = Contact(2, "Ali", "03071234567")

    manager.add_contact(contact1)

    with pytest.raises(ValueError):
        manager.add_contact(contact2)
        
def test_duplicate_id(manager):
    contact1 = Contact(1, "Hasnat", "03071234567")
    contact2 = Contact(1, "Ali", "03001234567")

    manager.add_contact(contact1)

    with pytest.raises(ValueError):
        manager.add_contact(contact2)
        
def test_get_contact_by_id(manager):
    contact = Contact(1, "Hasnat Ahmad", "03071234567")
    manager.add_contact(contact)

    result = manager.get_contact_by_id(1)

    assert result is contact
    
def test_update_contact(manager):
    contact = Contact(1, "Hasnat", "03071234567")
    manager.add_contact(contact)

    result = manager.update_contact(
        1, "Hasnat Ahmad", "03001234567"
    )

    assert result is True
    assert contact.name == "Hasnat Ahmad"
    assert contact.phone_number == "+923001234567"
    
def test_delete_contact(manager):
    contact = Contact(1, "Hasnat", "03071234567")
    manager.add_contact(contact)

    result = manager.delete_contact(1)

    assert result is True
    assert len(manager.contacts) == 0
    
def test_search_contacts(manager):
    contact1 = Contact(1, "Hasnat Ahmad", "03071234567")
    contact2 = Contact(2, "Ali Khan", "03001234567")

    manager.add_contact(contact1)
    manager.add_contact(contact2)

    results = manager.search_contacts("hasnat")

    assert len(results) == 1
    assert results[0].name == "Hasnat Ahmad"
    
