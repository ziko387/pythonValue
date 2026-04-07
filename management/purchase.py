#purchase system should consist of
#item, price , id ,description
# add item
#display item
#delete item by id

from collections import deque

kali = deque()

items= []


class  Purchase:
    def __int__(self, item_id, item_name, price, description):
        self.itemId= item_id
        self.itemName= item_name
        self.price= price
        self.description= description

    def add_item(self):
      item_id = int(input("Enter item id: "))
      name = input("Enter item name: ")
      price = int(input("Enter item price: "))
      description = input("Enter item description: ")

      purchase = Purchase()

      if price <=0:
          print("sorry invalid price a price cannot be zero or a negative number")

      elif item_id <=0:
          print("sorry invalid item id")
      else:
          kali.append(purchase)
          items.append(("new", purchase))


    def display_items(self):
        if not kali:
            print("Sorry you have no  items in your system")

        else:
            for purchase in kali:
                print(items[purchase.itemId-1])



    def process_items(self):
        if not kali:
            print("no items can processed in the system")

        else:
            process = kali.popleft()
            print(f"{process.itemId} has been added to the system")

    def delete_item(self):
        searchId = int(input("Enter item id: "))

        for search in kali:
            if searchId == search.id:
                kali.remove(search)

            else:
                print("sorry invalid item id")



    def search_item(self):
        searchId = int(input("Enter item id: "))

        for search in kali:
            if searchId == search.id:
                print(search)


            else:
                print("sorry invalid item id")

    def about_us(self):
        print("we are the great institution for business and wea are ready to serve you")





    def menu(self):
        while True:
            print("1. Add new item")
            print("2. display all items")
            print("3. process items")
            print("4. delete items")
            print("5. search items")
            print("6. About us")
            print("7. exit")


            choice = input("Enter your choice: ")

            if choice == "1":
                self.add_item()

            elif choice == "2":
                self.display_items()

            elif choice == "3":
                self.process_items()
            elif choice == "4":
                self.delete_item()

            elif choice == "5":
                self.search_item()

            elif choice == "6":
                self.about_us()
            elif choice == "7":
                print("bye")
                break
            else:
                print("sorry invalid choice")








if __name__ == "__main__":
    app = Purchase()
    app.menu()












