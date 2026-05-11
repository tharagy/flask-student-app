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


@app.route("/square/<int:number>")
def square(number):
    result = number * number
    return "<h1>Square is {result}</h1>"



if __name__ == "__main__":
    app.run(debug=True)