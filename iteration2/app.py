from flask import Flask, render_template, request
import datetime

app = Flask(__name__)

@app.route("/")
def home():
    # Log each visit with timestamp and user agent
    with open("visit_log.txt", "a") as f:
        f.write(f"{datetime.datetime.now()} - {request.remote_addr} - {request.user_agent}\n")
    return render_template("index.html")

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
