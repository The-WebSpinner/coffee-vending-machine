from flask import Flask, render_template, request

app = Flask(__name__)

# COFFEE MENU
MENU = {
    "Espresso": 50,
    "Cappuccino": 80,
    "Latte": 90,
    "Indian Filter Coffee": 40,
    "Frappe": 120,
    "Hot Chocolate": 70
}

# HOME PAGE
@app.route("/")
def home():
    return render_template("index.html")


# PAYMENT PAGE
@app.route("/payment", methods=["POST"])
def payment():
    drink = request.form.get("drink")

    if drink not in MENU:
        return "Invalid selection", 400

    price = MENU[drink]

    return render_template(
        "payment.html",
        drink=drink,
        price=price
    )


# PROCESS PAYMENT
@app.route("/pay", methods=["POST"])
def pay():
    drink = request.form.get("drink")
    amount = request.form.get("amount")

    if drink not in MENU:
        return "Invalid selection", 400

    try:
        amount = float(amount)
    except (ValueError, TypeError):
        return "Invalid amount", 400

    price = MENU[drink]

    if amount < price:
        return render_template(
            "payment.html",
            drink=drink,
            price=price,
            error="Insufficient payment!"
        )

    change = amount - price

    return render_template(
        "success.html",
        drink=drink,
        price=price,
        amount=amount,
        change=change
    )


if __name__ == "__main__":
    app.run(debug=True)