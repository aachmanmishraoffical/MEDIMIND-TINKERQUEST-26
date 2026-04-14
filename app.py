from flask import Flask, render_template, request, jsonify
from model import load_model, MODEL_COLUMNS, FEATURE_NAMES
import numpy as np

app = Flask(__name__, static_folder="static", template_folder="templates")

model, feature_importance = load_model()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    if not data:
        return jsonify({"error": "No input data provided."}), 400

    try:
        values = [float(data[field]) for field in MODEL_COLUMNS]
    except KeyError as missing:
        return jsonify({"error": f"Missing field: {missing.args[0]}"}), 400
    except ValueError:
        return jsonify({"error": "All fields must be numeric."}), 400

    x = np.array(values).reshape(1, -1)
    try:
        probability = float(model.predict_proba(x)[0][1])
        label = int(model.predict(x)[0])
    except Exception as exc:
        return jsonify({"error": "Model prediction failed.", "details": str(exc)}), 500

    risk = "High Risk of Diabetes" if label == 1 else "Low Risk of Diabetes"
    risk_type = "high" if label == 1 else "low"
    probability_pct = round(probability * 100, 1)

    importance_list = []
    if feature_importance is not None:
        importance_list = [
            {"feature": name, "importance": round(score * 100, 1)}
            for name, score in sorted(
                zip(FEATURE_NAMES, feature_importance), key=lambda item: item[1], reverse=True
            )[:5]
        ]

    return jsonify({
        "risk": risk,
        "risk_type": risk_type,
        "probability": probability_pct,
        "feature_importance": importance_list,
    })


if __name__ == "__main__":
    app.run(debug=True, port=5000)
