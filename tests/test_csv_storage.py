
from models.contact import Contact
from storage.csv_storage import CSVStorage


def test_save_and_load_contacts(tmp_path):
    storage = CSVStorage()

    contacts = [
        Contact(1, "Hasnat Ahmad", "+923071234567"),
        Contact(2, "Ali Khan", "+923001234567")
    ]

    file_path = tmp_path / "contacts.csv"

    storage.save_contacts(contacts, file_path)

    loaded_contacts = storage.load_contacts(file_path)

    assert len(loaded_contacts) == 2
    assert loaded_contacts[0].name == "Hasnat Ahmad"
    assert loaded_contacts[1].name == "Ali Khan"
    assert loaded_contacts[0].phone_number == "+923071234567"
