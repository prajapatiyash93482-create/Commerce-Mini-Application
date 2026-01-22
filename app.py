from flask import Flask, render_template, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "secret123"

# Mock products (no database)
products = [
    {"id": 1, "name": "Laptop", "price": 50000, "description": "Powerful laptop for work"},
    {"id": 2, "name": "Headphones", "price": 2000, "description": "Noise cancelling headphones"},
    {"id": 3, "name": "Smartphone", "price": 30000, "description": "Latest smartphone model"}
]

@app.route("/")
def home():
    return render_template("home.html", products=products)

@app.route("/product/<int:product_id>")
def product(product_id):
    item = next((p for p in products if p["id"] == product_id), None)
    return render_template("product.html", product=item)

@app.route("/add-to-cart/<int:product_id>")
def add_to_cart(product_id):
    if "cart" not in session:
        session["cart"] = []
    session["cart"].append(product_id)
    return redirect(url_for("cart"))

@app.route("/cart")
def cart():
    cart_items = []
    total = 0

    for pid in session.get("cart", []):
        product = next((p for p in products if p["id"] == pid), None)
        if product:
            cart_items.append(product)
            total += product["price"]

    return render_template("cart.html", items=cart_items, total=total)

@app.route("/checkout")
def checkout():
    return render_template("checkout.html")

if __name__ == "__main__":
    app.run(debug=True)
