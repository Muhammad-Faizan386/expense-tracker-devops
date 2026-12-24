from flask import Flask, jsonify, request

app = Flask(__name__)

expenses = [
    {"id": 1, "title": "Groceries", "amount": 45.50},
    {"id": 2, "title": "Bus pass", "amount": 20.00},
]


@app.route("/health")
def health():
    return jsonify({"status": "ok"})


@app.route("/expenses", methods=["GET"])
def list_expenses():
    return jsonify(expenses)


@app.route("/expenses", methods=["POST"])
def add_expense():
    data = request.get_json()
    new_expense = {
        "id": len(expenses) + 1,
        "title": data["title"],
        "amount": data["amount"],
    }
    expenses.append(new_expense)
    return jsonify(new_expense), 201


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
