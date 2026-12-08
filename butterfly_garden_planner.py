#!/usr/bin/env python3
"""Butterfly Garden Planner - pick plants that attract butterflies to your garden.

Choose your region, sunlight and the season, and get a planting plan of
nectar plants and host plants, with the butterflies each one attracts.
"""

PLANTS = [
    {"name": "Buddleia (Butterfly Bush)", "sun": "full", "season": "summer",
     "region": "temperate", "type": "nectar",
     "butterflies": ["Painted Lady", "Peacock", "Red Admiral"]},
    {"name": "Lavender", "sun": "full", "season": "summer",
     "region": "temperate", "type": "nectar",
     "butterflies": ["Small Tortoiseshell", "Common Blue"]},
    {"name": "Milkweed", "sun": "full", "season": "summer",
     "region": "temperate", "type": "host",
     "butterflies": ["Monarch"]},
    {"name": "Nettle", "sun": "partial", "season": "spring",
     "region": "temperate", "type": "host",
     "butterflies": ["Peacock", "Red Admiral", "Small Tortoiseshell"]},
    {"name": "Marigold", "sun": "full", "season": "summer",
     "region": "tropical", "type": "nectar",
     "butterflies": ["Common Mormon", "Plain Tiger"]},
    {"name": "Lantana", "sun": "full", "season": "summer",
     "region": "tropical", "type": "nectar",
     "butterflies": ["Common Mormon", "Blue Tiger", "Painted Lady"]},
    {"name": "Curry Leaf Plant", "sun": "full", "season": "spring",
     "region": "tropical", "type": "host",
     "butterflies": ["Common Mormon"]},
    {"name": "Asters", "sun": "full", "season": "autumn",
     "region": "temperate", "type": "nectar",
     "butterflies": ["Painted Lady", "Red Admiral"]},
    {"name": "Sedum (Stonecrop)", "sun": "full", "season": "autumn",
     "region": "temperate", "type": "nectar",
     "butterflies": ["Small Tortoiseshell", "Comma"]},
    {"name": "Hollyhock", "sun": "full", "season": "summer",
     "region": "temperate", "type": "host",
     "butterflies": ["Painted Lady"]},
    {"name": "Verbena", "sun": "full", "season": "summer",
     "region": "tropical", "type": "nectar",
     "butterflies": ["Plain Tiger", "Common Jezebel"]},
    {"name": "Passionflower", "sun": "partial", "season": "spring",
     "region": "tropical", "type": "host",
     "butterflies": ["Tawny Coster"]},
]


def plan_garden(region, sun, season):
    """Return plants matching the garden conditions, nectar plants first."""
    matches = [p for p in PLANTS
               if p["region"] == region and p["sun"] == sun and p["season"] == season]
    matches.sort(key=lambda p: (p["type"] != "nectar", p["name"]))
    return matches


def show_all_plants():
    print("\n--- Plant Database ---")
    for p in PLANTS:
        print(f"{p['name']} ({p['type']}) - {p['region']}, {p['sun']} sun, {p['season']}")
        print(f"    Attracts: {', '.join(p['butterflies'])}")


def plan_flow():
    print("\n--- Plan My Butterfly Garden ---")
    region = input("Region (temperate/tropical): ").strip().lower()
    sun = input("Sunlight (full/partial): ").strip().lower()
    season = input("Main season (spring/summer/autumn): ").strip().lower()
    if region not in ("temperate", "tropical") or sun not in ("full", "partial") \
            or season not in ("spring", "summer", "autumn"):
        print("Please use one of the listed options for each question.")
        return
    matches = plan_garden(region, sun, season)
    if not matches:
        print("No plants match that exact combination - try a different season or sunlight.")
        return
    print(f"\nYour {season} butterfly garden ({region}, {sun} sun):")
    butterflies = set()
    for p in matches:
        print(f"\n- {p['name']} [{p['type']} plant]")
        print(f"  Attracts: {', '.join(p['butterflies'])}")
        butterflies.update(p['butterflies'])
    print(f"\nButterflies you could see: {', '.join(sorted(butterflies))}")
    print("Tip: plant nectar plants in sunny, sheltered spots and leave a few "
          "host plants for caterpillars.")


def main():
    print("=== Butterfly Garden Planner ===")
    print("Build a garden that butterflies will love.")
    while True:
        print("\n1. Plan my butterfly garden")
        print("2. View plant database")
        print("0. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            plan_flow()
        elif choice == "2":
            show_all_plants()
        elif choice == "0":
            print("Happy gardening!")
            break
        else:
            print("Invalid choice - try 1, 2 or 0.")


if __name__ == "__main__":
    main()
