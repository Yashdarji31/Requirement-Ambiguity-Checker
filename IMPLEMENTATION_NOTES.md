# Implementation Notes
## GAI-014 – Requirement Ambiguity Checker

### 1. Project Overview
The Requirement Ambiguity Checker is an AI-assisted application designed to analyze software requirements and identify ambiguity, missing information, uncertainty, and potential issues.

The application helps users improve requirement clarity before moving into software design and development.

### 2. Technology Stack
- **Programming Language:** Python
- **Backend Framework:** Flask
- **AI Integration:** Groq API
- **AI Model:** openai/gpt-oss-20b
- **Data Validation:** Pydantic
- **Testing Framework:** Pytest
- **Deployment Platform:** Render

### 3. Implementation
The application accepts software requirements through a web interface and sends them to the Flask backend for analysis.

The backend validates incoming input, processes the requirement using the Groq API, and returns structured analysis.

The analysis identifies relevant findings, uncertainty, limitations, and clarification questions where necessary.

The application uses Pydantic to validate the AI-generated response structure before returning the result to the user.

### 4. Key Features
- AI-assisted requirement analysis.
- Identification of ambiguous or incomplete requirements.
- Detection of missing details and uncertainty.
- Generation of clarification questions.
- Structured analysis results.
- Input validation and error handling.
- Prompt-injection-resistant handling through controlled input and output processing.
- Web-based user interface.

### 5. Security and Error Handling
- The Groq API key is stored in an environment variable and is not exposed in frontend code.
- Invalid and empty inputs are rejected before AI processing.
- AI service failures are handled with appropriate error responses.
- Structured output is validated using Pydantic.

### 6. Testing
The application was tested using Pytest.

A total of 27 tests passed during the project verification process.

Test scenarios included valid requirements, incomplete requirements, invalid inputs, AI service failures, and prompt-injection-related inputs.

### 7. Deployment
The application was deployed on Render and tested through its public web interface.

The deployed application was verified by submitting sample software requirements and checking the generated analysis.

### 8. Official Assignment Clarification from CREARE MIND

I initially received assignment GAI-014 – Requirement Ambiguity Checker from CREARE MIND and completed the project according to the assigned requirements.

After completion, I received an official clarification message from the CREARE MIND team stating that AUTO-049 – Webhook Retry Workflow was the correct assignment intended for my domain and that GAI-014 had been assigned to me by mistake during the assignment upload and testing process.

In the same communication, the CREARE MIND team acknowledged that I had already completed GAI-014 and explicitly instructed me to proceed with submitting GAI-014 instead of AUTO-049.

The team also confirmed that the completed GAI-014 project would be approved accordingly.

Therefore, following the official instructions and confirmation received from CREARE MIND, I am submitting my completed **GAI-014 – Requirement Ambiguity Checker** project for evaluation and approval.

This submission is made with the knowledge and approval instructions provided by the CREARE MIND team.

### 9. Conclusion
The Requirement Ambiguity Checker demonstrates the practical application of Generative AI in software requirement analysis. It provides an approach to identifying unclear requirements and generating useful clarification questions, helping improve requirement quality before development.