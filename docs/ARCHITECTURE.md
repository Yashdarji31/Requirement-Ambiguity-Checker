# Requirement Ambiguity Checker — System Architecture

**Version:** 1.0.0

## 1. Overview

The Requirement Ambiguity Checker is a Python-based prototype that identifies potentially vague or incomplete software requirements and generates structured clarification findings.

## 2. Technology Stack

- **Programming Language:** Python 3.12
- **Backend Framework:** Flask
- **Data Validation:** Pydantic
- **Frontend:** HTML, CSS, JavaScript
- **Data Format:** JSON
- **Testing:** Python unittest

## 3. System Workflow

1. User enters a software requirement through the web interface.
2. JavaScript sends the requirement to the Flask `/analyze` endpoint.
3. Flask extracts the submitted requirement.
4. The validation module checks input type, emptiness, and length.
5. Invalid input returns a structured error response.
6. Valid input is passed to the rule-based analyzer.
7. The analyzer checks predefined ambiguity patterns.
8. Findings are converted into a structured Pydantic response.
9. Flask returns the result as JSON.
10. JavaScript displays the findings and clarification questions.

## 4. Main Components

| Component | Responsibility |
|---|---|
| `app.py` | Flask application and API endpoints |
| `src/validation.py` | Input validation |
| `src/analyzer.py` | Rule-based ambiguity detection |
| `schemas/output_schema.py` | Structured request and response schemas |
| `templates/index.html` | Web interface structure |
| `static/css/style.css` | Frontend styling |
| `static/js/app.js` | API communication and result rendering |
| `tests/` | Automated test cases |
| `examples/test_cases.json` | Sample evaluation inputs |
| `prompts/` | Prompt engineering specification |

## 5. API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Display the web interface |
| GET | `/health` | Check application health |
| POST | `/analyze` | Analyze a submitted requirement |

## 6. Current Detection Categories

- Performance
- Scalability
- Usability
- Security
- Completeness

## 7. Validation and Reliability

- Rejects non-string inputs.
- Rejects empty and whitespace-only requirements.
- Enforces a 10,000-character limit.
- Validates structured output using Pydantic.
- Includes automated unit and API tests.
- Returns explicit uncertainty and limitations.

## 8. Current Limitations

- Analysis currently uses predefined keyword patterns.
- It does not yet use an integrated LLM.
- Detection coverage is limited to implemented rules.
- Human review is recommended.

## 9. Future Enhancement

Integrate an approved LLM provider or local model to improve contextual ambiguity detection, explanation quality, and clarification question generation.