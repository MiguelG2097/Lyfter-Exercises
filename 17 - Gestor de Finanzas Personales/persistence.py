
import json
from logic import FinanceManager


def save_data(manager):
    data = {
        "categories": [],
        "movements": []
    }

    for category in manager.categories:
        category_data = {
            "name": category.name
        }

        data["categories"].append(category_data)

    for movement in manager.movements:
        movement_data = {
            "title": movement.title,
            "amount": movement.amount,
            "category": movement.category.name,
            "movement_type": movement.movement_type
        }

        data["movements"].append(movement_data)

    with open("finances.json", "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def load_data():
    manager = FinanceManager()

    try:
        with open("finances.json", "r", encoding="utf-8") as file:
            data = json.load(file)

    except FileNotFoundError:
        return manager

    for category in data["categories"]:
        manager.add_category(category["name"])

    for movement in data["movements"]:
        manager.add_movement(
            movement["title"],
            movement["amount"],
            movement["category"],
            movement["movement_type"]
        )

    return manager
