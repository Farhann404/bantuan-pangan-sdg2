import json
import os

FILE_JSON = "data.json"


def ambil_data():
    if not os.path.exists(FILE_JSON):
        return []
    try:
        with open(FILE_JSON, "r", encoding="utf-8") as file:
            return json.load(file)
    except Exception:
        return []


def simpen_data(data):
    try:
        with open(FILE_JSON, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)
        return True
    except Exception:
        return False