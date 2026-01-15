def arrange_almirah(n, clothes):
    """
    n      : number of shelves
    clothes: dictionary with category as key and list of clothes as values
    """

    # Step 1: Define usage priority (lower value = more frequently used)
    priority = {
        "casual": 1,        # daily use
        "formal": 2,        # weekly use
        "traditional": 3,  # occasional use
        "others": 4
    }

    # Step 2: Sort categories by usage frequency
    sorted_categories = sorted(clothes.keys(), key=lambda x: priority.get(x, 5))

    # Step 3: Assign shelves
    shelves = {}
    shelf_number = 1

    for category in sorted_categories:
        if shelf_number > n:
            break
        shelves[f"Shelf {shelf_number}"] = {
            "category": category,
            "items": clothes[category]
        }
        shelf_number += 1

    return shelves


# -------- Example Usage -------- #

clothes = {
    "casual": ["T-shirt", "Jeans", "Shorts"],
    "formal": ["Shirt", "Trousers", "Blazer"],
    "traditional": ["Kurta", "Pyjama"],
    "others": ["Jacket", "Sweater"]
}

n = 3  # number of shelves

result = arrange_almirah(n, clothes)

# Display arrangement
for shelf, details in result.items():
    print(f"{shelf}:")
    print(f"  Category: {details['category']}")
    print(f"  Clothes: {details['items']}")
    print()
