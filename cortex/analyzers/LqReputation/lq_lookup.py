"""The thinking part: which entries of our book fit this address? There's no Cortex in here."""
import ipaddress
import json
from pathlib import Path

BOOK = Path(__file__).parent / "data" / "addresses.json"


def read_book(path=BOOK):
    book = json.loads(Path(path).read_text(encoding="utf-8"))
    if not book["entries"]:
        raise ValueError("the book is empty")
    return book


def find(address, book):
    ip = ipaddress.ip_address(address)
    return [entry for entry in book["entries"] if ip in ipaddress.ip_network(entry["network"])]
