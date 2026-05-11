from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Welcome to Flask Class</h1>"

@app.route("/about")
def about():
    return "This is about page"

@app.route("/contact")
def contact():
    return "This is contact page"


@app.route("/student/<name>")
def student(name):
    return f"Hello {name} Welcome to flask"



if __name__ == "__main__":
    app.run(debug=True)