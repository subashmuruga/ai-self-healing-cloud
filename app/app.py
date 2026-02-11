from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def home():
    return "AI Self-Healing Cloud Infrastructure Running 🚀"

@app.route("/crash")
def crash():
    os._exit(1)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
