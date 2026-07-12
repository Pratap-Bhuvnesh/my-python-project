from flask import Flask, jsonify, request

app = Flask(__name__)


@app.route("/")
def home():
    return "Hello Flask"

@app.route("/hello")
def hello():
    return "Hello World"

@app.route("/about")
def about():
    return "About Page"

@app.route("/api/user")
def user():
    user = {
        "name": "Pratap",
        "age": 25
    }
    return jsonify(user)

@app.route("/user/<name>")
def userdetail(name):
    return f"Hello {name}"

@app.route("/login", methods=["POST"])
def login():
    data = request.json
    return {
        "message": "Login Success",
        "data": data
    }

app.run(debug=True)