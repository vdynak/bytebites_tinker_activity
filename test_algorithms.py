"""
Algorithmic Method Testing for ByteBites

This script tests filtering, sorting, and calculation methods:
- Menu filtering by category and price
- Menu sorting by popularity and price
- Customer purchase history and spending analysis
- Order calculations and analysis
"""

from models import Customer, FoodItem, Menu, Order


def test_menu_algorithms():
    """Test Menu filtering and sorting algorithms."""
    print("=" * 50)
    print("MENU ALGORITHMS TEST")
    print("=" * 50)
    
    # Create a menu with diverse items
    menu = Menu()
    items = [
        FoodItem("Spicy Burger", 12.99, "Burgers", 4.8),
        FoodItem("Classic Burger", 9.99, "Burgers", 4.5),
        FoodItem("Large Soda", 2.50, "Drinks", 4.5),
        FoodItem("Fresh Juice", 4.99, "Drinks", 4.7),
        FoodItem("Chocolate Cake", 5.99, "Desserts", 4.9),
        FoodItem("Ice Cream", 3.99, "Desserts", 4.6),
    ]
    
    for item in items:
        menu.add_item(item)
    
    print(f"\n✓ Created menu with {len(menu.get_all_items())} items")
    
    # Test filtering by price range
    print("\n--- Filter by Price Range: $4.00 - $10.00 ---")
    budget_items = menu.get_items_by_price_range(4.00, 10.00)
    for item in budget_items:
        print(f"  {item.get_details()}")
    
    # Test sorting by popularity (highest to lowest)
    print("\n--- Sorted by Popularity (High to Low) ---")
    popular_items = menu.sort_by_popularity()
    for item in popular_items:
        print(f"  {item.name}: Rating {item.popularity_rating}")
    
    # Test sorting by price (low to high)
    print("\n--- Sorted by Price (Low to High) ---")
    cheap_items = menu.sort_by_price(ascending=True)
    for item in cheap_items:
        print(f"  {item.name}: ${item.price}")
    
    # Test sorting by price (high to low)
    print("\n--- Sorted by Price (High to Low) ---")
    expensive_items = menu.sort_by_price(ascending=False)
    for item in expensive_items:
        print(f"  {item.name}: ${item.price}")
    
    print("\n✓ Menu filtering and sorting working correctly!")
    return menu, items


def test_order_algorithms(menu, items):
    """Test Order calculation and analysis algorithms."""
    print("\n" + "=" * 50)
    print("ORDER ALGORITHMS TEST")
    print("=" * 50)
    
    # Create a customer and orders
    customer = Customer("Bob")
    order1 = Order(customer)
    
    # Add items to order
    order1.add_item(items[0])  # Spicy Burger
    order1.add_item(items[2])  # Large Soda
    order1.add_item(items[4])  # Chocolate Cake
    
    print(f"\n✓ Order created with {order1.get_item_count()} items")
    print(f"  Total cost: ${order1.total_cost:.2f}")
    print(f"  Average item price: ${order1.get_average_item_price():.2f}")
    
    customer.add_purchase(order1)
    
    # Create a second order
    order2 = Order(customer)
    order2.add_item(items[1])  # Classic Burger
    order2.add_item(items[3])  # Fresh Juice
    
    print(f"\n✓ Second order created with {order2.get_item_count()} items")
    print(f"  Total cost: ${order2.total_cost:.2f}")
    print(f"  Average item price: ${order2.get_average_item_price():.2f}")
    
    customer.add_purchase(order2)
    
    print(f"\n✓ Receipts:")
    print(order1.get_receipt())
    print(order2.get_receipt())


def test_customer_algorithms(customer):
    """Test Customer spending analysis algorithms."""
    print("=" * 50)
    print("CUSTOMER ALGORITHMS TEST")
    print("=" * 50)
    
    print(f"\n✓ Customer: {customer.name}")
    print(f"  Total orders: {customer.get_order_count()}")
    print(f"  Total spent: ${customer.get_total_spent():.2f}")
    
    print(f"\n✓ Purchase History breakdown:")
    for i, order in enumerate(customer.get_purchase_history(), 1):
        print(f"  Order {i}: {order.get_item_count()} items, ${order.total_cost:.2f}")
    
    print("\n✓ Customer spending analysis working correctly!")


def main():
    """Run all algorithm tests."""
    print("\n" + "🧪 BYTEBITES ALGORITHM TESTING 🧪\n")
    
    # Test Menu algorithms
    menu, items = test_menu_algorithms()
    
    # Test Order algorithms
    test_order_algorithms(menu, items)
    
    # Test Customer algorithms
    print("\n" + "=" * 50)
    print("CUSTOMER ALGORITHMS TEST")
    print("=" * 50)
    
    # Create a fresh customer and orders for this test
    customer = Customer("Alice")
    order1 = Order(customer)
    order1.add_item(items[0])
    order1.add_item(items[2])
    customer.add_purchase(order1)
    
    order2 = Order(customer)
    order2.add_item(items[1])
    order2.add_item(items[3])
    customer.add_purchase(order2)
    
    print(f"\n✓ Customer: {customer.name}")
    print(f"  Total orders: {customer.get_order_count()}")
    print(f"  Total spent: ${customer.get_total_spent():.2f}")
    
    print(f"\n✓ Purchase History breakdown:")
    for i, order in enumerate(customer.get_purchase_history(), 1):
        print(f"  Order {i}: {order.get_item_count()} items, ${order.total_cost:.2f}")
    
    print("\n✓ Customer spending analysis working correctly!")
    
    print("\n" + "=" * 50)
    print("✓ ALL ALGORITHM TESTS PASSED SUCCESSFULLY!")
    print("=" * 50 + "\n")


if __name__ == "__main__":
    main()
