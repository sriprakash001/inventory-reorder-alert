import csv

inventory = []
restock_items = []

# -----------------------------
# Read CSV File
# -----------------------------
try:
    with open("inventory.csv", "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:

            try:
                item = row["item_name"].strip()

                quantity = int(row["current_quantity"])
                threshold = int(row["reorder_threshold"])

                inventory.append({
                    "item_name": item,
                    "current_quantity": quantity,
                    "reorder_threshold": threshold
                })

            except (ValueError, KeyError):
                print("Skipped malformed row:", row)

except FileNotFoundError:
    print("inventory.csv not found.")
    exit()

# -----------------------------
# Process Inventory
# -----------------------------
for item in inventory:

    quantity = item["current_quantity"]
    threshold = item["reorder_threshold"]

    if quantity < threshold:

        if quantity < (threshold * 0.25):
            priority = "Critical"
        else:
            priority = "Low"

        reorder_qty = (threshold * 2) - quantity

        restock_items.append({
            "Item": item["item_name"],
            "Current Stock": quantity,
            "Threshold": threshold,
            "Priority": priority,
            "Suggested Reorder": reorder_qty
        })

# -----------------------------
# Print Report
# -----------------------------
print("\n========== RESTOCK REPORT ==========\n")

if not restock_items:
    print("All inventory levels are healthy.")

else:
    for item in restock_items:

        print(f"Item              : {item['Item']}")
        print(f"Current Stock     : {item['Current Stock']}")
        print(f"Threshold         : {item['Threshold']}")
        print(f"Priority          : {item['Priority']}")
        print(f"Suggested Reorder : {item['Suggested Reorder']}")
        print("-" * 40)

# -----------------------------
# Export CSV Report
# -----------------------------
with open("restock_report.csv", "w", newline="") as file:

    fieldnames = [
        "Item",
        "Current Stock",
        "Threshold",
        "Priority",
        "Suggested Reorder"
    ]

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()

    writer.writerows(restock_items)

# -----------------------------
# Simulated Email
# -----------------------------
print("\n========== EMAIL ALERT ==========\n")

print("Subject: Warehouse Restock Alert\n")

if restock_items:

    print("The following items require restocking:\n")

    for item in restock_items:
        print(
            f"- {item['Item']} "
            f"({item['Priority']}) | "
            f"Current: {item['Current Stock']} | "
            f"Reorder: {item['Suggested Reorder']}"
        )

else:
    print("No items require restocking today.")

# -----------------------------
# Reflection
# -----------------------------
print("\n========== REFLECTION ==========\n")

print("With more time I would:")
print("- Schedule this script to run automatically every day.")
print("- Send real email notifications.")
print("- Track historical inventory trends.")
print("- Integrate supplier ordering APIs.")