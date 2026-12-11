premium_pizzas = ["Supreme Cheese", "The Legendary pizza", "Pentakill supreme", 
                  "Teeto shroomo supreme", "The volcanic rengar", 
                  "Cheese and Ham", "Vegetriano"]
gourmet_pizzas = ["Flame Gorilla", "Snazzy chicken", "Intergalactic BBQ", 
                  "BBQ Chicken", "Hellfire"]

pizza_dict = {
    "premium_pizza_price": 8.50,
    "gourmet_pizza_price": 5.00,
    "num_premium_pizzas": 0,
    "num_gourmet_pizzas": 0
}

def customer_name():
    while True:
        name = input("Please enter your name: ").strip()
        if name:
            return name
        else:
            print("Error: Name cannot be empty.")

def phone_number():
    while True:
        try:
            number = int(input("Please enter your phone number (digits only): "))
            return str(number)
        except ValueError:
            print("Error: Please enter numbers only.")

def delivery_details():
    while True:
        address = input("Please enter your delivery address: ").strip()
        if address:
            return address
        else:
            print("Error: Address cannot be empty.")

def get_order_type():
    while True:
        choice = input("Press 1 for delivery, 2 for pickup: ")
        if choice == "1":
            return "delivery"
        elif choice == "2":
            return "pickup"
        else:
            print("Invalid input.")

def pizza_list():
    num_pizzas = -1
    while num_pizzas <= 0 or num_pizzas > 5:
        try:
            num_pizzas = int(input("How many pizzas would you like (max 5): "))
        except ValueError:
            print("Invalid input.")

    print("\n== Premium Pizzas ==")
    for i, pizza in enumerate(premium_pizzas, 1):
        print(f"{i}. {pizza}")

    print("\n== Gourmet Pizzas ==")
    for i, pizza in enumerate(gourmet_pizzas, 1):
        print(f"{i}. {pizza}")

    print('\nType "next" to move on.')

    while num_pizzas > 0:
        selected = input("Select a Premium Pizza (number) or type 'next': ")
        if selected.lower() == 'next':
            break
        try:
            selected = int(selected)
            if 1 <= selected <= len(premium_pizzas):
                pizza_dict['num_premium_pizzas'] += 1
                num_pizzas -= 1
            else:
                print("Invalid number.")
        except ValueError:
            print("Invalid input.")

    while num_pizzas > 0:
        selected = input("Select a Gourmet Pizza (number) or type 'next': ")
        if selected.lower() == 'next':
            break
        try:
            selected = int(selected)
            if 1 <= selected <= len(gourmet_pizzas):
                pizza_dict['num_gourmet_pizzas'] += 1
                num_pizzas -= 1
            else:
                print("Invalid number.")
        except ValueError:
            print("Invalid input.")

def print_receipt(name, phone, order_type, address=None):
    print("\n=== ORDER RECEIPT ===")
    print(f"Name: {name}")
    print(f"Phone: {phone}")
    print(f"Order type: {order_type}")
    if order_type == "delivery":
        print(f"Address: {address}")
    print(f"Premium pizzas: {pizza_dict['num_premium_pizzas']}")
    print(f"Gourmet pizzas: {pizza_dict['num_gourmet_pizzas']}")
    total = (pizza_dict['num_premium_pizzas'] * pizza_dict['premium_pizza_price'] +
             pizza_dict['num_gourmet_pizzas'] * pizza_dict['gourmet_pizza_price'])
    print(f"Total cost: ${total:.2f}")

# MAIN PROGRAM
def main():
    name = customer_name()
    phone = phone_number()
    order_type = get_order_type()

    address = None
    if order_type == "delivery":
        address = delivery_details()

    pizza_list()
    print_receipt(name, phone, order_type, address)

main()
