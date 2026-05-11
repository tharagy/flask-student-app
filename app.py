from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Welcome to Flask Class</h1>"

@app.route("/about")
def about():
    return "<h1>This is about page</h1>"

@app.route("/contact")
def contact():
    return "<h1>This is contact page</h1>"


@app.route("/student/<name>")
def student(name):
    return f"<h1>Hello {name} Welcome to flask<h1>"

@app.route('/square/<int:number>')
def square(number):
    result = number * number
    return f'Square is {result}'

@app.route('/round/<int:number>')
def round(number):
    result = number ** 3
    return f'round is {result}'

@app.route('/greet/<name>/<int:age>')
def greet(name, age):
    return f'Hi {name}! You are {age} years old.'



if __name__ == "__main__":
    app.run(debug=True)