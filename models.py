"""
ByteBites Models

This module contains the core class definitions for the ByteBites system:

1. Customer - Represents a user with name and purchase history
2. FoodItem - Represents a food product with name, price, category, and rating
3. Menu - Manages the collection of all food items and provides filtering
4. Order - Represents a purchase order with items and total cost calculation
"""


class Customer:
    """Represents a user of the ByteBites system."""
    
    def __init__(self, name):
        """Initialize a customer with a name and empty purchase history."""
        self.name = name
        self.purchase_history = []
    
    def add_purchase(self, order):
        """Add an order to the customer's purchase history."""
        self.purchase_history.append(order)
    
    def get_purchase_history(self):
        """Return the customer's purchase history."""
        return self.purchase_history
    
    def get_order_count(self):
        """Return the total number of orders placed by this customer."""
        return len(self.purchase_history)
    
    def get_total_spent(self):
        """Calculate the total amount spent across all orders."""
        return sum(order.total_cost for order in self.purchase_history)


class FoodItem:
    """Represents a food item available for purchase."""
    
    def __init__(self, name, price, category, popularity_rating):
        """Initialize a food item with name, price, category, and popularity rating."""
        self.name = name
        self.price = price
        self.category = category
        self.popularity_rating = popularity_rating
    
    def get_details(self):
        """Return a string with the item's details."""
        return f"{self.name} - ${self.price} ({self.category}) - Rating: {self.popularity_rating}"
    
    def update_rating(self, new_rating):
        """Update the item's popularity rating."""
        self.popularity_rating = new_rating


class Menu:
    """Manages the collection of all food items."""
    
    def __init__(self):
        """Initialize an empty menu."""
        self.items = []
    
    def add_item(self, item):
        """Add a food item to the menu."""
        self.items.append(item)
    
    def remove_item(self, item):
        """Remove a food item from the menu."""
        if item in self.items:
            self.items.remove(item)
    
    def get_items_by_category(self, category):
        """Return a list of items matching the specified category."""
        return [item for item in self.items if item.category == category]
    
    def get_all_items(self):
        """Return all items in the menu."""
        return self.items
    
    def get_items_by_price_range(self, min_price, max_price):
        """Return items within the specified price range (inclusive)."""
        return [item for item in self.items if min_price <= item.price <= max_price]
    
    def sort_by_popularity(self):
        """Return items sorted by popularity rating (highest to lowest)."""
        return sorted(self.items, key=lambda item: item.popularity_rating, reverse=True)
    
    def sort_by_price(self, ascending=True):
        """Return items sorted by price. ascending=True sorts low to high, False sorts high to low."""
        return sorted(self.items, key=lambda item: item.price, reverse=not ascending)


class Order:
    """Represents a purchase order containing selected items."""
    
    def __init__(self, customer):
        """Initialize an order for a customer with an empty item list."""
        self.customer = customer
        self.items = []
        self.total_cost = 0.0
    
    def add_item(self, item):
        """Add a food item to the order."""
        self.items.append(item)
        self.calculate_total()
    
    def remove_item(self, item):
        """Remove a food item from the order."""
        if item in self.items:
            self.items.remove(item)
            self.calculate_total()
    
    def calculate_total(self):
        """Calculate the total cost of all items in the order."""
        self.total_cost = sum(item.price for item in self.items)
        return self.total_cost
    
    def get_receipt(self):
        """Return a string representation of the order receipt."""
        receipt = f"Order for {self.customer.name}\n"
        receipt += "-" * 40 + "\n"
        for item in self.items:
            receipt += f"{item.name}: ${item.price}\n"
        receipt += "-" * 40 + "\n"
        receipt += f"Total: ${self.total_cost:.2f}\n"
        return receipt
    
    def get_item_count(self):
        """Return the number of items in this order."""
        return len(self.items)
    
    def get_average_item_price(self):
        """Calculate and return the average price of items in this order."""
        if len(self.items) == 0:
            return 0.0
        return self.total_cost / len(self.items)
