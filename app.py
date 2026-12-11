from flask import Flask, jsonify, request, render_template

from src.analyzer import analyze_requirement
from src.validation import validate_requirement
from schemas.output_schema import AnalysisError


app = Flask(__name__)


@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")


@app.route("/health", methods=["GET"])
def health_check():
    return jsonify({
        "status": "healthy"
    }), 200


@app.route("/analyze", methods=["POST"])
def analyze():
    # Read JSON request body.
    payload = request.get_json(silent=True)

    # Extract requirement from the JSON object.
    raw_input = (
        payload.get("requirement")
        if isinstance(payload, dict)
        else None
    )

    # Validate input before analysis.
    validation_result = validate_requirement(raw_input)

    if isinstance(validation_result, AnalysisError):
        return jsonify(validation_result.model_dump()), 400

    # Run the analyzer only after successful validation.
    result = analyze_requirement(validation_result.requirement)

    return jsonify(result.model_dump()), 200


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
