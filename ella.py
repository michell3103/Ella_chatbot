from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json.get("message", "").strip().lower()
    response = ""
    session = request.json.get("session", {})

    # Greeting
    if user_input in ["hi", "hello", "hey","how are you","hie","bonjour"]:
        response = (
            "I'm Ella, your Water Billing Assistant. Please choose an option:<br>"
            "Option 1: Water Payment<br>"
            "Option 2: Meter Reading<br>"
            "Option 3: Customer Service"
        )
        session.clear()

    # Option 1: Water Payment
    elif user_input == "1":
        response = "Please enter the currency you want to use (USD or ZIG):"
        session["step"] = "currency"

    elif session.get("step") == "currency":
        if user_input in ["usd", "zig"]:
            session["currency"] = user_input.upper()
            response = "Please enter your 4-digit meter number:"
            session["step"] = "meter"
        else:
            response = "Invalid currency. Please choose USD or ZIG."

    elif session.get("step") == "meter":
        if user_input.isdigit() and len(user_input) == 4:
            session["meter_number"] = user_input
            response = "Please enter the amount you want to pay:"
            session["step"] = "amount"
        else:
            response = "Invalid input. Please enter a 4-digit meter number."

    elif session.get("step") == "amount":
        try:
            amount = float(user_input)
            meter = session.get("meter_number")
            currency = session.get("currency")
            response = f"Payment of {amount:.2f} {currency} for meter {meter} was successful. "
            session.clear()
        except ValueError:
            response = "Invalid amount. Please enter a numeric value (e.g., 12.50)."

    # Option 2: Meter Reading
    elif user_input == "2":
        response = "Please enter your 4-digit meter number:"
        session["step"] = "reading_meter"

    elif session.get("step") == "reading_meter":
        if user_input.isdigit() and len(user_input) == 4:
            response = f"Your current meter reading is: 4231 m³ for meter {user_input}."
            session.clear()
        else:
            response = "Invalid meter number. Please enter a 4-digit number."

    # Option 3: Customer Service
    elif user_input == "3":
        response = "Our service is currently unavailable. Please visit our nearest branch."

    else:
        response = "Sorry, I only respond to water-related queries. Please choose a valid option."

    return jsonify({"response": response, "session": session})


if __name__ == "__main__":
    app.run(debug=True)
