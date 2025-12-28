from flask import Flask, render_template, redirect, url_for, session
from products import products

app = Flask(__name__)
app.secret_key = "secretkey123"


def get_cart():
    """Return cart list from session, always as a list."""
    return session.get("cart", [])


def save_cart(cart):
    """Persist cart to session."""
    session["cart"] = cart
    session.modified = True


def cart_totals(cart_items):
    """Compute total quantity and price."""
    total_qty = sum(item.get("quantity", 1) for item in cart_items)
    total_price = sum(item["price"] * item.get("quantity", 1) for item in cart_items)
    return total_qty, total_price


def find_product(product_id):
    """Find product in products list."""
    return next((p for p in products if p["id"] == product_id), None)


@app.route("/")
def index():
    cart_items = get_cart()  # if you use helpers
    cart_count, cart_total = cart_totals(cart_items)
    return render_template(
        "index.html",
        products=products,
        cart_count=cart_count,
        cart_total=cart_total,
    )


@app.route("/add_to_cart/<int:product_id>", methods=["POST", "GET"])
def add_to_cart(product_id):
    cart_items = get_cart()
    product = find_product(product_id)

    if not product:
        return redirect(url_for("index"))

    # Check if product already in cart; if yes, just bump quantity
    for item in cart_items:
        if item["id"] == product_id:
            item["quantity"] = item.get("quantity", 1) + 1
            break
    else:
        # Copy minimal fields so session does not store the original reference
        cart_items.append(
            {
                "id": product["id"],
                "name": product["name"],
                "price": product["price"],
                "variant": product.get("variant"),
                "image_emoji": product.get("image_emoji"),
                "quantity": 1,
            }
        )

    save_cart(cart_items)
    return redirect(url_for("index"))


@app.route("/cart")
def cart():
    cart_items = get_cart()
    cart_count, cart_total = cart_totals(cart_items)
    return render_template(
        "cart.html",
        cart=cart_items,
        total=cart_total,
        cart_count=cart_count,
    )


@app.route("/cart/increase/<int:product_id>", methods=["POST"])
def cart_increase(product_id):
    cart_items = get_cart()
    for item in cart_items:
        if item["id"] == product_id:
            item["quantity"] = item.get("quantity", 1) + 1
            break
    save_cart(cart_items)
    return redirect(url_for("cart"))


@app.route("/cart/decrease/<int:product_id>", methods=["POST"])
def cart_decrease(product_id):
    cart_items = get_cart()
    for item in cart_items:
        if item["id"] == product_id:
            qty = item.get("quantity", 1) - 1
            if qty <= 0:
                cart_items.remove(item)
            else:
                item["quantity"] = qty
            break
    save_cart(cart_items)
    return redirect(url_for("cart"))


@app.route("/cart/clear")
def cart_clear():
    session.pop("cart", None)
    return redirect(url_for("cart"))


@app.route("/checkout")
def checkout():
    cart_items = get_cart()
    cart_count, cart_total = cart_totals(cart_items)

    # Here you would normally create an order record in DB,
    # generate real order_id, etc.
    order_id = f"NC-{session.get('_id', '2025-0001')}"
    session.pop("cart", None)

    return render_template(
        "checkout.html",
        order_id=order_id,
        order_total=cart_total,
        current_year=2025,
    )


if __name__ == "__main__":
    app.run(debug=True)

