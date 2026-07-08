from flask import Flask, render_template, request,jsonify

app = Flask(__name__)
@app.route('/')
def home():
   return "Hello, World!"
    #return render_template('index.html')

@app.route('/about')
def about():
    return "This is the about page."

@app.route('/greet', methods=['POST'])
def greet():
    name = request.form['name']
    return f"Hello, {name}!"

@app.route("/login", methods=["POST"])
def login():

    data = request.get_json()

    print(data)

    return {
        "message": "Login Success",
        "data": data
    }

@app.route("/api/user")
def user():
    data = {
        "name": "Pratap",
        "age": 25
    }
    return jsonify(data)

@app.route("/user/<name>")
def userfromUrl(name):
    return f"Hello {name}"

@app.route("/users", methods=["GET"])
def get_users():
    return "All Users"

@app.route("/square/<number>")
def square(number):
    result = int(number) ** 2
    return f"The square of {number} is {result}"
#app.run(debug=True) 
app.run(host="0.0.0.0", port=5000, debug=True)
