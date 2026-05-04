# NIST CSF 2.0 Self-Assessment Tool

A self-hosted web application that lets organizations evaluate their cybersecurity posture against the **NIST Cybersecurity Framework 2.0** and produces a scored maturity report with prioritized, actionable recommendations.

Built to support real-world cybersecurity assessments — the kind I conduct as a member of **ORTSOC** (Oregon State University's student-run security operations center) for external clients.

![CSF 2.0 Functions](https://img.shields.io/badge/framework-NIST%20CSF%202.0-blue)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![Tests](https://img.shields.io/badge/tests-passing-brightgreen)

## What it does

1. Walks the user through a structured questionnaire covering all six CSF 2.0 Functions (Govern, Identify, Protect, Detect, Respond, Recover).
2. Scores answers against weighted implementation tiers (Partial → Risk Informed → Repeatable → Adaptive).
3. Produces a maturity score per function, an overall implementation tier, and a heatmap-style breakdown.
4. Generates a **prioritized remediation list** ordered by impact (gap × control weight).
5. Exports the full assessment as JSON for tracking maturity over time.

## Why CSF 2.0?

CSF 2.0 (released February 2024) added the **Govern** function as a sixth pillar, making it the de facto framework for showing leadership what cybersecurity looks like at small and mid-sized organizations. It's framework-agnostic, free, and recognized by US federal regulators.

## Quickstart

```bash
git clone https://github.com/<your-username>/csf-assessment-tool.git
cd csf-assessment-tool
pip install -r requirements.txt
python -m app
```

Then open http://localhost:5000.

### Docker

```bash
docker build -t csf-tool .
docker run -p 8000:8000 csf-tool
```

## Architecture

```
csf-assessment-tool/
├── app/
│   ├── __init__.py          # Flask application factory + routes
│   ├── scoring.py           # Scoring engine
│   ├── data/
│   │   └── questions.py     # CSF 2.0 question bank
│   ├── templates/
│   │   └── index.html       # Single-page assessment UI
│   └── static/
│       ├── style.css
│       └── app.js
├── tests/
│   ├── test_scoring.py      # Scoring engine unit tests
│   └── test_app.py          # Flask route integration tests
├── Dockerfile
├── requirements.txt
└── README.md
```

### Scoring model

Each question has:
- a **CSF 2.0 Function** (GV/ID/PR/DE/RS/RC) and **Category** (e.g. `GV.OC`, `ID.AM`)
- a **weight** (1-3) reflecting relative impact on overall security posture
- a 4-point answer scale aligned with the CSF implementation tiers:

  | Score | Tier            |
  |-------|-----------------|
  |   0   | Not Implemented |
  |   1   | Risk Informed   |
  |   2   | Repeatable      |
  |   3   | Adaptive        |

Per-function score = (Σ answer × weight) / (max possible weighted score) × 100.
Implementation tier follows the standard CSF banding (<25% Partial, <50% Risk Informed, <80% Repeatable, ≥80% Adaptive).

Recommendations fire for any answered question with a score below 2 (Repeatable). Their priority is calculated as `(3 - answer) × weight` — so the highest-weight controls with the largest gaps surface first.

## API

The Flask app exposes a small JSON API alongside the HTML UI, useful for integrating with other tooling or running headless assessments:

| Method | Path             | Description                            |
|--------|------------------|----------------------------------------|
| GET    | `/`              | The assessment UI                      |
| GET    | `/api/questions` | Full question bank                     |
| POST   | `/api/score`     | Score a set of answers                 |
| POST   | `/api/export`    | Export full assessment as JSON         |
| GET    | `/healthz`       | Health check                           |

Example:

```bash
curl -X POST http://localhost:5000/api/score \
    -H 'Content-Type: application/json' \
    -d '{"answers": {"GV-OC-1": 2, "PR-AA-1": 3, "DE-CM-1": 0}}'
```

## Tests

```bash
pip install -r requirements-dev.txt
pytest -v
```

Tests cover both the scoring engine (edge cases, clamping, prioritization) and the Flask routes.

## Background

This project came out of work I do with **ORTSOC** assessing NIST CSF 2.0 posture for external clients (most recently a K-12 private school and a city government). The manual assessment workflow involves walking the client through a long questionnaire, scoring it in a spreadsheet, and writing a custom report. This tool is the start of automating the questionnaire and report-generation steps — the parts that don't require human judgment.

It is not a replacement for a full CSF assessment by a qualified practitioner. It's a starting point for organizations that want to baseline their posture quickly and prioritize where to invest first.

## Roadmap

- [ ] PDF export of the report (with embedded heatmap charts)
- [ ] Save & resume in-progress assessments via session storage
- [ ] Comparison view across multiple historical assessments (track maturity over time)
- [ ] Integrate CIS Controls v8 mapping alongside CSF 2.0
- [ ] Optional org-size weighting profile (small business vs. enterprise)
- [ ] Auth + multi-tenant mode for consultants serving multiple clients

## References

- [NIST Cybersecurity Framework 2.0](https://www.nist.gov/cyberframework)
- [CSF 2.0 Reference Tool](https://csrc.nist.gov/Projects/cybersecurity-framework/Filters)
- [NIST SP 800-61 Rev. 3 (Incident Response)](https://csrc.nist.gov/publications/detail/sp/800-61/rev-3/final)

## License

MIT
