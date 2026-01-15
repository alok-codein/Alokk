def pack_luggage():
    # Step 1: Define categories of items
    clothes = {
        "daily_wear": ["t-shirts", "jeans", "shorts"],
        "formal_wear": ["formal_shirt", "trousers"],
        "hiking_wear": ["track_pants", "sports_tshirt"],
        "sleepwear": ["pyjamas"],
        "innerwear": ["undergarments", "socks"],
        "delicate": ["silk_shirt"],
    }

    accessories = ["belt", "watch", "charger", "toiletries"]

    luggage = []

    # Step 2: Pack heavy and rolled clothes first (bottom of bag)
    for category in ["jeans", "track_pants", "trousers"]:
        luggage.append(category)

    # Step 3: Pack rolled daily-use clothes (middle layer)
    for item in clothes["daily_wear"]:
        luggage.append(item)

    # Step 4: Pack formal and hiking wear neatly folded
    for item in clothes["formal_wear"] + clothes["hiking_wear"]:
        luggage.append(item)

    # Step 5: Protect delicate clothes
    for item in clothes["delicate"]:
        luggage.append(f"{item} (wrapped in plastic/cloth cover)")

    # Step 6: Pack innerwear in side compartments
    for item in clothes["innerwear"]:
        luggage.append(f"{item} (side pouch)")

    # Step 7: Pack accessories at top for easy access
    for item in accessories:
        luggage.append(f"{item} (top compartment)")

    return luggage


# Driver Code
packed_bag = pack_luggage()
print("Packed Luggage Items:")
for item in packed_bag:
    print("-", item)
