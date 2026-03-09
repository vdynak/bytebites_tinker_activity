# ByteBites Specification

## Client Feature Request

We need to build the backend logic for the ByteBites app. The system needs to manage our customers, tracking their names and their past purchase history so the system can verify they are real users.

These customers need to browse specific food items (like a "Spicy Burger" or "Large Soda"), so we must track the name, price, category, and popularity rating for every item we sell.

We also need a way to manage the full collection of items — a digital list that holds all items and lets us filter by category such as "Drinks" or "Desserts".

Finally, when a user picks items, we need to group them into a single transaction. This transaction object should store the selected items and compute the total cost.

## Candidate Classes

1. **Customer** - Represents a user of the system, including their name and purchase history
2. **FoodItem** - Represents a food item with properties like name, price, category, and popularity rating
3. **Menu** - Represents the collection of all items available and provides filtering capabilities by category
4. **Order** - Represents a purchase order that groups selected items and calculates the total cost

## UML Class Diagram

```
┌──────────────────────────────────────────┐
│              CUSTOMER                    │
├──────────────────────────────────────────┤
│ Attributes:                              │
│  - name: str                             │
│  - purchase_history: list[Order]         │
├──────────────────────────────────────────┤
│ Methods:                                 │
│  + add_purchase(order: Order)            │
│  + get_purchase_history()                │
└──────────────────────────────────────────┘
           │
           │ creates many
           ▼
┌──────────────────────────────────────────┐
│               ORDER                      │
├──────────────────────────────────────────┤
│ Attributes:                              │
│  - customer: Customer                    │
│  - items: list[FoodItem]                 │
│  - total_cost: float                     │
├──────────────────────────────────────────┤
│ Methods:                                 │
│  + add_item(item: FoodItem)              │
│  + remove_item(item: FoodItem)           │
│  + calculate_total()                     │
│  + get_receipt()                         │
└──────────────────────────────────────────┘
           │
           │ contains many
           ▼
┌──────────────────────────────────────────┐
│             FOODITEM                     │
├──────────────────────────────────────────┤
│ Attributes:                              │
│  - name: str                             │
│  - price: float                          │
│  - category: str                         │
│  - popularity_rating: float              │
├──────────────────────────────────────────┤
│ Methods:                                 │
│  + get_details()                         │
│  + update_rating(new_rating: float)      │
└──────────────────────────────────────────┘
           ▲
           │ stores many
           │
┌──────────────────────────────────────────┐
│              MENU                        │
├──────────────────────────────────────────┤
│ Attributes:                              │
│  - items: list[FoodItem]                 │
├──────────────────────────────────────────┤
│ Methods:                                 │
│  + add_item(item: FoodItem)              │
│  + remove_item(item: FoodItem)           │
│  + get_items_by_category(category: str)  │
│  + get_all_items()                       │
└──────────────────────────────────────────┘
```

## Class Roles

- **Customer**: Maintains user identity and purchase history for verification and order tracking.
- **FoodItem**: Encapsulates food product data (name, price, category, rating) available for purchase.
- **Menu**: Manages the complete inventory of food items and provides filtering by category.
- **Order**: Represents a single purchase order that groups selected items and calculates the total cost.
