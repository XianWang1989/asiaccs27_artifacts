from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html", param1="Hello from Flask")

# Required to serve static files (in development)
if __name__ == "__main__":
    app.run(debug=True)
