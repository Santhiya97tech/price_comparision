import heapq

class PriceComparisonEngine:
    def __init__(self):
        # Dictionary to map product name to a min-heap of (price, store)
        self.product_prices = {}

    def add_product(self, product_name, store_name, price):
        # Initialize heap for the product if not present
        if product_name not in self.product_prices:
            self.product_prices[product_name] = []

        # Add (price, store) to the heap
        heapq.heappush(self.product_prices[product_name], (price, store_name))
        print(f"Added {product_name}: ₹{price} at {store_name}")

    def get_best_price(self, product_name):
        # Return the store with the lowest price
        if product_name not in self.product_prices or not self.product_prices[product_name]:
            return f"No price data available for '{product_name}'"

        best_price, best_store = self.product_prices[product_name][0]
        return f"Best price for '{product_name}' is ₹{best_price} at {best_store}"

    def show_all_prices(self, product_name):
        # Return all prices sorted by lowest
        if product_name not in self.product_prices:
            return f"No data for '{product_name}'"

        return sorted(self.product_prices[product_name])  # ascending order by price


# ----------- Example Usage --------------

engine = PriceComparisonEngine()

# Add product prices
engine.add_product("iPhone 15", "Amazon", 78999)
engine.add_product("iPhone 15", "Flipkart", 79999)
engine.add_product("iPhone 15", "Apple Store", 82999)
engine.add_product("iPhone 15", "Reliance Digital", 77499)

# Get best price
print(engine.get_best_price("iPhone 15"))

# Show all prices
print("All Prices:", engine.show_all_prices("iPhone 15"))
