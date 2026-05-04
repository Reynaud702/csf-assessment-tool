"""Flask application factory for the CSF 2.0 assessment tool."""
from __future__ import annotations

import io
import json
from datetime import datetime, timezone

from flask import Flask, jsonify, render_template, request, send_file

from .data.questions import FUNCTIONS, QUESTIONS, by_function
from .scoring import score


def create_app() -> Flask:
    app = Flask(__name__)

    @app.route("/")
    def index():
        return render_template(
            "index.html",
            functions=FUNCTIONS,
            questions_by_function=by_function(),
            total=len(QUESTIONS),
        )

    @app.route("/api/score", methods=["POST"])
    def api_score():
        payload = request.get_json(silent=True) or {}
        answers = payload.get("answers", {})
        if not isinstance(answers, dict):
            return jsonify({"error": "answers must be an object"}), 400
        result = score(answers)
        return jsonify(result)

    @app.route("/api/questions")
    def api_questions():
        return jsonify({
            "functions": FUNCTIONS,
            "questions": QUESTIONS,
        })

    @app.route("/api/export", methods=["POST"])
    def api_export():
        payload = request.get_json(silent=True) or {}
        answers = payload.get("answers", {})
        org_name = payload.get("org_name", "Organization")
        result = score(answers)

        export = {
            "generated_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "organization": org_name,
            "framework": "NIST Cybersecurity Framework 2.0",
            "answers": answers,
            "result": result,
        }
        buf = io.BytesIO(json.dumps(export, indent=2).encode("utf-8"))
        filename = f"csf-assessment-{org_name.replace(' ', '_')}.json"
        return send_file(
            buf,
            mimetype="application/json",
            as_attachment=True,
            download_name=filename,
        )

    @app.route("/healthz")
    def healthz():
        return {"status": "ok"}

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True, port=5000)
