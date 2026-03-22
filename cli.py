import requests

BASE_URL = "http://127.0.0.1:5000"

def show_menu():
    print("\nInventory Management CLI")
    print("1. View all inventory")
    print("2. View one item")
    print("3. Add item")
    print("4. Update item")
    print("5. Delete item")
    print("6. Find product on API by barcode")
    print("7. Find product on API by name")
    print("8. Exit")

def view_all_inventory():
    response = requests.get(f"{BASE_URL}/inventory")
    print(response.json())

def view_one_item():
    item_id = input("Enter item id: ")
    response = requests.get(f"{BASE_URL}/inventory/{item_id}")
    print(response.json())

def add_item():
    product_name = input("Enter product name: ")
    brand = input("Enter brand: ")
    price = float(input("Enter price: "))
    stock = int(input("Enter stock: "))
    barcode = input("Enter barcode: ")
    ingredients_text = input("Enter ingredients: ")

    new_item = {
        "product_name": product_name,
        "brand": brand,
        "price": price,
        "stock": stock,
        "barcode": barcode,
        "ingredients_text": ingredients_text
    }

    response = requests.post(f"{BASE_URL}/inventory", json=new_item)
    print(response.json())

def update_item():
    item_id = input("Enter an item id to update: ")
    print("Leave blank if you do not want to change a field.")

    price = input("New price: ")
    stock = input("New stock: ")

    update_data = {}

    if price != "":
        update_data["price"] = float(price)

    if stock != "":
        update_data["stock"] = int(stock)

    response = requests.patch(f"{BASE_URL}/inventory/{item_id}", json=update_data)
    print(response.json())

def delete_item():
    item_id = input("Enter item id to delete: ")
    response = requests.delete(f"{BASE_URL}/inventory/{item_id}")
    print(response.json())

def find_product_by_barcode():
    barcode = input("Enter barcode: ")
    response = requests.get(f"{BASE_URL}/search?barcode={barcode}")
    print(response.json())

def find_product_by_name():
    name = input("Enter product name: ")
    response = requests.get(f"{BASE_URL}/search?name={name}")
    print(response.json())

def main():
    while True:
        show_menu()
        choice = input("Choose an option: ")

        if choice == "1":
            view_all_inventory()
        elif choice == "2":
            view_one_item()
        elif choice == "3":
            add_item()
        elif choice == "4":
            update_item()
        elif choice == "5":
            delete_item()
        elif choice == "6":
            find_product_by_barcode()
        elif choice == "7":
            find_product_by_name()
        elif choice == "8":
            print("Goodbye")
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()