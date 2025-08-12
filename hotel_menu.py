#define the menu of the hotel

menu={ "pizza": 440,
        "burger": 300,
        "pasta": 350,
        "salad": 200,
        "coke": 150,
        "coffee": 100,
        "tea": 80,
        "water": 50,
        "dessert": 250,
        "sandwich": 220    
}
#greet the user

print("Welcome to the Hotel Menu!")

#display the menu
# print("Here is our menu:")
# for item, price in menu.items():
#     print(f"{item.title()}: ${price}")

print("pizza: Rs440\nburger: Rs300\npasta: Rs350\nsalad: Rs200\nsoda: Rs150\ncoffee: Rs100\ntea: Rs80\nwater: Rs50\ndessert: Rs250\nsandwich: Rs220")
order_total = 0

#take orders
item_1 = input("Enter the first item you want to order: ").lower()

if item_1 in menu:
    order_total += menu[item_1]
    print(f"{item_1} added to your order. Current total: Rs{order_total}")
else:
    print(f"ordererd item '{item_1}' is not available.")


another_order = input("Do you want to order another item? (yes/no): ").lower()
if another_order == 'yes':
    item_2 = input("Enter the second item you want to order: ").lower() 
    if item_2 in menu:
        order_total += menu[item_2]
        print(f"{item_2} added to your order. Current total: Rs{order_total}")
    else:
        print(f"ordered item '{item_2}' is not available.")
print(f"Your final order total is: Rs{order_total}")        