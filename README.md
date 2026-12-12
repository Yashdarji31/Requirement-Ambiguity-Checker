# Requirement Ambiguity Checker

An AI-powered web application that analyzes software and business requirements to identify vague, ambiguous, and incomplete statements. It uses a Large Language Model (LLM) to explain unclear requirements, classify ambiguity, and generate clarification questions.

## Project Overview

Software requirements often contain unclear expressions such as "fast", "easy to use", "highly secure", or "support many users". These statements can cause misunderstandings between stakeholders, developers, and testers.

The Requirement Ambiguity Checker helps identify these issues and provides structured feedback so requirements can be clarified before implementation.

## Key Features

- AI-assisted requirement ambiguity analysis.
- Detection and classification of ambiguous requirements.
- Identification of incomplete requirements.
- Exact evidence extraction from submitted text.
- Explanations of why a statement is unclear.
- Contextual clarification questions.
- Structured JSON responses validated using Pydantic.
- Input validation and maximum input-length enforcement.
- Prompt-injection precautions for untrusted requirement text.
- Uncertainty and limitation reporting.
- Responsive web interface.
- Automated tests using Pytest.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python 3.12 |
| Backend | Flask |
| LLM Provider | Groq API |
| LLM Model | openai/gpt-oss-20b |
| Data Validation | Pydantic 2 |
| Environment Configuration | python-dotenv |
| Frontend | HTML, CSS, JavaScript |
| Testing | Pytest |
| Version Control | Git and GitHub |

## Project Structure

```text
Requirement-Ambiguity-Checker/
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
├── docs/
│   ├── REQUIREMENTS.md
│   └── ARCHITECTURE.md
├── examples/
│   └── test_cases.json
├── prompts/
│   └── v1.0.0.txt
├── schemas/
│   └── output_schema.py
├── src/
│   ├── config.py
│   ├── llm_client.py
│   ├── validation.py
│   └── analyzer.py
├── templates/
│   └── index.html
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── app.js
└── tests/
    ├── test_api.py
    ├── test_input_validation.py
    └── test_validation.py
```

## How It Works

1. The user submits a software or business requirement through the web interface.
2. Flask receives the submitted requirement.
3. Input validation checks its type, emptiness, and maximum length.
4. Valid input is sent to the Groq API with the versioned analysis prompt.
5. The LLM analyzes the requirement and returns JSON.
6. The application parses the response and validates it against the Pydantic output schema.
7. The frontend displays the findings, explanations, evidence, clarification questions, uncertainty, and limitations.

## Supported Ambiguity Categories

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

## Getting Started

### Prerequisites

- Python 3.12 or compatible Python version.
- Git.
- A Groq API key.

### 1. Clone the repository

```bash
git clone https://github.com/Yashdarji31/Requirement-Ambiguity-Checker.git
cd Requirement-Ambiguity-Checker
```

### 2. Create a virtual environment

For Windows PowerShell:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Create a local `.env` file:

```powershell
Copy-Item .env.example .env
```

Open `.env` and configure your Groq credentials:

```env
GROQ_API_KEY=your_actual_groq_api_key
GROQ_MODEL=openai/gpt-oss-20b
```

Generate an API key through the [Groq Console](https://console.groq.com/keys).

**Security:** Never commit `.env` or expose your API key in frontend code, screenshots, logs, or public repositories. The repository ignores `.env` and tracks only the placeholder `.env.example`.

### 5. Run the application

```powershell
python app.py
```

Open the application in your browser:

http://127.0.0.1:5000

## API Endpoints

### GET /

Serves the web application.

### GET /health

Returns the application health status.

Example response:

```json
{
  "status": "healthy"
}
```

### POST /analyze

Analyzes a submitted requirement.

Example request:

```json
{
  "requirement": "The website should load quickly and support many users at the same time."
}
```

The analysis response contains:

- `status`
- `summary`
- `findings`
- `uncertainty`
- `limitations`

Each finding contains:

- `original_text`
- `category`
- `explanation`
- `evidence`
- `clarification_questions`

Possible response statuses:

- `analysis_complete`
- `needs_clarification`
- `rejected`
- `error`

Invalid input is rejected before an LLM request is made. Model and service failures return structured error responses.

## Testing

Run the automated test suite:

```powershell
python -m pytest -v
```

The automated tests cover:

- Valid requirement analysis using mocked model responses.
- Different ambiguity categories.
- Incomplete requirements.
- Invalid and malformed inputs.
- Input-length validation.
- API error handling.
- Health endpoint behavior.

The project also includes a five-scenario evaluation dataset in `examples/test_cases.json`:

1. E-commerce requirements.
2. Hospital management requirements.
3. Incomplete requirement.
4. Malformed input.
5. Prompt-injection attempt.

Live LLM evaluation is separate from automated tests that use mocked model responses.

## Security and Reliability

- API credentials are stored in backend environment variables.
- User input is validated before model invocation.
- Submitted requirement text is treated as untrusted data.
- Model responses are parsed and validated using Pydantic.
- Frontend output is inserted using safe DOM text operations.
- Prompt-injection precautions reduce risk but do not guarantee complete protection.

## Current Limitations

- Analysis quality depends on the LLM and the context provided.
- Groq API availability, rate limits, and latency depend on the provider.
- Prompt-injection resistance cannot be guaranteed.
- AI-generated findings and clarification questions should be reviewed by stakeholders.
- The application does not replace formal requirements engineering or stakeholder approval.

## Documentation

- `docs/REQUIREMENTS.md` — Functional and non-functional requirements.
- `docs/ARCHITECTURE.md` — Application architecture and component responsibilities.
- `tests/PROMPT_EVALUATION.md` — Prompt evaluation scenarios and criteria.

## Author

**Yash Darji**

GitHub: [Yashdarji31](https://github.com/Yashdarji31)

## License

No open-source license has been specified yet. All rights are reserved unless a license is added to this repository.
