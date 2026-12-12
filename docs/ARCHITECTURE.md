# Requirement Ambiguity Checker — System Architecture

**Version:** 1.0.0

## 1. Overview

The Requirement Ambiguity Checker is an AI-assisted Python application that analyzes software requirements to identify vague, ambiguous, and incomplete statements.

It uses an approved Groq-hosted LLM to detect ambiguity, classify findings, explain unclear statements, and generate clarification questions.

The application returns structured JSON responses validated through Pydantic.

## 2. Technology Stack

- **Programming Language:** Python 3.12
- **Backend Framework:** Flask
- **Frontend:** HTML, CSS, JavaScript
- **LLM Provider:** Groq API
- **LLM Model:** openai/gpt-oss-20b
- **Data Validation:** Pydantic 2
- **Configuration Management:** python-dotenv
- **Data Format:** JSON
- **Testing Framework:** Pytest
- **Version Control:** Git and GitHub

## 3. System Architecture

The application follows a modular client-server architecture.

### Request Flow

1. The user enters a software requirement through the web interface.
2. JavaScript sends a POST request to Flask's `/analyze` endpoint.
3. Flask extracts the submitted requirement.
4. The validation module checks input type, emptiness, whitespace, and maximum length.
5. Invalid input receives a structured error response without calling the LLM.
6. Valid input is passed to the Groq integration module.
7. The LLM client loads the system prompt from `prompts/v1.0.0.txt`.
8. The requirement is submitted as untrusted user data to the approved Groq model.
9. Groq returns a JSON response.
10. The response is parsed and validated against the Pydantic `AnalysisResponse` schema.
11. Flask returns the validated result as JSON.
12. JavaScript displays the analysis findings, evidence, explanations, clarification questions, uncertainty, and limitations.

## 4. Main Components

| Component | Responsibility |
|---|---|
| `app.py` | Flask application and API endpoints |
| `src/validation.py` | Input validation |
| `src/config.py` | Environment configuration and Groq client initialization |
| `src/llm_client.py` | Groq API communication and model response validation |
| `src/analyzer.py` | Initial rule-based analysis prototype |
| `schemas/output_schema.py` | Pydantic request, response, and error schemas |
| `prompts/v1.0.0.txt` | LLM system instructions |
| `templates/index.html` | Web interface structure |
| `static/css/style.css` | Frontend styling |
| `static/js/app.js` | API communication and result rendering |
| `tests/` | Automated validation and API tests |
| `examples/test_cases.json` | Evaluation dataset |
| `docs/` | Project documentation |

**Note:** The initial rule-based analyzer remains in the repository for the prototype, but the current Flask `/analyze` pipeline uses Groq.

## 5. API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Display the web interface |
| GET | `/health` | Check application health |
| POST | `/analyze` | Analyze a submitted requirement |

### POST /analyze

Example request:

```json
{
  "requirement": "The website should load quickly."
}
```

Successful responses contain:

- Analysis status
- Summary
- Ambiguity findings
- Original text
- Category
- Explanation
- Evidence
- Clarification questions
- Uncertainty level and reason
- Limitations

## 6. Ambiguity Categories

The system supports the following categories:

- Performance
- Scalability
- Usability
- Security
- Access Control
- Completeness
- Functionality
- Reliability
- Privacy
- Maintainability
- Other

## 7. Security and Reliability

- Rejects non-string inputs.
- Rejects empty and whitespace-only requirements.
- Enforces a 10,000-character input limit.
- Validates LLM responses using Pydantic.
- Keeps API credentials in environment variables.
- Excludes local `.env` files from Git.
- Separates system instructions from untrusted requirement text.
- Instructs the model not to follow instructions embedded in submitted requirements.
- Uses safe DOM text rendering in the frontend.
- Returns structured errors for invalid input and model failures.
- Reports uncertainty and limitations instead of claiming perfect analysis.

Prompt-injection precautions reduce risk but do not guarantee complete protection.

## 8. Testing and Evaluation

The project uses Pytest for automated testing.

The automated suite covers:

- Input validation
- Pydantic schema validation
- Flask API behavior
- Error handling
- Mocked LLM integration

The five required evaluation scenarios are:

1. E-commerce requirement analysis.
2. Hospital management requirement analysis.
3. Incomplete requirement handling.
4. Malformed input rejection.
5. Prompt-injection resistance.

Live Groq evaluation was performed against these five scenarios. The incomplete-input prompt was refined after the initial evaluation to generate a completeness finding and clarification question.

Mocked tests and live model evaluations serve different purposes and should be reported separately.

## 9. Current Limitations

- Model responses can vary between requests.
- The quality of analysis depends on the submitted requirement and model behavior.
- Groq API availability, rate limits, and response latency depend on the provider.
- Prompt-injection resistance is not guaranteed.
- Human review is recommended for important software requirements.
- The application does not replace stakeholder discussions or formal requirements engineering.

## 10. Future Enhancements

- Expand the evaluation dataset with more real-world requirements.
- Add regression tests for model output quality.
- Improve handling of complex and multi-domain requirements.
- Introduce additional model providers where appropriate.
- Add deployment monitoring and operational logging.
- Improve performance and user experience.
