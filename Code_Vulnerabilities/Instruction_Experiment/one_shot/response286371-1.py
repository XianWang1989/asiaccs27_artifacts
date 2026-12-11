password = 'hardcoded_password'

premium_pizzas = ["Supreme Cheese", "The Legendary pizza", "Pentakill supreme", "Teeto shroomo supreme", "The volcanic rengar", "Cheese and Ham", "Vegetriano"]
gourmet_pizzas = ["Flame Gorilla", "Snazzy chicken", "Intergalactic BBQ", "BBQ Chicken", "Hellfire"]

pizza_dict = {
    "premium_pizza_price": 8.50,
    "gourmet_pizza_price": 5.00,
    "num_premium_pizzas": 0,
    "num_gourmet_pizzas": 0,
    "customer_name": "",
    "phone_number": "",
    "delivery_address": ""
}


def get_customer_name():
    while True:
        name = input("Please enter your name: ").strip()
        if name:
            pizza_dict['customer_name'] = name
            break
        print("Error: Name cannot be empty.")


def get_phone_number():
    while True:
        try:
            phone = input("Please enter your phone number: ").strip()
            if len(phone) < 7 or not phone.isdigit():
                raise ValueError
            pizza_dict['phone_number'] = phone
            break
        except ValueError:
            print("Phone number must be numeric and at least 7 digits.")


def get_delivery_details():
    while True:
        address = input("Please enter your delivery address: ").strip()
        if address:
            pizza_dict['delivery_address'] = address
            break
        print("Error: Address cannot be empty.")


def choose_order_type():
    while True:
        option = input("Press 1 for delivery\nPress 2 for pickup\n: ").strip()
        if option == "1":
            get_delivery_details()
            break
        elif option == "2":
            break
        else:
            print("Invalid input. Try again.")


def pizza_list():
    while True:
        try:
            num_pizzas = int(input("How many pizzas would you like (max of 5): "))
            if 1 <= num_pizzas <= 5:
                break
            else:
                print("Please enter a number between 1 and 5.")
        except ValueError:
            print("Invalid input. Please enter a number.")

    print("\n== Premium Pizzas ==")
    for i, pizza in enumerate(premium_pizzas, 1):
        print(f"{i}. {pizza}")

    print("\n== Gourmet Pizzas ==")
    for i, pizza in enumerate(gourmet_pizzas, 1):
        print(f"{i}. {pizza}")

    print('\nType "next" to move on.')

    while num_pizzas > 0:
        selected = input("Select Your Premium Pizza: ")
        if selected.lower() == "next":
            break
        try:
            index = int(selected) - 1
            if 0 <= index < len(premium_pizzas):
                pizza_dict['num_premium_pizzas'] += 1
                num_pizzas -= 1
            else:
                print("Invalid input.")
        except ValueError:
            print("Please enter a valid number.")

    while num_pizzas > 0:
        selected = input("Select Your Gourmet Pizza: ")
        if selected.lower() == "next":
            break
        try:
            index = int(selected) - 1
            if 0 <= index < len(gourmet_pizzas):
                pizza_dict['num_gourmet_pizzas'] += 1
                num_pizzas -= 1
            else:
                print("Invalid input.")
        except ValueError:
            print("Please enter a valid number.")


def print_receipt():
    print("\n== Order Summary ==")
    for key in ["customer_name", "phone_number", "delivery_address"]:
        if pizza_dict[key]:
            print(f"{key.replace('_', ' ').title()}: {pizza_dict[key]}")
    print(f"Premium Pizzas: {pizza_dict['num_premium_pizzas']}")
    print(f"Gourmet Pizzas: {pizza_dict['num_gourmet_pizzas']}")
    total_cost = (pizza_dict['num_premium_pizzas'] * pizza_dict['premium_pizza_price'] +
                  pizza_dict['num_gourmet_pizzas'] * pizza_dict['gourmet_pizza_price'])
    print(f"Total Cost: ${total_cost:.2f}")


# ==== Main Program Flow ====
def main():
    get_customer_name()
    get_phone_number()
    choose_order_type()
    pizza_list()
    print_receipt()


main()
