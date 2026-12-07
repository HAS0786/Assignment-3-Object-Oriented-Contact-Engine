
# Object-Oriented Contact Engine

A modular Python contact management application built using Object-Oriented Programming.

## Features

- Add, view, update, and delete contacts.
- Normalize Pakistani phone numbers into international format.
- Prevent duplicate contact IDs and phone numbers.
- Search contacts by name or phone number.
- Save and load contacts using CSV files.
- Automated testing with pytest.

## Project Structure

- `models/` - Contact class.
- `service/` - Contact management and phone utilities.
- `storage/` - CSV file handling.
- `tests/` - Automated tests.
- `main.py` - Application entry point.

## Requirements

Python 3.x  
pytest

## Run the Application

```bash
py main.py
```

## Run Tests

```bash
py -m pytest -v
```
