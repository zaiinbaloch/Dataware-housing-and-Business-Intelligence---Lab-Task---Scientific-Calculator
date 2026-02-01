from flask import Flask, render_template, request
from calculator import calculate

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None

    if request.method == "POST":
        op = request.form.get("operation")
        x = request.form.get("x")
        y = request.form.get("y")

        x = float(x) if x else None
        y = float(y) if y else None

        try:
            result = calculate(op, x, y)
        except Exception as e:
            result = f"Error: {e}"

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
