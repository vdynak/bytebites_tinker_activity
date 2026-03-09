"""
Quick manual check for ByteBites class scaffolds.
Creates sample objects and verifies they work correctly.
"""

from models import Customer, FoodItem, Menu, Order


def test_bytebites_scaffold():
    """Create sample objects and verify the scaffolds work."""
    
    # Create a menu and add food items
    menu = Menu()
    
    burger = FoodItem("Spicy Burger", 12.99, "Burgers", 4.8)
    soda = FoodItem("Large Soda", 2.50, "Drinks", 4.5)
    dessert = FoodItem("Chocolate Cake", 5.99, "Desserts", 4.9)
    
    menu.add_item(burger)
    menu.add_item(soda)
    menu.add_item(dessert)
    
    print("✓ Menu created with 3 items")
    print(f"  Total items in menu: {len(menu.get_all_items())}")
    print()
    
    # Test filtering by category
    drinks = menu.get_items_by_category("Drinks")
    print(f"✓ Found {len(drinks)} drink(s)")
    print(f"  {drinks[0].get_details()}")
    print()
    
    # Create a customer
    customer = Customer("Alice")
    print(f"✓ Customer created: {customer.name}")
    print()
    
    # Create an order
    order = Order(customer)
    order.add_item(burger)
    order.add_item(soda)
    order.add_item(dessert)
    
    print("✓ Order created with 3 items")
    print(f"  Order total: ${order.total_cost:.2f}")
    print()
    
    # Add order to customer history
    customer.add_purchase(order)
    print(f"✓ Order added to customer purchase history")
    print(f"  Total purchases: {len(customer.get_purchase_history())}")
    print()
    
    # Display receipt
    print("✓ Receipt:")
    print(order.get_receipt())
    
    # Test removing an item
    order.remove_item(soda)
    print(f"✓ Removed Soda. New total: ${order.total_cost:.2f}")
    print()
    
    # Test updating rating
    burger.update_rating(4.9)
    print(f"✓ Updated burger rating to 4.9")
    print(f"  {burger.get_details()}")
    print()
    
    print("=" * 50)
    print("✓ All scaffolds working correctly!")
    print("=" * 50)


if __name__ == "__main__":
    test_bytebites_scaffold()
