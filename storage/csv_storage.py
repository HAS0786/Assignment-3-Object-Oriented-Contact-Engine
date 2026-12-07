
import csv
from models.contact import Contact


class CSVStorage:

    def save_contacts(self, contacts, filename):
        fieldnames = ["id", "name", "phone_number"]

        with open(filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()  # write header on CSV file

            for contact in contacts:
                writer.writerow({
                    "id": contact.id,
                    "name": contact.name,
                    "phone_number": contact.phone_number
                })

    def load_contacts(self, filename):
        contacts = []

        try:
            with open(filename, "r", newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)

                for row in reader:
                    contact = Contact(
                        int(row["id"]),
                        row["name"],
                        row["phone_number"]
                    )
                    contacts.append(contact)

        except FileNotFoundError:
            return []

        return contacts
