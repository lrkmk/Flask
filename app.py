from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello():
    return "Hello, Flask!11as221"

if __name__ == "__main__":
    app.run()