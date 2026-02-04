from flask import Flask, render_template, jsonify
import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, "templates"),
    static_folder=os.path.join(BASE_DIR, "static")
)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/candles")
def candles():
    path = os.path.join(BASE_DIR, "candles.json")

    if not os.path.exists(path) or os.path.getsize(path) == 0:
        return jsonify({"result": []})

    with open(path, "r") as f:
        try:
            return jsonify(json.load(f))
        except json.JSONDecodeError:
            return jsonify({"result": []})


if __name__ == "__main__":
    print("📂 Base dir:", BASE_DIR)
    print("📂 Templates:", app.template_folder)
    app.run(debug=True)
