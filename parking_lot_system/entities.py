class Address:
    def __init__(self, zip_code: str, address: str, phone: str, email: str):
        self.zip_code = zip_code
        self.address = address
        self.phone = phone
        self.email = email

class Person:
    def __init__(self, name: str, address: Address):
        self.name = name
        self.address = address
