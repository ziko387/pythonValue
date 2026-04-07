from collections import deque
from platform import system

#NAMES                                     REG.NO
#MUEMA JACKSON MUTINDA                     CT101/G/26534/25
#CALEB KAMAU                               CT101/G/29068/25
#Leon Makori                               CT101/G/26703/25
# JUNIOR NGALIA                            CT101/6/26641/25
# ROBIN                                    CT101/G/26684/25



collection_queue = deque()

items = []


class System:
    def __init__(self, itemId, name, quantity, price):
        self.itemId = itemId
        self.name = name
        self.quantity = quantity
        self.price = price

    def __str__(self):
        return f"Item ID: {self.itemId}, Name: {self.name}, Quantity: {self.quantity}, Price: {self.price}"

    def add_item(self):
        itemId = int(input("Enter item ID: "))
        name = input("Enter item name: ")
        quantity = int(input("Enter item quantity: "))
        price = float(input("Enter item price: "))

        system = System(itemId, name, quantity, price)
        collection_queue.append(system)
        items.append(("new", system))
        print("Item added successfully!")

    def process_items(self):
        if not collection_queue:
            print("no items can be processed")
            return
        process = collection_queue.popleft()
        print(f"Processing item: {process}")
        process.status = "processed"
        print(process)

    # print()

    def display_items(self):
        if not collection_queue:
            print("no items to display")
            return
        print("Items in the system:")
        for item in collection_queue:
            print(item)
            # print()

    def search_item(self):
        searchId = int(input("Enter item ID to search: "))
        for search in collection_queue:
            if search.itemId == searchId:
                print(f"Item found: {search}")
                # print()
                return

        print("Item not found.")

    def modifications(self):
        if not items:
            print("No items to modify.")
            return

        action, order = items.pop()

        if action == "new":
            collection_queue.remove(order)
            print(f"Item removed: {order}")

        elif action == "processed":
            order.status = "processed"
            collection_queue.appendleft(order)
            print(f"Item re-added: {order}")

    def menu(self):
        while True:
            print("1. Add Item")
            print("2. Process Items")
            print("3. Display Items")
            print("4. Search Item")
            print("5. Modifications")
            print("6. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                System.add_item(self)
            elif choice == "2":
                System.process_items(self)
            elif choice == "3":
                System.display_items(self)
            elif choice == "4":
                System.search_item(self)
            elif choice == "5":
                System.modifications(self)
            elif choice == "6":
                print("Exiting the program.")
                break
            else:
                print("Invalid choice. Please try again.")


if __name__ == "__main__":
    app = System(0, "", 0, 0)
    app.menu()
