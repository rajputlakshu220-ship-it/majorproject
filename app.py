from flask import Flask, request, jsonify, render_template
from pymongo import MongoClient
from datetime import datetime
from bson import ObjectId

app = Flask(__name__)

# MongoDB Connection
client = MongoClient(
    "mongodb://localhost:27017/",
    serverSelectionTimeoutMS=3000
)

db = client["VerifyAI"]
reports = db["product_reports"]

# Check MongoDB Connection
try:
    client.admin.command('ping')
    print("MongoDB Connected Successfully!")
except Exception as e:
    print("MongoDB Connection Failed:", e)

# Home Page
@app.route("/")
def home():
    return render_template("home.html")

# Check Product Page
@app.route("/check-product")
def check_product():
    return render_template("check_product.html")

# Report Page (GET + POST)
@app.route("/report", methods=["GET", "POST"])
def report():
    if request.method == "POST":
        
        data =request.form.to_dict()

        report_data = {
            "product_name": data.get("product_name"),
            "brand": data.get("brand"),
            "batch_number": data.get("batch_number"),
            "description": data.get("description"),
            "created_at": datetime.now()
        }

        if not report_data["product_name"]:
            return jsonify({
                "error": "Product name is required"
            }), 400

        try:
            result = reports.insert_one(report_data)
            return jsonify({
                "message": "Report saved successfully!",
                "id": str(result.inserted_id)
            }), 201
        except Exception as e:
            return jsonify({
                "error": str(e)
            }), 500

    # Display Report Page (GET request)
    return render_template("report.html")

# Alternatives Page
@app.route("/alternatives")
def alternatives():
    return render_template("alternative.html")

# About Page
@app.route("/about")
def about():
    return render_template("about.html")

# Run Flask Application
if __name__ == "__main__":
    app.run(debug=True)