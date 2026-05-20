from flask import Flask, render_template, request, jsonify
import datetime
import random

app = Flask(__name__)

QUOTES = [
    "Spec good. Team happy.",
    "No spec, much confusion.",
    "Test make bug run away!",
    "Plan before code, like fire before cook.",
    "Caveman love pipeline!"
]

THEMES = [
    ("#000", "#ff0", "#0ff"),
    ("#222", "#f0f", "#0f0"),
    ("#111", "#fff", "#f00"),
    ("#333", "#0ff", "#ff0")
]

ANIMAL_IMAGES = [
    "https://placebear.com/180/120",
    "https://random.dog/woof.jpg",
    "https://randomfox.ca/images/1.jpg",
    "https://loremflickr.com/180/120/animal"
]

@app.route("/")
def home():
    theme = random.choice(THEMES)
    animals = random.sample(ANIMAL_IMAGES, 4)
    return render_template("index.html", theme=theme, animals=animals)

@app.route("/quote")
def quote():
    return jsonify({"quote": random.choice(QUOTES)})

@app.route("/log")
def show_log():
    try:
        with open("visit_log.txt", "r") as f:
            log_content = f.read()
    except FileNotFoundError:
        log_content = "No visits logged yet."
    return f"<pre style='background:#222;color:#0ff;padding:16px;border-radius:8px;'>{log_content}</pre>"

if __name__ == "__main__":
    app.run(debug=True)
