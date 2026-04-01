from flask import Flask
from generate_csv import generate_csv

app = Flask(__name__)

@app.route("/generate")
def generate():
    generate_csv()
    return "CSV Generated!"

if __name__ == "__main__":
    app.run(port=5000)