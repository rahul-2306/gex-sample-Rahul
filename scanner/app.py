import os

from flask import Flask, render_template, request, jsonify

from engine.functional import run_functional_tests
from engine.security import run_security_tests
from engine.performance import run_performance_tests

app = Flask(__name__)


@app.get("/")
def index():
    """
    Scanner home page.
    """
    return render_template("index.html")


@app.post("/scanner/run")
def run_scanner():
    """
    Executes all scanner modules and returns a JSON report.
    """

    body = request.get_json(force=True)

    base_url = body.get("base_url", "").rstrip("/")

    api_key = body.get("api_key", "")

    webhook_secret = body.get("webhook_secret", "")

    report = {
        "functional": run_functional_tests(
            base_url,
            api_key,
            webhook_secret,
        ),
        "security": run_security_tests(
            base_url,
            api_key,
            webhook_secret,
        ),
        "performance": run_performance_tests(
            base_url,
        ),
    }

    return jsonify(report)




if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 8080)),
        debug=False,
    )
