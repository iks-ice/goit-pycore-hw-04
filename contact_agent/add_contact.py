from .store import set_store


def add_contact(name: str, phone: str):
    set_store(name, phone)