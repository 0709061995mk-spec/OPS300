from flask import Flask, jsonify

app = Flask(_name_)

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "status": "success",
        "message": "Application is running v2!"
    })

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "UP"})

if _name_ == "_main_":
    app.run(host="0.0.0.0", port=8000)
