import streamlit as st
import heapq

# -------------------------------
# Price Comparison Engine Class
# -------------------------------
class PriceComparisonEngine:
    def __init__(self):
        # Dictionary to map product name -> min-heap of (price, store)
        self.product_prices = {}

    def add_product(self, product_name, store_name, price):
        # Initialize heap for the product if not present
        if product_name not in self.product_prices:
            self.product_prices[product_name] = []
        # Add (price, store) tuple
        heapq.heappush(self.product_prices[product_name], (price, store_name))

    def get_best_price(self, product_name):
        if product_name not in self.product_prices or not self.product_prices[product_name]:
            return None
        best_price, best_store = self.product_prices[product_name][0]
        return best_price, best_store

    def show_all_prices(self, product_name):
        if product_name not in self.product_prices or not self.product_prices[product_name]:
            return []
        return sorted(self.product_prices[product_name])  # Sort by price ascending


# -------------------------------
# Streamlit App
# -------------------------------
st.set_page_config(page_title="Price Comparison Engine", page_icon="💰", layout="centered")

st.title("💰 Price Comparison Engine")
st.write("Compare product prices across multiple stores using a simple min-heap engine.")

# Initialize engine in Streamlit session
if "engine" not in st.session_state:
    st.session_state.engine = PriceComparisonEngine()

# -------------------------------
# Input Section
# -------------------------------
st.subheader("🛒 Add Product Price")

with st.form("add_product_form"):
    product_name = st.text_input("Product Name", placeholder="e.g. iPhone 15")
    store_name = st.text_input("Store Name", placeholder="e.g. Amazon")
    price = st.number_input("Price (₹)", min_value=1, step=100)
    add_btn = st.form_submit_button("Add Product")

    if add_btn:
        if product_name.strip() and store_name.strip():
            st.session_state.engine.add_product(product_name.strip(), store_name.strip(), price)
            st.success(f"✅ Added {product_name} — ₹{price} at {store_name}")
        else:
            st.warning("⚠️ Please fill all fields before adding!")

# -------------------------------
# Best Price Section
# -------------------------------
st.subheader("🏆 Get Best Price")

product_query = st.text_input("Enter Product Name to Check Best Price", placeholder="e.g. iPhone 15")

if st.button("Get Best Price"):
    result = st.session_state.engine.get_best_price(product_query.strip())
    if result:
        best_price, best_store = result
        st.success(f"Best price for **{product_query}** is **₹{best_price}** at **{best_store}** 🏬")
    else:
        st.error(f"No price data available for '{product_query}'")

# -------------------------------
# Show All Prices Section
# -------------------------------
st.subheader("📊 Show All Prices for a Product")

product_all = st.text_input("Enter Product Name to Show All Prices", placeholder="e.g. iPhone 15")

if st.button("Show All Prices"):
    prices = st.session_state.engine.show_all_prices(product_all.strip())
    if prices:
        st.write(f"### 💡 All Prices for **{product_all}** (sorted by lowest):")
        for p, store in prices:
            st.write(f"- 🏬 **{store}** — ₹{p}")
    else:
        st.info(f"No data found for '{product_all}'")

# -------------------------------
# Optional AI Insight
# -------------------------------
st.markdown("---")
st.subheader("🤖 AI Insight")

if st.button("Generate Insight"):
    insights = []
    engine_data = st.session_state.engine.product_prices
    if not engine_data:
        st.warning("Add some products first to generate insights.")
    else:
        for product, heap in engine_data.items():
            sorted_prices = sorted(heap)
            best_price, best_store = sorted_prices[0]
            avg_price = sum(p for p, _ in sorted_prices) / len(sorted_prices)
            insights.append(
                f"**{product}** — Lowest: ₹{best_price} ({best_store}), Average: ₹{avg_price:.2f}"
            )
        st.success("📈 Price Insights Generated!")
        for i in insights:
            st.write(i)
