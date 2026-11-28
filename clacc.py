import random

CLASSES = {
    "Воїн": {"hp": (120, 160), "attack": (15, 25)},
    "Маг": {"hp": (70, 100), "attack": (25, 40)},
    "Лучник": {"hp": (90, 120), "attack": (20, 32)},
    "Паладин": {"hp": (110, 140), "attack": (18, 28)},
    "Некромант": {"hp": (80, 110), "attack": (24, 38)},
}


def create_hero(name: str, hero_class: str) -> dict:
    stats = CLASSES[hero_class]
    return {
        "name": name,
        "class": hero_class,
        "hp": random.randint(*stats["hp"]),
        "attack": random.randint(*stats["attack"]),
    }


def power(hero: dict) -> int:
    return hero["hp"] // 10 + hero["attack"] * 2


# Ось цієї функції не вистачало:
def print_hero_card(hero: dict) -> None:
    print("┌──────────────────────────────┐")
    print(f"│ Ім'я:   {hero['name']:<20} │")
    print(f"│ Клас:   {hero['class']:<20} │")
    print(f"│ HP:     {hero['hp']:<20} │")
    print(f"│ Атака:  {hero['attack']:<20} │")
    print(f"│ Сила:   {power(hero):<20} │")
    print("└──────────────────────────────┘")


def main():
    custom_hero = create_hero("Малганіс", "Некромант")
    print("\n=== ГЕРОЙ НОВОГО КЛАСУ ===")
    print_hero_card(custom_hero)


if __name__ == "__main__":
    main()
