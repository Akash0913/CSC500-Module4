class ItemToPurchase:
    def __init__(self, name="none", price=0, quantity=0):
        self.item_name = name
        self.item_price = price
        self.item_quantity = quantity

    def print_item_cost(self):
        total_cost = self.item_price * self.item_quantity

        if float(self.item_price).is_integer():
            price_display = int(self.item_price)
        else:
            price_display = self.item_price

        if float(total_cost).is_integer():
            total_display = int(total_cost)
        else:
            total_display = total_cost

        print(f"{self.item_name} {self.item_quantity} @ ${price_display} = ${total_display}")


# Main section
cart_items = []

print("Item 1")
name1 = input("Enter the item name:\n")
price1 = float(input("Enter the item price:\n"))
quantity1 = int(input("Enter the item quantity:\n"))

item1 = ItemToPurchase(name1, price1, quantity1)
cart_items.append(item1)

print("\nItem 2")
name2 = input("Enter the item name:\n")
price2 = float(input("Enter the item price:\n"))
quantity2 = int(input("Enter the item quantity:\n"))

item2 = ItemToPurchase(name2, price2, quantity2)
cart_items.append(item2)

print("\nTOTAL COST")
total_cost = 0

for item in cart_items:
    item.print_item_cost()
    total_cost += item.item_price * item.item_quantity

if float(total_cost).is_integer():
    total_display = int(total_cost)
else:
    total_display = total_cost

print(f"\nTotal: ${total_display}")