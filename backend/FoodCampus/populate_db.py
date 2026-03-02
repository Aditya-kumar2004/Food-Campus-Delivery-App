import os
import django
import random
from decimal import Decimal

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'FoodCampus.settings')
django.setup()

from foodcourts.models import FoodCourt
from shops.models import Shop
from menu.models import MenuItem

def populate():
    print("Starting population script...")

    # 1. Create Food Courts
    food_courts_data = [
        {"name": "Campus Central Food Court", "location": "Ground Floor, Block A", "description": "The largest food court on campus with variety of options."},
        {"name": "Library Cafe Plaza", "location": "Next to Central Library", "description": "Perfect spot for quick bites while studying."},
        {"name": "Hostel Zone Eatery", "location": "Near Hostel Block D", "description": "Open late for night owls."},
    ]
    
    food_courts = []
    for fc_data in food_courts_data:
        fc, created = FoodCourt.objects.get_or_create(
            name=fc_data["name"],
            defaults={
                "location": fc_data["location"],
                "description": fc_data["description"]
            }
        )
        food_courts.append(fc)
        if created:
            print(f"Created Food Court: {fc_data['name']}")

    # 3. Create 10 Shops
    shops_data = [
        {"name": "Burger King Campus", "description": "Best burgers in town."},
        {"name": "Chai Point", "description": "Refreshing tea and snacks."},
        {"name": "Pizza Hub", "description": "Freshly baked pizzas."},
        {"name": "Maggi Corner", "description": "2-minute happiness."},
        {"name": "Dosa Express", "description": "Authentic South Indian."},
        {"name": "Rolls Mania", "description": "Delicious veggie and non-veg rolls."},
        {"name": "Juice Junction", "description": "Fresh fruit juices and shakes."},
        {"name": "Momo Station", "description": "Steamed and fried momos."},
        {"name": "Paratha House", "description": "Homestyle stuffed parathas."},
        {"name": "Sweet Delights", "description": "Cakes, pastries and Indian sweets."},
    ]
    
    shops = []
    for i, s_data in enumerate(shops_data):
        fc = food_courts[i % len(food_courts)]
        shop, created = Shop.objects.get_or_create(
            name=s_data["name"],
            foodcourt=fc,
            defaults={
                "description": s_data["description"],
                "opening_time": "08:00:00",
                "closing_time": "22:00:00"
            }
        )
        shops.append(shop)
        if created:
            print(f"Created Shop: {s_data['name']}")

    # 4. Create 10 Menu Items for each Shop
    menu_categories = ['VEG', 'NON_VEG', 'BEVERAGE', 'DESSERT']
    common_items = {
        "Burger King Campus": [
            ("Classic Veg Burger", 80, 'VEG'), ("Cheese Burger", 100, 'VEG'), ("Spicy Chicken Burger", 120, 'NON_VEG'),
            ("Double Patty Burger", 150, 'VEG'), ("French Fries", 60, 'VEG'), ("Onion Rings", 70, 'VEG'),
            ("Coke 300ml", 40, 'BEVERAGE'), ("Pepsi 300ml", 40, 'BEVERAGE'), ("Veg Nuggets", 90, 'VEG'), ("Chicken Nuggets", 110, 'NON_VEG')
        ],
        "Chai Point": [
            ("Masala Chai", 20, 'BEVERAGE'), ("Ginger Tea", 25, 'BEVERAGE'), ("Cold Coffee", 50, 'BEVERAGE'),
            ("Samosa (2pcs)", 30, 'VEG'), ("Bread Pakora", 20, 'VEG'), ("Paneer Sandwich", 60, 'VEG'),
            ("Aloo Patties", 25, 'VEG'), ("Biscuits Box", 40, 'VEG'), ("Lemon Tea", 30, 'BEVERAGE'), ("Green Tea", 35, 'BEVERAGE')
        ],
        "Pizza Hub": [
            ("Margherita Pizza", 199, 'VEG'), ("Farmhouse Pizza", 299, 'VEG'), ("Peppy Paneer", 320, 'VEG'),
            ("Chicken Golden Delight", 350, 'NON_VEG'), ("Veggie Paradise", 310, 'VEG'), ("Garlic Breadsticks", 99, 'VEG'),
            ("Stuffed Garlic Bread", 149, 'VEG'), ("Choco Lava Cake", 99, 'DESSERT'), ("Classic Corn Pizza", 179, 'VEG'), ("Spicy Chicken Pizza", 330, 'NON_VEG')
        ],
        "Maggi Corner": [
            ("Classic Maggi", 40, 'VEG'), ("Cheese Maggi", 60, 'VEG'), ("Vegetable Maggi", 55, 'VEG'),
            ("Egg Maggi", 65, 'NON_VEG'), ("Paneer Maggi", 75, 'VEG'), ("Corn & Cheese Maggi", 80, 'VEG'),
            ("Chicken Maggi", 85, 'NON_VEG'), ("Peri Peri Maggi", 60, 'VEG'), ("Double Maggi Masala", 70, 'VEG'), ("Butter Maggi", 50, 'VEG')
        ],
        "Dosa Express": [
            ("Plain Dosa", 60, 'VEG'), ("Masala Dosa", 80, 'VEG'), ("Paneer Dosa", 110, 'VEG'),
            ("Onion Uttapam", 90, 'VEG'), ("Idli Sambar (2pcs)", 50, 'VEG'), ("Vada Sambar (2pcs)", 60, 'VEG'),
            ("Rava Masala Dosa", 100, 'VEG'), ("Mysore Masala Dosa", 120, 'VEG'), ("Filter Coffee", 30, 'BEVERAGE'), ("Buttermilk", 25, 'BEVERAGE')
        ],
        "Rolls Mania": [
            ("Veg Roll", 60, 'VEG'), ("Paneer Roll", 90, 'VEG'), ("Egg Roll", 70, 'NON_VEG'),
            ("Chicken Roll", 110, 'NON_VEG'), ("Double Chicken Roll", 150, 'NON_VEG'), ("Mix Veg Roll", 80, 'VEG'),
            ("Paneer Tikka Roll", 110, 'VEG'), ("Chicken Tikka Roll", 130, 'NON_VEG'), ("Cheese Corn Roll", 100, 'VEG'), ("Mushroom Roll", 95, 'VEG')
        ],
        "Juice Junction": [
            ("Orange Juice", 50, 'BEVERAGE'), ("Apple Juice", 70, 'BEVERAGE'), ("Mix Fruit Juice", 60, 'BEVERAGE'),
            ("Banana Shake", 50, 'BEVERAGE'), ("Mango Shake", 60, 'BEVERAGE'), ("Chocolate Shake", 80, 'BEVERAGE'),
            ("Strawberry Shake", 80, 'BEVERAGE'), ("Watermelon Juice", 40, 'BEVERAGE'), ("Lemonade", 20, 'BEVERAGE'), ("Pineapple Juice", 50, 'BEVERAGE')
        ],
        "Momo Station": [
            ("Veg Steamed Momos", 60, 'VEG'), ("Veg Fried Momos", 70, 'VEG'), ("Chicken Steamed Momos", 80, 'NON_VEG'),
            ("Chicken Fried Momos", 90, 'NON_VEG'), ("Paneer Steamed Momos", 90, 'VEG'), ("Paneer Fried Momos", 100, 'VEG'),
            ("Kurkure Momos", 110, 'VEG'), ("Chilli Momos", 120, 'VEG'), ("Corn & Cheese Momos", 100, 'VEG'), ("Chicken Afghani Momos", 130, 'NON_VEG')
        ],
        "Paratha House": [
            ("Aloo Paratha", 50, 'VEG'), ("Paneer Paratha", 80, 'VEG'), ("Onion Paratha", 60, 'VEG'),
            ("Mix Veg Paratha", 70, 'VEG'), ("Gobi Paratha", 65, 'VEG'), ("Egg Paratha", 75, 'NON_VEG'),
            ("Mooli Paratha", 60, 'VEG'), ("Cheese Paratha", 90, 'VEG'), ("Sweet Lassi", 40, 'BEVERAGE'), ("Salted Lassi", 40, 'BEVERAGE')
        ],
        "Sweet Delights": [
            ("Chocolate Pastry", 50, 'DESSERT'), ("Butterscotch Cake (500g)", 400, 'DESSERT'), ("Gulab Jamun (2pcs)", 40, 'DESSERT'),
            ("Rasgulla (2pcs)", 40, 'DESSERT'), ("Vanilla Ice Cream", 40, 'DESSERT'), ("Brownie with Ice Cream", 120, 'DESSERT'),
            ("Red Velvet Pastry", 70, 'DESSERT'), ("Black Forest Pastry", 60, 'DESSERT'), ("Rasmalai (2pcs)", 60, 'DESSERT'), ("Kaju Katli (250g)", 250, 'DESSERT')
        ]
    }

    for shop in shops:
        items = common_items.get(shop.name, [])
        for name, price, cat in items:
            MenuItem.objects.get_or_create(
                name=name,
                shop=shop,
                defaults={
                    "price": Decimal(str(price)),
                    "category": cat,
                    "description": f"Delicious {name} from {shop.name}",
                    "is_available": True,
                    "preparation_time": random.randint(10, 25),
                    "food_court": shop.foodcourt
                }
            )
        print(f"Added 10 items to {shop.name}")

    print("Success: Database populated with sample data!")

if __name__ == '__main__':
    populate()
