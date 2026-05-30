from flask import Flask, render_template, request, jsonify
import pandas as pd
import os
from datetime import datetime

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE_DIR, "sales_records.csv")

# Create CSV file if not exists
if not os.path.exists(CSV_FILE):

    df = pd.DataFrame(columns=[
        "Date",
        "Customer Name",
        "Product",
        "Quantity",
        "Price",
        "Total"
    ])

    df.to_csv(CSV_FILE, index=False)


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/add_sale', methods=['POST'])
def add_sale():

    try:

        data = request.get_json()

        customer_name = data['customer_name']
        product = data['product']
        quantity = int(data['quantity'])
        price = float(data['price'])

        total = quantity * price

        new_data = {
            "Date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "Customer Name": customer_name,
            "Product": product,
            "Quantity": quantity,
            "Price": price,
            "Total": total
        }

        df = pd.read_csv(CSV_FILE)

        df = pd.concat([df, pd.DataFrame([new_data])], ignore_index=True)

        df.to_csv(CSV_FILE, index=False)

        grand_total = df["Total"].sum()

        return jsonify({
            "success": True,
            "message": "Sale added successfully",
            "sale_total": total,
            "grand_total": grand_total
        })

    except Exception as e:

        return jsonify({
            "success": False,
            "message": str(e)
        })


@app.route('/get_sales')
def get_sales():

    try:

        df = pd.read_csv(CSV_FILE)

        sales = df.to_dict(orient='records')

        grand_total = df["Total"].sum()

        return jsonify({
            "sales": sales,
            "grand_total": grand_total
        })

    except Exception as e:

        return jsonify({
            "sales": [],
            "grand_total": 0,
            "error": str(e)
        })


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)