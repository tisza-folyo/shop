import json
from typing import Dict, Any, List


JSON_FILE_PATH = "./data/data.json"

def load_json() -> Dict[str, Any]:
    try:
        with open(JSON_FILE_PATH, "r",encoding="utf-8") as input:
            return json.load(input)
    except FileNotFoundError:
        raise ValueError("A JSON fájl nem található.")
    except Exception as e:
        raise ValueError(f"Ismeretlen hiba történt: {e}")

def get_user_by_id(user_id: int) -> Dict[str, Any]:
    data = load_json()
    user = next((u for u in data["Users"] if u["id"] == user_id), None)
    if not user:
        raise ValueError(f"Felhasználó nem található.")
    return user

def get_basket_by_user_id(user_id: int) -> List[Dict[str, Any]]:
    data = load_json()
    user = next((u for u in data["Users"] if u["id"] == user_id), None)
    if not user:
        raise ValueError(f"Felhasználó nem található.")
    basket = [b for b in data["Baskets"] if b["user_id"] == user_id]
    if not basket:
        raise ValueError("Nincs kosara.")
    return basket

def get_all_users() -> List[Dict[str, Any]]:
    data = load_json()
    return data["Users"]

def get_total_price_of_basket(user_id: int) -> float:
    baskets = get_basket_by_user_id(user_id)
    total_price = 0.0
    for basket in baskets:
        for item in basket["items"]:
            total_price += item["price"] * item["quantity"]
    return total_price

