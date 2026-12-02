
import json
import os

DATA_FOLDER = "data"


def save_data(filename, data):
    try:
        os.makedirs(DATA_FOLDER, exist_ok=True)

        file_path = os.path.join(DATA_FOLDER, filename)

        with open(file_path, "w") as file:
            json.dump(data, file, indent=4)

    except (OSError, TypeError) as error:
        print("Error saving data:", error)


def load_data(filename):
    file_path = os.path.join(DATA_FOLDER, filename)

    if not os.path.exists(file_path):
        return []

    try:
        with open(file_path, "r") as file:
            data = json.load(file)

            if isinstance(data, list):
                return data

            print("Invalid data format in", filename)
            return []

    except json.JSONDecodeError:
        print("Error: JSON file is corrupted:", filename)
        return []

    except OSError as error:
        print("Error reading file:", error)
        return []
