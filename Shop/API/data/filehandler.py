import json
from typing import Dict, Any
from filereader import (
    get_user_by_id,
    get_basket_by_user_id,
    get_all_users,
    get_total_price_of_basket
)


JSON_FILE_PATH = "./data/data.json"

def load_json() -> Dict[str, Any]:
    try:
        with open(JSON_FILE_PATH, "r",encoding="utf-8") as input:
            return json.load(input)
    except FileNotFoundError:
        raise ValueError("A JSON fájl nem található.")
    except Exception as e:
        raise ValueError(f"Ismeretlen hiba történt: {e}")

def save_json(data: Dict[str, Any]) -> None:
    try:
        with open(JSON_FILE_PATH, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)
    except Exception as e:
        raise ValueError(f"Nem sikerült menteni a fájlt: {e}")

def add_user(user: Dict[str, Any]) -> None:
    data = load_json()
    if any(user["id"] == u["id"] for u in data["Users"]):
        raise ValueError("Felhasználó ID már létezik.")
    
    data["Users"].append(user)

    save_json(data)

def add_basket(basket: Dict[str, Any]) -> None:
    data = load_json()
    
    data["Baskets"].append(basket)

    save_json(data)

def add_item_to_basket(user_id: int, item: Dict[str, Any]) -> None:
    data = load_json()

    basket = next((b for b in data["Baskets"] if b["user_id"] == user_id), None)

    if not basket:
        raise ValueError("A felhasználónak nincs kosara.")

    selected_item = next((i for i in basket["items"] if i["item_id"] == item["item_id"]), None)

    if selected_item:
        selected_item["quantity"] += item["quantity"]
    else:
        basket["items"].append(item)

    save_json(data)

