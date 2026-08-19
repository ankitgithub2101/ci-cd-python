from flask import Flask

app = Flask(__name__)


def add(a, b):
    return a + b

def multiply(a, b):
    return a * b

@app.route("/")
def home():
    return "Hello from my CI/CD app!"
