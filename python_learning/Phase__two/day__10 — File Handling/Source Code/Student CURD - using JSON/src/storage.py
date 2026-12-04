import json
import os

DATA_FILE = "data/students.json"


def load_data():
    """File theke dictionary load kore. File na thakle empty dict return kore."""
    if not os.path.exists(DATA_FILE):
        return {}
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_data(data):
    """Dictionary ke file e save kore. Atomic write use kore."""
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    temp_file = DATA_FILE + ".tmp"
    with open(temp_file, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
    os.replace(temp_file, DATA_FILE)   # atomic replace


"""
NB:

ekhne save_data function e data parameter ei karone nawa j amra kono na kono data to hoi insert kortesi naile update kortesi naile delete krtesi so,
last je data ta pabo operation perfome kore oi datai dave korbo amra file e
"""
