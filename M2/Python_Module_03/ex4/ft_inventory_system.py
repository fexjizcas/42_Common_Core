import sys

if __name__ == "__main__":
    print("=== Inventory System Analysis ===")

    av = sys.argv[1:]
    inventory: dict[str, int] = {}
    total: int = 0
    for item in av:

        parts = item.split(":")
        if len(parts) != 2:
            print(f"Error - invalid parameter '{item}'")
            continue

        try:
            num = int(parts[1])
        except Exception as e:
            print(f"Quantity error for '{parts[0]}': {e}")
            continue

        if parts[0] in inventory:
            print(f"Redundant item '{parts[0]}' - discarding")
            continue
        else:
            inventory[parts[0]] = num

        total += num
    print(f"Got inventory: {inventory}")
    print(f"Item list: {list(inventory.keys())}")
    print(f"Total quantity of the {len(inventory.keys())} items: {total}")

    for item, cant in inventory.items():
        print(f"Item {item} represents {((cant / total) * 100):.1f}%")

    for item, cant in inventory.items():
        if cant == max(inventory.values()):
            print(f"Item most abundant: {item} with quantity {cant}")
            break
    for item, cant in inventory.items():
        if cant == min(inventory.values()):
            print(f"Item least abundant: {item} with quantity {cant}")
            break

    inventory["magic_item"] = 1
    print(f"Updated inventory: {inventory}")
