"""
ByteBites Test Suite

This module contains pytest tests for the ByteBites system.
Tests cover core functionality, edge cases, and integration scenarios.
"""

import pytest
from models import Customer, FoodItem, Menu, Order


class TestFoodItem:
    """Tests for FoodItem class."""
    
    def test_fooditem_creation(self):
        """Verify that a FoodItem stores name, price, category, and rating correctly."""
        item = FoodItem("Spicy Burger", 12.99, "Burgers", 4.8)
        assert item.name == "Spicy Burger"
        assert item.price == 12.99
        assert item.category == "Burgers"
        assert item.popularity_rating == 4.8
    
    def test_fooditem_get_details(self):
        """Verify that get_details() returns a formatted string with all item information."""
        item = FoodItem("Spicy Burger", 12.99, "Burgers", 4.8)
        details = item.get_details()
        assert "Spicy Burger" in details
        assert "12.99" in details
        assert "Burgers" in details
        assert "4.8" in details
    
    def test_fooditem_update_rating(self):
        """Verify that update_rating() changes the popularity rating."""
        item = FoodItem("Spicy Burger", 12.99, "Burgers", 4.8)
        item.update_rating(4.9)
        assert item.popularity_rating == 4.9


class TestMenu:
    """Tests for Menu class."""
    
    @pytest.fixture
    def sample_menu(self):
        """Create a menu with diverse items for testing."""
        menu = Menu()
        menu.add_item(FoodItem("Spicy Burger", 12.99, "Burgers", 4.8))
        menu.add_item(FoodItem("Classic Burger", 9.99, "Burgers", 4.5))
        menu.add_item(FoodItem("Large Soda", 2.50, "Drinks", 4.5))
        menu.add_item(FoodItem("Fresh Juice", 4.99, "Drinks", 4.7))
        menu.add_item(FoodItem("Chocolate Cake", 5.99, "Desserts", 4.9))
        return menu
    
    def test_menu_add_item(self, sample_menu):
        """Verify that add_item() adds an item to the menu."""
        initial_count = len(sample_menu.get_all_items())
        new_item = FoodItem("Ice Cream", 3.99, "Desserts", 4.6)
        sample_menu.add_item(new_item)
        assert len(sample_menu.get_all_items()) == initial_count + 1
        assert new_item in sample_menu.get_all_items()
    
    def test_menu_remove_item(self, sample_menu):
        """Verify that remove_item() removes an item from the menu."""
        items = sample_menu.get_all_items()
        item_to_remove = items[0]
        initial_count = len(items)
        
        sample_menu.remove_item(item_to_remove)
        assert len(sample_menu.get_all_items()) == initial_count - 1
        assert item_to_remove not in sample_menu.get_all_items()
    
    def test_menu_remove_nonexistent_item(self, sample_menu):
        """Verify that removing a non-existent item does not raise an error."""
        initial_count = len(sample_menu.get_all_items())
        nonexistent_item = FoodItem("Mythical Burger", 99.99, "Fantasy", 5.0)
        
        # Should not raise an error
        sample_menu.remove_item(nonexistent_item)
        assert len(sample_menu.get_all_items()) == initial_count
    
    def test_menu_get_items_by_category(self, sample_menu):
        """Verify that filtering by category returns only items in that category."""
        burgers = sample_menu.get_items_by_category("Burgers")
        assert len(burgers) == 2
        assert all(item.category == "Burgers" for item in burgers)
        
        drinks = sample_menu.get_items_by_category("Drinks")
        assert len(drinks) == 2
        assert all(item.category == "Drinks" for item in drinks)
    
    def test_menu_get_items_by_category_empty(self, sample_menu):
        """Verify that filtering by non-existent category returns empty list."""
        pizza = sample_menu.get_items_by_category("Pizza")
        assert pizza == []
    
    def test_menu_get_items_by_price_range(self, sample_menu):
        """Verify that filtering by price range returns items within the bounds."""
        budget_items = sample_menu.get_items_by_price_range(4.00, 10.00)
        assert len(budget_items) == 3
        assert all(4.00 <= item.price <= 10.00 for item in budget_items)
    
    def test_menu_get_items_by_price_range_empty(self, sample_menu):
        """Verify that filtering by non-overlapping price range returns empty list."""
        expensive = sample_menu.get_items_by_price_range(100.00, 200.00)
        assert expensive == []
    
    def test_menu_sort_by_popularity(self, sample_menu):
        """Verify that items are sorted by popularity rating in descending order."""
        sorted_items = sample_menu.sort_by_popularity()
        ratings = [item.popularity_rating for item in sorted_items]
        assert ratings == sorted(ratings, reverse=True)
    
    def test_menu_sort_by_price_ascending(self, sample_menu):
        """Verify that items are sorted by price in ascending order."""
        sorted_items = sample_menu.sort_by_price(ascending=True)
        prices = [item.price for item in sorted_items]
        assert prices == sorted(prices)
    
    def test_menu_sort_by_price_descending(self, sample_menu):
        """Verify that items are sorted by price in descending order."""
        sorted_items = sample_menu.sort_by_price(ascending=False)
        prices = [item.price for item in sorted_items]
        assert prices == sorted(prices, reverse=True)


class TestOrder:
    """Tests for Order class."""
    
    @pytest.fixture
    def sample_customer(self):
        """Create a sample customer for testing."""
        return Customer("Alice")
    
    @pytest.fixture
    def sample_items(self):
        """Create sample food items for testing."""
        return [
            FoodItem("Spicy Burger", 12.99, "Burgers", 4.8),
            FoodItem("Large Soda", 2.50, "Drinks", 4.5),
            FoodItem("Chocolate Cake", 5.99, "Desserts", 4.9),
        ]
    
    def test_order_creation(self, sample_customer):
        """Verify that an Order initializes with a customer and empty item list."""
        order = Order(sample_customer)
        assert order.customer == sample_customer
        assert order.items == []
        assert order.total_cost == 0.0
    
    def test_order_add_single_item(self, sample_customer, sample_items):
        """Verify that adding a single item updates the order total correctly."""
        order = Order(sample_customer)
        order.add_item(sample_items[0])
        
        assert len(order.items) == 1
        assert order.total_cost == 12.99
    
    def test_order_add_multiple_items(self, sample_customer, sample_items):
        """Verify that adding multiple items calculates the correct total."""
        order = Order(sample_customer)
        order.add_item(sample_items[0])  # $12.99
        order.add_item(sample_items[1])  # $2.50
        order.add_item(sample_items[2])  # $5.99
        
        assert len(order.items) == 3
        assert order.total_cost == pytest.approx(21.48)
    
    def test_order_total_is_zero_when_empty(self, sample_customer):
        """Verify that an empty order has a total cost of $0.00."""
        order = Order(sample_customer)
        assert order.total_cost == 0.0
    
    def test_order_remove_item(self, sample_customer, sample_items):
        """Verify that removing an item recalculates the total correctly."""
        order = Order(sample_customer)
        order.add_item(sample_items[0])  # $12.99
        order.add_item(sample_items[1])  # $2.50
        
        assert order.total_cost == pytest.approx(15.49)
        
        order.remove_item(sample_items[1])
        assert len(order.items) == 1
        assert order.total_cost == pytest.approx(12.99)
    
    def test_order_remove_nonexistent_item(self, sample_customer, sample_items):
        """Verify that removing a non-existent item does not change the order."""
        order = Order(sample_customer)
        order.add_item(sample_items[0])
        initial_total = order.total_cost
        
        nonexistent_item = FoodItem("Pizza", 10.00, "Pizza", 5.0)
        order.remove_item(nonexistent_item)
        
        assert order.total_cost == initial_total
        assert len(order.items) == 1
    
    def test_order_calculate_total(self, sample_customer, sample_items):
        """Verify that calculate_total() returns the correct sum."""
        order = Order(sample_customer)
        order.add_item(sample_items[0])
        order.add_item(sample_items[2])
        
        total = order.calculate_total()
        assert total == pytest.approx(18.98)
    
    def test_order_get_item_count(self, sample_customer, sample_items):
        """Verify that get_item_count() returns the correct number of items."""
        order = Order(sample_customer)
        assert order.get_item_count() == 0
        
        order.add_item(sample_items[0])
        assert order.get_item_count() == 1
        
        order.add_item(sample_items[1])
        assert order.get_item_count() == 2
    
    def test_order_get_average_item_price(self, sample_customer, sample_items):
        """Verify that average item price is calculated correctly."""
        order = Order(sample_customer)
        order.add_item(sample_items[0])  # $12.99
        order.add_item(sample_items[1])  # $2.50
        
        average = order.get_average_item_price()
        expected_average = (12.99 + 2.50) / 2
        assert average == pytest.approx(expected_average)
    
    def test_order_get_average_item_price_empty(self, sample_customer):
        """Verify that average price returns 0 for an empty order."""
        order = Order(sample_customer)
        assert order.get_average_item_price() == 0.0
    
    def test_order_get_receipt(self, sample_customer, sample_items):
        """Verify that get_receipt() returns a formatted receipt with all items and total."""
        order = Order(sample_customer)
        order.add_item(sample_items[0])
        order.add_item(sample_items[1])
        
        receipt = order.get_receipt()
        assert "Alice" in receipt
        assert "Spicy Burger" in receipt
        assert "Large Soda" in receipt
        assert "15.49" in receipt  # $12.99 + $2.50 = $15.49


class TestCustomer:
    """Tests for Customer class."""
    
    def test_customer_creation(self):
        """Verify that a Customer initializes with a name and empty purchase history."""
        customer = Customer("Bob")
        assert customer.name == "Bob"
        assert customer.purchase_history == []
    
    def test_customer_add_purchase(self):
        """Verify that add_purchase() stores an order in the purchase history."""
        customer = Customer("Bob")
        order = Order(customer)
        
        customer.add_purchase(order)
        assert len(customer.purchase_history) == 1
        assert customer.purchase_history[0] == order
    
    def test_customer_get_purchase_history(self):
        """Verify that get_purchase_history() returns all stored orders."""
        customer = Customer("Bob")
        order1 = Order(customer)
        order2 = Order(customer)
        
        customer.add_purchase(order1)
        customer.add_purchase(order2)
        
        history = customer.get_purchase_history()
        assert len(history) == 2
        assert order1 in history
        assert order2 in history
    
    def test_customer_get_order_count(self):
        """Verify that get_order_count() returns the correct number of orders."""
        customer = Customer("Bob")
        assert customer.get_order_count() == 0
        
        order1 = Order(customer)
        customer.add_purchase(order1)
        assert customer.get_order_count() == 1
        
        order2 = Order(customer)
        customer.add_purchase(order2)
        assert customer.get_order_count() == 2
    
    def test_customer_get_total_spent(self):
        """Verify that get_total_spent() sums all order totals correctly."""
        customer = Customer("Bob")
        
        order1 = Order(customer)
        item1 = FoodItem("Burger", 10.00, "Burgers", 4.5)
        order1.add_item(item1)
        customer.add_purchase(order1)
        
        order2 = Order(customer)
        item2 = FoodItem("Soda", 3.00, "Drinks", 4.0)
        order2.add_item(item2)
        customer.add_purchase(order2)
        
        total_spent = customer.get_total_spent()
        assert total_spent == pytest.approx(13.00)
    
    def test_customer_get_total_spent_empty(self):
        """Verify that get_total_spent() returns 0 for a customer with no orders."""
        customer = Customer("Bob")
        assert customer.get_total_spent() == 0.0


class TestIntegration:
    """Integration tests for the complete ByteBites system."""
    
    def test_complete_workflow(self):
        """Verify a complete customer workflow: browse, filter, order, and track spending."""
        # Setup: Create menu
        menu = Menu()
        menu.add_item(FoodItem("Spicy Burger", 12.99, "Burgers", 4.8))
        menu.add_item(FoodItem("Classic Burger", 9.99, "Burgers", 4.5))
        menu.add_item(FoodItem("Large Soda", 2.50, "Drinks", 4.5))
        menu.add_item(FoodItem("Fresh Juice", 4.99, "Drinks", 4.7))
        menu.add_item(FoodItem("Chocolate Cake", 5.99, "Desserts", 4.9))
        
        # Customer browses burger category
        burgers = menu.get_items_by_category("Burgers")
        assert len(burgers) == 2
        
        # Customer sorts menu by popularity
        popular_items = menu.sort_by_popularity()
        assert popular_items[0].name == "Chocolate Cake"
        
        # Customer creates an order
        customer = Customer("Carol")
        order = Order(customer)
        
        # Customer adds items to their order
        order.add_item(burgers[0])  # Spicy Burger
        order.add_item(menu.get_items_by_category("Drinks")[0])  # Large Soda
        
        # Customer completes purchase
        customer.add_purchase(order)
        
        # Verify purchase was recorded
        assert customer.get_order_count() == 1
        assert customer.get_total_spent() == pytest.approx(15.49)
    
    def test_multiple_customer_orders(self):
        """Verify that multiple customers can place independent orders."""
        # Setup
        customer1 = Customer("David")
        customer2 = Customer("Emma")
        
        item1 = FoodItem("Burger", 10.00, "Burgers", 4.5)
        item2 = FoodItem("Soda", 3.00, "Drinks", 4.0)
        
        # Customer 1 places order
        order1 = Order(customer1)
        order1.add_item(item1)
        customer1.add_purchase(order1)
        
        # Customer 2 places order
        order2 = Order(customer2)
        order2.add_item(item1)
        order2.add_item(item2)
        customer2.add_purchase(order2)
        
        # Verify independence
        assert customer1.get_total_spent() == pytest.approx(10.00)
        assert customer2.get_total_spent() == pytest.approx(13.00)
        assert customer1.get_order_count() == 1
        assert customer2.get_order_count() == 1


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
