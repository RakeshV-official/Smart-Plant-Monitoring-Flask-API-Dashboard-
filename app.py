from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

@app.route("/")
def dashboard():
    soil = random.randint(20, 90)
    temp = random.randint(20, 40)
    water = random.randint(10, 100)
    return render_template("dashboard.html", soil=soil, temp=temp, water=water)

@app.route("/pump", methods=["POST"])
def pump():
    status = request.json["status"]
    return jsonify({"message": f"Pump turned {status}"})

if __name__ == "__main__":
    app.run(debug=True)
