from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

data_store = []

@app.route("/")
def index():
    return render_template("dashboard.html", data=data_store)

@app.route("/send", methods=["POST"])
def receive_data():
    data = request.json
    data_store.append(data)
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)