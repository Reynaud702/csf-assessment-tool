"""Integration tests for the Flask routes."""
import json

import pytest

from app import create_app


@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True
    with app.test_client() as c:
        yield c


def test_index_renders(client):
    rv = client.get("/")
    assert rv.status_code == 200
    assert b"NIST CSF 2.0 Self-Assessment" in rv.data


def test_healthz(client):
    rv = client.get("/healthz")
    assert rv.status_code == 200
    assert rv.json == {"status": "ok"}


def test_questions_api(client):
    rv = client.get("/api/questions")
    assert rv.status_code == 200
    data = rv.json
    assert "GV" in data["functions"]
    assert len(data["questions"]) > 10


def test_score_api(client):
    rv = client.post(
        "/api/score",
        data=json.dumps({"answers": {"GV-OC-1": 3}}),
        content_type="application/json",
    )
    assert rv.status_code == 200
    assert rv.json["overall_pct"] >= 0
    assert "functions" in rv.json


def test_score_api_rejects_bad_payload(client):
    rv = client.post(
        "/api/score",
        data=json.dumps({"answers": "not a dict"}),
        content_type="application/json",
    )
    assert rv.status_code == 400


def test_export_api(client):
    rv = client.post(
        "/api/export",
        data=json.dumps({"answers": {"GV-OC-1": 2}, "org_name": "TestOrg"}),
        content_type="application/json",
    )
    assert rv.status_code == 200
    assert rv.headers["Content-Type"].startswith("application/json")
    body = json.loads(rv.data)
    assert body["organization"] == "TestOrg"
    assert body["framework"] == "NIST Cybersecurity Framework 2.0"
    assert "result" in body
