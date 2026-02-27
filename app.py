from flask import Flask, render_template, request
import requests
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

API_KEY = os.getenv("API_KEY")

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None

    if request.method == "POST":
        amount = request.form.get("amount")
        from_currency = request.form.get("from_currency")
        to_currency = request.form.get("to_currency")

        try:
            url = f"https://v6.exchangerate-api.com/v6/{API_KEY}/pair/{from_currency}/{to_currency}/{amount}"
            response = requests.get(url)
            data = response.json()

            if data["result"] == "success":
                result = {
                    "amount": amount,
                    "from": from_currency,
                    "to": to_currency,
                    "converted": round(data["conversion_result"], 2),
                    "rate": data["conversion_rate"]
                }
            else:
                error = "Conversion failed. Please check the currency codes."

        except Exception as e:
            error = "Something went wrong. Please try again."

    return render_template("index.html", result=result, error=error)

if __name__ == "__main__":
    app.run(debug=True)
