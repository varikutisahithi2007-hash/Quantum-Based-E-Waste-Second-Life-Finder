from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/assessment")
def assessment():
    return render_template("assessment.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    device_name = request.form.get("device_name")
    device_type = request.form.get("device_type")
    age = request.form.get("age")
    condition = request.form.get("condition")
    details = request.form.get("details")

    # Temporary basic recommendation.
    # We will replace this with Qiskit optimization later.
    if condition in ["Excellent", "Good"]:
        recommendation = "Reuse"
    elif condition == "Average":
        recommendation = "Repair"
    else:
        recommendation = "Recycle"

    return render_template(
        "result.html",
        device_name=device_name,
        device_type=device_type,
        age=age,
        condition=condition,
        details=details,
        recommendation=recommendation
    )


if __name__ == "__main__":
    app.run(debug=True)